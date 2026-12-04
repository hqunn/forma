# Chapter 11 - Project Management

:::lead
This chapter reports the project against its plan. It covers the process and
the schedule, the risks and how they were handled, and what each sprint
produced. The plan for the phase that implements the rest of this design is
in 12.4.
:::

## 11.1 Process and Schedule

The project ran across one semester as a solo build, with the supervisor
setting the deliverable at a progress meeting early in it: *concentrate on the
justification, on why each choice was made*, with a proof of concept, a
demonstration and a prototype as the evidence. Everything after that meeting
was planned against that definition, not against shipping a product.

**Table 11.1** The sixteen-week plan against what was delivered

| Window | Planned | Delivered |
|---|---|---|
| A, survey and scope | Market survey, engine shortlist, requirements, the first design decisions | Delivered. Four products surveyed, five engines shortlisted on published evidence, the fault taxonomy located in the literature |
| B, measurement | Benchmark application, engine measured on the target device, the stack settled | Delivered. It shares no source with the client, and its runs are dated and kept |
| C, build and evidence | The assessment layer, the client, the specifications, the prototype, the report | Delivered. The library built as a module of its own, three specifications authored, ten sets recorded and scored, and the prototype navigable on the handset |

**The structure of this report follows the supervisor's direction rather than
the faculty template.** The template has no natural home for either the market
comparison or the justification layer, which are the two things he grades
hardest, and that is why Chapters 2, 4, 7 and 8 stand as chapters of their
own.

## 11.2 Risk Management

**Table 11.2** The risks on the register, and which ones materialised

| Risk | Materialised | Outcome |
|---|---|---|
| The handset cannot sustain the frame rate | No | 29.57 fps at the camera ceiling, with 2.4 times the latency bound in hand |
| No labelled training data exists for this project | Yes, as expected | Answered by design: geometric constraints, not a learned classifier, 4.5 |
| Published sources give criteria but not thresholds | Yes | Every threshold measured and labelled as measured; the provenance field makes the gap visible instead of hidden |
| A fault is not observable in the declared camera view | Yes, twice | Each removed, not approximated, with the reason in the specification file |
| Thermal throttling over a long session | Yes, and bounded | The device throttles inside the first three minutes and then holds: 25.00 fps at the worst of twenty windows, against a floor of 22 (9.4.1) |
| A defect invisible to the test suite | Yes, three times | Found on the device and in recorded video, which is why the replay harness exists |

Two of these are worth more than a table row.

**The absence of labelled data was the binding constraint on the whole
design**, and it was identified at the start, not discovered later. It is what
removes three of the four assessment approaches in 4.5, and the declarative
format in 4.6 exists because of it. A risk that shapes the architecture is
better handled early than mitigated late.

**The defects that unit tests could not see** were the most expensive class of
problem in the project, and all three shared a shape: the evaluator behaved
exactly as specified, and the specification described something the movement
does not do. A threshold set against the engine's noise rather than against the
movement, a repetition bound set from anatomy instead of from the
measurement, and a trigger control counted in the wrong unit. None is a coding error and none would fail a test. The offline
replay harness was built in response.

## 11.3 Implementation Diary

11.1 gives the plan as three windows. This section gives the same period at
the resolution the work was run and reported at: a sprint of two weeks,
closing with a report to the supervisor. Eight sprints cover the sixteen weeks
from 17 August to 6 December 2026. Window A is sprints 1 and 2, window B is
sprints 3 and 4, and window C is sprints 5 to 8.

Every entry is a fact the report states elsewhere, and the section that
carries the result is named beside it. Every run named is one the repository
in Appendix A holds.

**Table 11.3** The project sprint by sprint, and where each result is reported

