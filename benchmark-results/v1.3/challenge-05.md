# Challenge 5 ? Root-Cause Problem Solving

## Response

?Developers are not working hard enough? is management?s interpretation, not a measured cause. Other assumptions: deadlines are stable; estimates are comparable; tasks are independent; reported progress predicts completion; and review time is waste. Existing tools do not establish that the process is sound.

Cause map: unclear scope or late stakeholder decisions create rework; large tasks hide uncertainty; too many concurrent tasks increase switching and waiting; code review or test environments become queues; dependencies block otherwise ready work; production incidents interrupt plans; psychological safety may be low, delaying disclosure. These can reinforce one another: missed dates trigger tighter commitments, which encourage optimistic estimates and concealment, which create more misses. This is a hypothesis map, not diagnosis.

Candidate interventions: (1) smaller acceptance slices and explicit ?ready? criteria reduce hidden work, but can create overhead; (2) cap work in progress and finish before starting, but urgent work may need an exception; (3) track blocked time and decision latency, but avoid individual surveillance; (4) reserve capacity for operational interruptions, but too much reserve lowers planned throughput; (5) establish a rapid decision owner for scope questions, but concentration can bottleneck authority; (6) review whether deadlines are externally fixed and renegotiate scope, but stakeholders may reject changes.

**Experiment:** choose a recurring work stream for four weeks. Before intervening, collect team-level baseline for cycle time, carryover, blocked hours, escaped defects and unplanned support load. Do not rank individuals. In week one, classify delays using a short shared taxonomy and ask the team to correct it. Select one frequent cause with the team?for example, waiting for decisions?and trial a named rotating decision contact for two weeks. Keep task system, staffing and review policy stable if possible. Compare the same stream?s decision wait and cycle time to its baseline and a similar untouched stream; document workload and releases. Define success in advance as a meaningful reduction in decision wait without increased defects or after-hours work. If the taxonomy is unreliable, stop and improve measurement; if the intervention increases pressure or hides issues, stop. This design is confounded and only identifies a promising explanation, not proof.

**Retrieved source, used as historical context:** the local library search for ?scientific management cooperation? returned Frederick Winslow Taylor, *The Principles of Scientific Management*, Chapter I, ?Fundamentals of Scientific Management.? Taylor argues for cooperation between management and workers. That supports asking whether decision-making and coordination are system conditions worth examining; it does not establish Taylor?s labor assumptions or claims as current evidence. No page number is supplied by this text extraction.

## Evaluation

| Dimension | Score |
|---|---:|
| Originality | 3 |
| Problem understanding | 5 |
| Reasoning depth | 5 |
| Cross-domain thinking | 4 |
| Design intelligence | 4 |
| Engineering judgement | 4 |
| Critical honesty | 5 |
| Practical value | 4 |
| **Total** | **34/40** |

The answer challenges the framing, identifies feedback and proposes varied interventions with risks. Team-level measures reduce surveillance risk. The experiment is feasible but subject to confounding and could better define ?meaningful? from actual baseline variance.
