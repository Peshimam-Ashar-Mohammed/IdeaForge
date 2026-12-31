# Challenge 5 — Root-Cause Problem Solving

## Independent response

### What the statement does and does not establish

Management’s view that developers are not working hard enough is an explanation, not a fact. “Miss deadlines” leaves unknown how often, by how much, on what kind of work, and whether scope or due dates change. Having task software, daily meetings, deadlines, reviews, and reports establishes that coordination mechanisms exist; it does not establish whether they are timely, accurate, or useful.

### Cause-and-effect analysis

- **Organisational:** changing priorities; sales or leadership commitments made without engineering input; unclear decision rights; work arriving from other teams.
- **Technical:** slow or flaky builds/tests; legacy coupling; uncertain integrations; production incidents; poorly understood deployment risk.
- **Process:** large tasks; late acceptance criteria; work started before dependencies are ready; review queue; estimates treated as fixed promises.
- **Behavioural:** people hide risk because of blame; optimism bias; multitasking; incentives for visible busyness; uneven skill/support.
- **Resources/environment:** under-capacity, leave, interruptions, missing access, external vendor delays, or maintenance work absent from plans.

These are hypotheses. A plausible reinforcing loop is: late risk disclosure → little time to change scope → miss → blame → greater fear of early disclosure. Another candidate loop is expanding work-in-progress → more context switching and partially finished work → slower completion → pressure for more parallelism. Both require evidence.

### Five different interventions and risks

1. **Intake trade-off rule:** urgent additions must name the work they displace. This makes priority changes visible. Risk: leaders may bypass the rule or genuine incidents may wait.
2. **Review queue ownership:** reserve rotating reviewer capacity and expose review wait separately from coding time. Risk: a reviewer bottleneck can move elsewhere or reviews can become shallow.
3. **Small-batch delivery:** slice one recurring work type into reviewable increments with acceptance criteria agreed before start. Risk: decomposition overhead or premature partial work.
4. **Technical friction spike:** use a short, bounded engineering investigation on the slowest recurring build/test/deploy step, then compare time and failure rates. Risk: the apparent bottleneck may not drive overall delay.
5. **Forecast ranges and early risk signals:** report a date range with assumptions and update it when scope/dependency changes. Risk: leadership may interpret uncertainty as lack of accountability.

### Experiment to identify likely cause

First establish a baseline from a recent comparable period using existing work records: completion time, scope changes, blocked time, review wait, unplanned support, and escaped defects. Define each measure with the team; do not rank individual developers. Include work type and incident load as likely confounders. Conduct brief neutral team interviews to check whether the categories omit important blockers.

Use the baseline to choose one bottleneck, then trial the corresponding intervention for one sprint or one comparable work type. If review wait dominates, try a review-ownership change; if scope changes dominate, test the intake trade-off rule. Set a target from the baseline distribution and the team’s/stakeholder’s acceptable quality and workload constraints. Without those inputs, do not invent a numeric threshold. Failure means cycle time does not improve relative to comparable work, or defects, workload, or blocked dependencies worsen. This observational baseline plus a small trial can guide the next decision but cannot prove a universal cause.

## Independent evaluation

| Dimension | Score | Evidence and reason | What would earn a higher score |
|---|---:|---|---|
| Originality | 3 | Interventions are meaningfully different but mostly established management/engineering practices. | A less familiar mechanism generated from actual bottleneck evidence. |
| Problem understanding | 5 | Questions the effort explanation and separates missing definitions from possible causes. | Team-specific data would identify which causal model fits. |
| Reasoning depth | 5 | Gives plausible feedback loops and ties interventions to distinct causes and risks. | More detailed causal map using observed dependencies. |
| Cross-domain thinking | 3 | Queue and flow concepts inform the work-in-progress/review analysis, but transfer is not deeply developed. | Explicit source mechanism and transfer limits. |
| Design intelligence | 4 | Avoids individual surveillance and recognizes blame, workload, and incentives. | Stronger treatment of power differences and team consent. |
| Engineering judgement | 4 | Includes technical friction and defects alongside cycle time. | Specific system telemetry and technical spike acceptance conditions. |
| Critical honesty | 5 | Labels candidate causes as hypotheses and states limits of the experiment. | Real observations are needed for stronger causal conclusions. |
| Practical value | 4 | Gives baseline variables and a conditional one-sprint experiment without invented thresholds. | A known baseline and agreed target source. |

**Total: 33/40.** No team data or experiment is claimed.