| Sprint | What the sprint produced |
|---|---|
| 1, window A<br>17/08-30/08 | The problem framed and the scope fixed: three exercises, one handset, one camera position, and the two exclusions that hold across both phases (1.4). The objectives of both phases written and numbered (1.3). The topic registered. The survey method and the rule for admitting a product to it defined (2.1.1) |
| 2, window A<br>31/08-13/09 | Four commercial products surveyed against what their own vendors publish, and the three questions none of them answers recorded (2.1.2, 2.1.3). The language finding and the position it leaves for this product (2.1.4, 2.1.5). The theoretical ground read and written: what a pose model returns, measurement from keypoints, repetition boundaries, and the cost of inference on a handset (2.2.1 to 2.2.4). The fault taxonomy traced to published criteria, and a taxonomy source separated from a threshold source, which is the distinction 6.4.2 rests on |
| 3, window B<br>14/09-27/09 | Five pose estimation engines shortlisted on published evidence and licence (4.2.1). The actors, the use cases and their flows written (3.1, 3.2). Thirty-seven functional requirements across three modules, each with the criteria its acceptance is judged against, and thirty-three non-functional requirements with a verification method named for each (3.3, 3.4). The response-time budget derived from a repetition instead of assumed, which fixes 300 ms to the first audible sample, 240 ms for the part the application controls, and a floor of 22 fps (3.4.1) |
| 4, window B<br>28/09-11/10 | The benchmark application built as an application of its own, sharing no source with the client, so that what it reports is the engine and not the client around it (4.2.2). Eight configurations of two engines measured on the target handset (4.2.3). A ten-minute endurance run and a cold reading taken against the same configuration warm, which is why NFR-P4 exists as a measured requirement and not an assumed one (9.4.1). The client framework, the location of the computation and the server decided (4.3), and the architectural style settled against its alternatives (4.7) |
| 5, window C<br>12/10-25/10 | The assessment library built as a plain Kotlin module with no Android dependency, which is the boundary 5.4 enforces and the reason a replay harness is possible at all. The specification format defined, validated at load, and rejected whole where validation fails (6.1). The repetition driver, its hysteresis bounds and the phase segmentation implemented, and the first specification authored for the bodyweight squat (6.3). The client joined to the library through the frame adapter (5.5, 7.3) |
| 6, window C<br>26/10-08/11 | The chosen engine verified against the other engine measured, over four 60-second runs with the subject still, which rules out the class of integration defect that transposes a landmark while leaving every value inside its valid range (4.2.4). Every threshold derived from recorded video against a measured neutral instead of set at zero (6.4.2, 6.4.3). The push-up and plank specifications authored, the hold segmenter added for the plank (6.3.1), and the cue bank pre-rendered behind the trigger policy that gates it (6.5) |
| 7, window C<br>09/11-22/11 | Ten sets recorded and labelled, and the replay harness built so that the shipped model runs over recorded video with the handset's own floors, smoothing and rules (9.3). Accuracy measured across perception, repetition counting, fault detection and the feedback path on the device (9.4). One fault removed after the recordings showed it is not observable in the declared camera view, with the reason kept in the specification instead of deleted with it (6.4.4). Unit, integration and device testing established, and the advice-safety suite designed against the module it will gate (10.2 to 10.5) |
| 8, window C<br>23/11-06/12 | The interface implemented across the eleven screens this phase builds, and the prototype drawn for all seventeen (Chapter 8). The account the second phase hangs its profile on designed, which is what put the account screens and the route back in on the list (8.3). Three requirements the interface work surfaced added to it: the reset, the display staying awake during a set, and the report that the cues may not be heard (FR-38 to FR-40). The second phase designed to the depth the first was: its use cases and requirements (3.2.3, 3.3.3), its place in the architecture (5.6), and the three stores and the retrieval corpus it needs (7.6). The report assembled against the structure the supervision set, with every figure drawn from the run that produced it |

**The order of the work is the order of the dependencies.** Nothing was
measured before there was a requirement to measure it against, nothing was
built before the measurement that chose its parts, and nothing was evaluated
before the specifications it would be evaluated on existed. The three windows
in 11.1 are that same order at a coarser grain.

:::lead
This chapter has reported the project against its plan: three windows, six
risks of which four materialised, and the record of what each sprint
produced. The delivery
against each objective, and the plan for the phase that implements the rest
of this design, are in Chapter 12.
:::
