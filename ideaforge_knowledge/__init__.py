"""Offline-first, source-attributed IdeaForge book library."""
__version__ = "0.1.0"
from .library import BookLibrary, BookMetadata, Passage, LibraryError
__all__ = ["BookLibrary", "BookMetadata", "Passage", "LibraryError"]
