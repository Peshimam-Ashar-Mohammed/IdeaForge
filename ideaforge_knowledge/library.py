"""Offline source library with deterministic passage IDs and SQLite FTS5 search."""
from __future__ import annotations

import hashlib
import json
import posixpath
import re
import shutil
import sqlite3
import urllib.error
import urllib.request
import zipfile
from contextlib import contextmanager
from dataclasses import dataclass
from datetime import datetime, timezone
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse
import xml.etree.ElementTree as ET


class LibraryError(Exception):
    """A user-actionable library, source, or index error."""


@dataclass
class BookMetadata:
    book_id: str
    title: str
    author: str
    publisher: str = "Unknown"
    publication_year: int | None = None
    source_url: str = ""
    license_status: str = "Unknown; verify before use"
    format: str = "txt"
    subjects: list[str] | None = None
    acquisition_date: str = ""
    checksum_sha256: str = ""


@dataclass
class Passage:
    book_id: str
    title: str
    author: str
    chapter: str
    heading: str
    text: str
    source_url: str
    license_status: str
    passage_id: str
    page_number: int | None = None


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def _normalise(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


_SAFE_BOOK_ID_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{0,127}$")


def _validate_book_id(book_id: str) -> str:
    if not isinstance(book_id, str) or not _SAFE_BOOK_ID_RE.fullmatch(book_id) or ".." in book_id:
        raise LibraryError(
            "Invalid book_id: use 1-128 characters from letters, digits, '.', '_' or '-', "
            "starting with a letter or digit and without '..'."
        )
    return book_id


def _fallback_fts_query(query: str) -> str:
    tokens = re.findall(r"[^\W_]+", query, flags=re.UNICODE)
    if not tokens:
        raise LibraryError("Search query contains no searchable terms")
    return " AND ".join(f'"{tok}"' for tok in tokens)


class _HTMLText(HTMLParser):
    """Extract readable block text while marking explicit HTML headings."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.parts: list[str] = []
        self.hidden = 0
        self.heading_level: int | None = None

    def handle_starttag(self, tag, attrs):
        if tag in {"script", "style", "noscript"}:
            self.hidden += 1
        if re.fullmatch(r"h[1-6]", tag):
            self.heading_level = int(tag[1])
            self.parts.append("\n## ")
        elif tag in {"p", "li", "br", "div", "blockquote"}:
            self.parts.append("\n")

    def handle_endtag(self, tag):
        if tag in {"script", "style", "noscript"}:
            self.hidden = max(0, self.hidden - 1)
        if re.fullmatch(r"h[1-6]", tag):
            self.heading_level = None
            self.parts.append("\n")
        elif tag in {"p", "li", "div", "blockquote"}:
            self.parts.append("\n")

    def handle_data(self, data):
        if not self.hidden:
            self.parts.append(data)


def _decode(data: bytes) -> str:
    try:
        return data.decode("utf-8-sig")
    except UnicodeDecodeError:
        return data.decode("cp1252", errors="replace")


class BookLibrary:
    """Separate original files, extracted JSON, and a local SQLite search index."""

    MAX_BYTES = 256 * 1024 * 1024
    PASSAGE_CHARS = 1600
    OVERLAP_CHARS = 160

    def __init__(self, root: str | Path):
        self.root = Path(root)
        self.sources = self.root / "sources"
        self.extracted = self.root / "extracted"
        self.index_dir = self.root / "index"
        for directory in (self.sources, self.extracted, self.index_dir):
            directory.mkdir(parents=True, exist_ok=True)
        self.db = self.index_dir / "library.sqlite3"
        try:
            self._initialise()
        except sqlite3.DatabaseError as exc:
            raise LibraryError(
                f"Index database is unreadable ({self.db}). Source files were preserved; "
                "restore a backup or move the damaged index aside before rebuilding."
            ) from exc

    @contextmanager
    def connect(self):
        connection = sqlite3.connect(self.db, timeout=20)
        connection.execute("PRAGMA foreign_keys=ON")
        try:
            yield connection
            connection.commit()
        except Exception:
            connection.rollback()
            raise
        finally:
            connection.close()

    @staticmethod
    def _create_fts(connection):
        connection.execute(
            """CREATE VIRTUAL TABLE IF NOT EXISTS passage_fts USING fts5(
                passage_id UNINDEXED, book_id UNINDEXED, title, author, chapter,
                heading, text, tokenize='unicode61')"""
        )

    def _initialise(self):
        with self.connect() as connection:
            connection.executescript(
                """CREATE TABLE IF NOT EXISTS books(
                    book_id TEXT PRIMARY KEY, title TEXT NOT NULL, author TEXT NOT NULL,
                    publisher TEXT, publication_year INTEGER, source_url TEXT,
                    license_status TEXT, format TEXT, subjects TEXT,
                    acquisition_date TEXT, checksum_sha256 TEXT, source_path TEXT NOT NULL);
                CREATE TABLE IF NOT EXISTS passages(
                    passage_id TEXT PRIMARY KEY, fts_rowid INTEGER NOT NULL UNIQUE,
                    book_id TEXT NOT NULL, ordinal INTEGER NOT NULL, chapter TEXT,
                    heading TEXT, page_number INTEGER, text TEXT NOT NULL,
                    source_url TEXT, license_status TEXT,
                    UNIQUE(book_id, ordinal));
                CREATE INDEX IF NOT EXISTS passages_book_id ON passages(book_id);
                CREATE INDEX IF NOT EXISTS books_author ON books(author);
                CREATE INDEX IF NOT EXISTS books_title ON books(title);"""
            )
            passage_columns = {row[1] for row in connection.execute("PRAGMA table_info(passages)")}
            if "source_url" not in passage_columns:
                connection.execute("ALTER TABLE passages ADD COLUMN source_url TEXT")
            if "license_status" not in passage_columns:
                connection.execute("ALTER TABLE passages ADD COLUMN license_status TEXT")
            existing = connection.execute(
                "SELECT name FROM sqlite_master WHERE type='table' AND name='passage_fts'"
            ).fetchone()
            if not existing:
                self._create_fts(connection)
                return
            columns = {row[1] for row in connection.execute("PRAGMA table_info(passage_fts)")}
            if "passage_id" in columns:
                self._create_fts(connection)
                return

            # v1.3 migration: preserve old FTS rows and rebuild with stable IDs.
            old_rows = connection.execute(
                "SELECT book_id,title,author,chapter,heading,text FROM passage_fts ORDER BY rowid"
            ).fetchall()
            connection.execute("DROP TABLE passage_fts")
            self._create_fts(connection)
            grouped: dict[str, list[tuple]] = {}
            for row in old_rows:
                grouped.setdefault(row[0], []).append(row)
            for book_id, rows in grouped.items():
                metadata = connection.execute(
                    "SELECT source_url,license_status FROM books WHERE book_id=?", (book_id,)
                ).fetchone() or ("", "")
                self._replace_passages(connection, book_id, rows[0][1], rows[0][2], metadata[0], metadata[1], [
                    (row[3], row[4], row[5], None) for row in rows
                ])

    def books(self) -> list[dict]:
        with self.connect() as connection:
            rows = connection.execute(
                "SELECT book_id,title,author,publisher,publication_year,source_url,"
                "license_status,format,subjects,acquisition_date,checksum_sha256 "
                "FROM books ORDER BY title COLLATE NOCASE"
            ).fetchall()
        keys = ("book_id", "title", "author", "publisher", "publication_year", "source_url",
                "license_status", "format", "subjects", "acquisition_date", "checksum_sha256")
        return [dict(zip(keys, row)) | {"subjects": json.loads(row[8] or "[]")} for row in rows]

    def _extract(self, path: Path, metadata: BookMetadata) -> list[tuple[str, str, str, int | None]]:
        extension = path.suffix.lower()
        pages: list[tuple[int | None, str]] = []
        if extension == ".txt":
            pages = [(None, _decode(path.read_bytes()))]
        elif extension in {".html", ".htm"}:
            parser = _HTMLText()
            parser.feed(_decode(path.read_bytes()))
            pages = [(None, "".join(parser.parts))]
        elif extension == ".epub":
            try:
                with zipfile.ZipFile(path) as archive:
                    names = self._epub_spine(archive)
                    chunks = []
                    for name in names:
                        parser = _HTMLText()
                        parser.feed(_decode(archive.read(name)))
                        chunks.append("\n" + "".join(parser.parts))
                    pages = [(None, "\n".join(chunks))]
            except (zipfile.BadZipFile, KeyError, ET.ParseError, OSError) as exc:
                raise LibraryError(f"Corrupt or unreadable EPUB: {path}") from exc
        elif extension == ".pdf":
            try:
                from pypdf import PdfReader
            except ImportError as exc:
                raise LibraryError("PDF support requires pypdf; install requirements.txt") from exc
            try:
                reader = PdfReader(str(path), strict=False)
                pages = [(index, page.extract_text() or "") for index, page in enumerate(reader.pages, 1)]
            except Exception as exc:
                raise LibraryError(f"Could not read PDF: {path}") from exc
            if not any(text.strip() for _, text in pages):
                raise LibraryError("PDF contains no extractable text; OCR is required")
        else:
            raise LibraryError(f"Unsupported format: {extension.lstrip('.')}")

        raw = "\n".join(f"[Page {number}]\n{text}" if number else text for number, text in pages)
        lines = raw.replace("\x00", "").splitlines()
        if "gutenberg.org" in metadata.source_url.lower():
            start = next((i for i, line in enumerate(lines) if "START OF THE PROJECT GUTENBERG" in line.upper()), None)
            if start is not None:
                lines = lines[start + 1:]
            end = next((i for i, line in enumerate(lines) if "END OF THE PROJECT GUTENBERG" in line.upper()), None)
            if end is not None:
                lines = lines[:end]

        result: list[tuple[str, str, str, int | None]] = []
        chapter, heading, page_number = "Front matter", "", None
        paragraph: list[str] = []

        def flush():
            nonlocal paragraph
            text = _normalise(" ".join(paragraph))
            if text:
                result.extend((chapter, heading, chunk, page_number)
                              for chunk in self._chunks(text))
            paragraph = []

        for line in lines:
            match_page = re.fullmatch(r"\[Page (\d+)\]", line.strip())
            if match_page:
                flush()
                page_number = int(match_page.group(1))
                continue
            text = _normalise(line)
            if not text:
                flush()
                continue
            if text.startswith("## "):
                flush()
                heading = text[3:203]
                if re.match(r"^(chapter|book|part|section)\b", heading, re.I):
                    chapter = heading
                continue
            if re.match(r"^(chapter|book|part|section)\s+([\divxlc]+|\w+)", text, re.I) or (
                len(text) < 100 and text.isupper() and len(text) > 3
            ):
                flush()
                chapter = text[:200]
                heading = text[:200]
                continue
            paragraph.append(text)
        flush()
        return result

    @staticmethod
    def _epub_spine(archive: zipfile.ZipFile) -> list[str]:
        try:
            container = ET.fromstring(archive.read("META-INF/container.xml"))
            rootfile = next(node for node in container.iter() if node.tag.endswith("rootfile"))
            opf_path = rootfile.attrib["full-path"]
            package = ET.fromstring(archive.read(opf_path))
            manifest = {
                node.attrib["id"]: posixpath.normpath(posixpath.join(posixpath.dirname(opf_path), node.attrib["href"]))
                for node in package.iter() if node.tag.endswith("item") and "id" in node.attrib and "href" in node.attrib
            }
            spine = [manifest[node.attrib["idref"]] for node in package.iter()
                     if node.tag.endswith("itemref") and node.attrib.get("idref") in manifest]
            if spine:
                return spine
        except (KeyError, StopIteration, ET.ParseError):
            pass
        return sorted(name for name in archive.namelist() if name.lower().endswith((".xhtml", ".html", ".htm")))

    def _chunks(self, text: str) -> list[str]:
        chunks = []
        start = 0
        while start < len(text):
            end = min(start + self.PASSAGE_CHARS, len(text))
            if end < len(text):
                boundary = text.rfind(" ", start, end)
                if boundary > start:
                    end = boundary
            chunks.append(text[start:end].strip())
            if end == len(text):
                break
            next_start = max(start + 1, end - self.OVERLAP_CHARS)
            boundary = text.find(" ", next_start, end)
            start = boundary + 1 if boundary >= 0 else next_start
        return chunks

    @staticmethod
    def _replace_passages(connection, book_id, title, author, source_url, license_status, passages):
        old_ids = [row[0] for row in connection.execute(
            "SELECT fts_rowid FROM passages WHERE book_id=?", (book_id,)
        )]
        if old_ids:
            connection.executemany("DELETE FROM passage_fts WHERE rowid=?", [(value,) for value in old_ids])
        connection.execute("DELETE FROM passages WHERE book_id=?", (book_id,))
        for ordinal, (chapter, heading, text, page_number) in enumerate(passages):
            # Location metadata may improve during reindex; identity follows source order and content.
            digest = hashlib.sha256(f"{book_id}\0{ordinal}\0{text}".encode()).hexdigest()
            passage_id = f"{book_id}:{digest[:24]}"
            rowid = int(digest[:15], 16) + 1
            collision = connection.execute("SELECT passage_id FROM passages WHERE fts_rowid=?", (rowid,)).fetchone()
            if collision and collision[0] != passage_id:
                raise LibraryError("Stable passage rowid collision; refusing ambiguous index update")
            connection.execute(
                "INSERT INTO passages(passage_id,fts_rowid,book_id,ordinal,chapter,heading,page_number,text,source_url,license_status) VALUES(?,?,?,?,?,?,?,?,?,?)",
                (passage_id, rowid, book_id, ordinal, chapter, heading, page_number, text, source_url, license_status),
            )
            connection.execute(
                "INSERT INTO passage_fts(rowid,passage_id,book_id,title,author,chapter,heading,text) VALUES(?,?,?,?,?,?,?,?)",
                (rowid, passage_id, book_id, title, author, chapter, heading, text),
            )

    def add_file(self, path: str | Path, metadata: BookMetadata) -> str:
        _validate_book_id(metadata.book_id)
        source = Path(path)
        if not source.is_file():
            raise LibraryError(f"Source file does not exist: {source}")
        size = source.stat().st_size
        if size == 0:
            raise LibraryError("Empty source file")
        if size > self.MAX_BYTES:
            raise LibraryError("Source exceeds 256 MiB safety limit")
        extension = source.suffix.lower().lstrip(".") or metadata.format.lower()
        if extension not in {"txt", "html", "htm", "epub", "pdf"}:
            raise LibraryError(f"Unsupported format: {extension}")
        checksum = sha256(source)
        with self.connect() as connection:
            duplicate = connection.execute("SELECT book_id FROM books WHERE checksum_sha256=?", (checksum,)).fetchone()
            if duplicate:
                return duplicate[0]
            if connection.execute("SELECT 1 FROM books WHERE book_id=?", (metadata.book_id,)).fetchone():
                raise LibraryError(f"Book id already exists: {metadata.book_id}")

        metadata.format = extension
        metadata.checksum_sha256 = checksum
        metadata.acquisition_date = metadata.acquisition_date or datetime.now(timezone.utc).date().isoformat()
        passages = self._extract(source, metadata)
        if not passages:
            raise LibraryError("No readable text found; scanned PDFs need OCR")

        destination = self.sources / f"{metadata.book_id}.{extension}"
        if source.resolve() != destination.resolve():
            temporary = destination.with_suffix(destination.suffix + ".part")
            shutil.copy2(source, temporary)
            temporary.replace(destination)
        try:
            with self.connect() as connection:
                connection.execute(
                    "INSERT INTO books VALUES(?,?,?,?,?,?,?,?,?,?,?,?)",
                    (metadata.book_id, metadata.title, metadata.author, metadata.publisher,
                     metadata.publication_year, metadata.source_url, metadata.license_status,
                     extension, json.dumps(metadata.subjects or []), metadata.acquisition_date,
                     checksum, str(destination.resolve())),
                )
                self._replace_passages(connection, metadata.book_id, metadata.title, metadata.author,
                                       metadata.source_url, metadata.license_status, passages)
        except Exception:
            if source.resolve() != destination.resolve():
                destination.unlink(missing_ok=True)
            raise
        self._write_extracted(metadata.book_id, passages)
        return metadata.book_id

    def _write_extracted(self, book_id, passages):
        output = self.extracted / f"{book_id}.json"
        temporary = output.with_suffix(".json.part")
        temporary.write_text(json.dumps([
            {"chapter": chapter, "heading": heading, "page_number": page, "text": text}
            for chapter, heading, text, page in passages
        ], ensure_ascii=False, indent=2), encoding="utf-8")
        temporary.replace(output)

    def search(self, query: str, limit: int = 10, book_id: str | None = None,
               author: str | None = None, title: str | None = None,
               exact_phrase: bool = False, subject: str | None = None) -> list[Passage]:
        if not query or not query.strip():
            raise LibraryError("Search query cannot be empty")
        limit = max(1, min(int(limit), 100))
        raw_match = f'"{query.replace(chr(34), chr(34) * 2)}"' if exact_phrase else query.strip()
        sql = (
            "SELECT p.book_id,b.title,b.author,p.chapter,p.heading,p.text,b.source_url,"
            "b.license_status,p.passage_id,p.page_number,bm25(passage_fts,0,0,5,2,3,2,1) rank "
            "FROM passage_fts f JOIN passages p ON p.passage_id=f.passage_id "
            "JOIN books b ON b.book_id=p.book_id WHERE passage_fts MATCH ?"
        )
        filters_sql = ""
        filter_args: list = []
        if book_id:
            filters_sql += " AND p.book_id=?"
            filter_args.append(book_id)
        if author:
            filters_sql += " AND b.author LIKE ? COLLATE NOCASE"
            filter_args.append(f"%{author}%")
        if title:
            filters_sql += " AND b.title LIKE ? COLLATE NOCASE"
            filter_args.append(f"%{title}%")
        if subject:
            filters_sql += (
                " AND EXISTS (SELECT 1 FROM json_each(COALESCE(NULLIF(b.subjects,''),'[]')) s "
                "WHERE lower(s.value)=lower(?))"
            )
            filter_args.append(subject.strip())
        full_sql = sql + filters_sql + " ORDER BY rank LIMIT ?"
        try:
            with self.connect() as connection:
                try:
                    rows = connection.execute(full_sql, [raw_match, *filter_args, limit]).fetchall()
                except sqlite3.OperationalError:
                    if exact_phrase:
                        raise
                    safe_match = _fallback_fts_query(query)
                    rows = connection.execute(full_sql, [safe_match, *filter_args, limit]).fetchall()
        except sqlite3.Error as exc:
            raise LibraryError(f"Search failed: {exc}") from exc
        return [Passage(*row[:9], row[9]) for row in rows]

    def context(self, query: str, limit: int = 5, **filters) -> list[Passage]:
        return self.search(query, limit, **filters)

    def edit_metadata(self, book_id: str, **changes):
        allowed = {"title", "author", "publisher", "publication_year", "source_url", "license_status", "subjects"}
        if not changes or set(changes) - allowed:
            raise LibraryError("Provide supported metadata fields only")
        values, assignments = [], []
        for key, value in changes.items():
            if key in {"title", "author"}:
                if not isinstance(value, str) or not value.strip():
                    raise LibraryError(f"Metadata field '{key}' must be a non-empty string")
                value = value.strip()
            elif key == "publication_year":
                if value is not None and (isinstance(value, bool) or not isinstance(value, int)):
                    raise LibraryError("Metadata field 'publication_year' must be an integer or None")
            elif key == "subjects":
                if not isinstance(value, list) or not all(isinstance(s, str) and s.strip() for s in value):
                    raise LibraryError("Metadata field 'subjects' must be a list of non-empty strings")
                value = json.dumps([s.strip() for s in value])
            assignments.append(f"{key}=?")
            values.append(value)
        values.append(book_id)
        with self.connect() as connection:
            cursor = connection.execute(f"UPDATE books SET {','.join(assignments)} WHERE book_id=?", values)
            if not cursor.rowcount:
                raise LibraryError(f"Unknown book: {book_id}")
            row = connection.execute(
                "SELECT title,author,source_url,license_status FROM books WHERE book_id=?", (book_id,)
            ).fetchone()
            connection.execute("UPDATE passage_fts SET title=?,author=? WHERE book_id=?", (row[0], row[1], book_id))
            connection.execute("UPDATE passages SET source_url=?,license_status=? WHERE book_id=?", (row[2], row[3], book_id))

    def inspect(self, book_id: str) -> dict:
        with self.connect() as connection:
            row = connection.execute(
                "SELECT book_id,title,author,publisher,publication_year,source_url,license_status,format,"
                "subjects,acquisition_date,checksum_sha256,source_path FROM books WHERE book_id=?", (book_id,)
            ).fetchone()
            if not row:
                raise LibraryError(f"Unknown book: {book_id}")
            count = connection.execute("SELECT count(*) FROM passages WHERE book_id=?", (book_id,)).fetchone()[0]
        keys = ("book_id", "title", "author", "publisher", "publication_year", "source_url", "license_status",
                "format", "subjects", "acquisition_date", "checksum_sha256", "source_path")
        return dict(zip(keys, row)) | {"subjects": json.loads(row[8] or "[]"), "indexed_passages": count}

    def remove(self, book_id: str, confirm: bool = False):
        if not confirm:
            raise LibraryError("Removal requires confirm=True")
        with self.connect() as connection:
            row = connection.execute("SELECT source_path FROM books WHERE book_id=?", (book_id,)).fetchone()
            if not row:
                raise LibraryError(f"Unknown book: {book_id}")
            ids = [item[0] for item in connection.execute("SELECT fts_rowid FROM passages WHERE book_id=?", (book_id,))]
            connection.executemany("DELETE FROM passage_fts WHERE rowid=?", [(value,) for value in ids])
            connection.execute("DELETE FROM passages WHERE book_id=?", (book_id,))
            connection.execute("DELETE FROM books WHERE book_id=?", (book_id,))
        Path(row[0]).unlink(missing_ok=True)
        (self.extracted / f"{book_id}.json").unlink(missing_ok=True)

    def check(self) -> list[str]:
        issues = []
        try:
            with self.connect() as connection:
                integrity = connection.execute("PRAGMA integrity_check").fetchone()[0]
                if integrity != "ok":
                    issues.append(f"SQLite integrity: {integrity}")
                for book_id, source_path, checksum in connection.execute(
                    "SELECT book_id,source_path,checksum_sha256 FROM books"
                ):
                    path = Path(source_path)
                    if not path.exists():
                        issues.append(f"{book_id}: missing source")
                    elif sha256(path) != checksum:
                        issues.append(f"{book_id}: checksum mismatch")
                    count = connection.execute("SELECT count(*) FROM passages WHERE book_id=?", (book_id,)).fetchone()[0]
                    indexed = connection.execute("SELECT count(*) FROM passage_fts WHERE book_id=?", (book_id,)).fetchone()[0]
                    if not count or count != indexed:
                        issues.append(f"{book_id}: passage metadata/index count mismatch")
                orphan_passages = connection.execute(
                    "SELECT count(*) FROM passages WHERE book_id NOT IN (SELECT book_id FROM books)"
                ).fetchone()[0]
                if orphan_passages:
                    issues.append(f"orphaned passages rows: {orphan_passages}")
                orphan_fts = connection.execute(
                    "SELECT count(*) FROM passage_fts WHERE book_id NOT IN (SELECT book_id FROM books)"
                ).fetchone()[0]
                if orphan_fts:
                    issues.append(f"orphaned passage_fts rows: {orphan_fts}")
                connection.execute("INSERT INTO passage_fts(passage_fts) VALUES('integrity-check')")
        except sqlite3.DatabaseError as exc:
            raise LibraryError(f"Index integrity check failed: {exc}") from exc
        return issues

    def reindex(self, book_id: str | None = None) -> int:
        with self.connect() as connection:
            rows = connection.execute(
                "SELECT book_id,title,author,publisher,publication_year,source_url,license_status,format,"
                "subjects,acquisition_date,source_path FROM books" + (" WHERE book_id=?" if book_id else ""),
                [book_id] if book_id else [],
            ).fetchall()
        missing = [row[0] for row in rows if not Path(row[10]).is_file()]
        if missing:
            raise LibraryError(
                f"Cannot reindex {', '.join(missing)}: source file is missing"
            )
        for row in rows:
            path = Path(row[10])
            metadata = BookMetadata(row[0], row[1], row[2], row[3], row[4], row[5], row[6], row[7],
                                    json.loads(row[8] or "[]"), row[9], sha256(path))
            passages = self._extract(path, metadata)
            with self.connect() as connection:
                connection.execute("UPDATE books SET checksum_sha256=? WHERE book_id=?", (metadata.checksum_sha256, row[0]))
                self._replace_passages(connection, row[0], row[1], row[2], row[5], row[6], passages)
            self._write_extracted(row[0], passages)
        return len(rows)


def fetch(url: str, dest: str | Path, expected_sha256: str | None = None) -> str:
    try:
        parsed = urlparse(url)
        host = parsed.hostname
    except ValueError as exc:
        raise LibraryError("Malformed download URL") from exc
    allowed = {"www.gutenberg.org", "gutenberg.org", "assets.openstax.org"}
    if parsed.scheme != "https" or host not in allowed or parsed.username or parsed.password:
        raise LibraryError("Download URL must be HTTPS from an allowlisted publisher host")
    destination = Path(dest)
    destination.parent.mkdir(parents=True, exist_ok=True)
    partial = destination.with_suffix(destination.suffix + ".part")
    offset = partial.stat().st_size if partial.exists() else 0
    request = urllib.request.Request(url, headers={"Range": f"bytes={offset}-"} if offset else {})
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            if urlparse(response.geturl()).hostname not in allowed:
                raise LibraryError("Download redirected outside allowlist")
            if offset and response.status != 206:
                offset = 0
            mode = "ab" if offset else "wb"
            total = offset
            with partial.open(mode) as stream:
                while block := response.read(1024 * 1024):
                    total += len(block)
                    if total > BookLibrary.MAX_BYTES:
                        raise LibraryError("Download exceeds 256 MiB safety limit")
                    stream.write(block)
    except (urllib.error.URLError, TimeoutError, OSError) as exc:
        raise LibraryError(f"Download failed; partial file kept for resume: {exc}") from exc
    digest = sha256(partial)
    if expected_sha256 and digest.lower() != expected_sha256.lower():
        raise LibraryError("Downloaded checksum does not match expected SHA-256")
    partial.replace(destination)
    return digest
