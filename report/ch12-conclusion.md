# Chapter 12 - Conclusion and Future Work

:::lead
This chapter closes the report. It reports what was delivered against each of
this phase's six objectives, states what the phase establishes and what it
does not, and sets out the work the phase that implements the rest of this
design has left to do.
:::

## 12.1 Delivery Against the Objectives

Against the objectives in 1.3.

**O1, understand the problem. Delivered.** Four commercial products surveyed
in 2.1.2, with 2.1.5 stating where this project sits against them. The six faults
traced to practitioner naming and, for five of them, to a published criterion.
All of it written as numbered functional and non-functional requirements in
Chapter 3, with the response-time budget derived in 3.4.1 and every later
performance figure held to it.

**O2, a detailed design of the software and its interface. Delivered.**
Seven design decisions in Chapter 4, each with its alternatives compared and the
condition that would reverse it. The architecture in Chapter 5, the movement
assessment design in Chapter 6, the detailed design in Chapter 7, and eleven
screens with the flow between them and a navigable prototype in Chapter 8.

**O3, perception and assessment on the phone. Delivered.** MoveNet Lightning
on the GPU delegate, 29.57 fps and 27 ms at the 95th percentile on the target
handset, against requirements of 22 fps and 65 ms. No frame leaves the device
and none is written to storage. Three exercises across two movement
categories, six faults, one generic evaluator with no branch on any exercise
name. Repetition counting exact on all seven counting sets recorded.

**O4, a corrective cue spoken during the set. Delivered.** A pre-authored cue
bank with no language model in the live path. Confirmation to audio dispatch
measured at a median of 16 ms on the device.

**O5, the prototype application, its session history and the second-phase
plan. Delivered.** The application carries the session flow end to end on the
target handset for the three exercises and records sessions locally. The
server-side profile is specified and its contract fixed by FR-16 to FR-18;
building it is second-phase work, which 12.4 plans.

**O6, fault definitions, data and a measurement procedure. Delivered.** Five
of the six faults carry a cited criterion and all six carry a provenance
record, enforced by the format, not by convention. Ten scripted sets, 9,893
frames, with the condition known by construction and the repetition count
confirmed independently of the system. The blind labelling protocol is
written, and a certified trainer has reviewed the recordings and confirmed
that each performs the fault its set is named for. The blind pass itself,
which is the stronger claim, has not been run. The measurement procedure is
written in enough detail to be repeated, and the replay harness that scores it
runs the shipped model.

## 12.2 Concluding Remarks

This phase set out to establish whether a phone can usefully correct a
movement while the movement is still happening. The measurements support yes
for this phase, within the limits 9.5 sets out.

The perception layer holds 29.57 frames per second at 27 milliseconds for the
95th percentile of its per-frame path, on a handset the project already had,
with 2.4 times the required latency margin. Across ten recorded sets and 9,893
frames it did not lose the body once.

The assessment layer counted every repetition correctly across seven sets and
detected every scripted fault. Precision was 0.995 across the five faults
judged frame by frame, and squat depth, which is judged once per repetition,
was raised on 10 of 10 shallow repetitions and none of the 10 clean ones. No
fault fell below 0.957 against a requirement of 0.90. The two faults most at
risk of being confused with one another, a hip dropping and a hip rising, were
separated completely in both exercises that carry them.

Three properties of how that was done matter more than the figures.

**Every cue traces to a published criterion**, and where it does not, the
specification says so in its own fields, not in prose a reader has to find.
Five of six faults carry a source. No threshold does, and that is reported as
a result.

**Every number in this report names the run that produced it.** The two
requirements that were not measured are stated as not measured, in the chapter
that would otherwise have claimed them.

**An exercise is a file, not a release.** Three exercises across two movement
categories run through one evaluator containing no code specific to any of
them, which the suite checks.

## 12.3 Limitations

What the phase does not establish is as clear as what it does, and the report
states each limit where it arises rather than only here.

**The evidence is narrow.** One subject, one session, one handset. The
thresholds were measured from the performer they were later evaluated on, and
the expert labelling pass is written and agreed but not yet performed. 9.5
sets out what that scope supports and what it does not.

**The benchmark reads two of the three stages the requirement covers.** 4.2.5
says so, and the 5 ms that 3.4.1 allocates to evaluation falls outside what it
measures.

**The movement standard is a rule set, not a model.** 4.5.4 gives the
deviations it cannot express, and 6.4.4 records the one fault removed because
the declared camera view cannot observe it.

**A green test suite proves consistency with the specification, not
correctness of it.** 10.6 gives the three defects that passed every test that
existed, and the replay harness of 9.3 exists because of them.

These are the boundary of the claim, and they are where the next phase starts.

## 12.4 Future Work

The design in Chapters 5 to 7 covers the whole product. What the next project
implements is the part of it this phase did not, and the intent is to finish
it there.

![The second phase by sprint, in the order its dependencies force](figures/out/fig-12-1-second-phase-plan.png)

**Figure 12.1** Six workstreams, one to a sprint. The server is first because everything after it needs a profile and a history to read; the study is last because it measures what the five before it produced.

**Table 12.1** The second phase, sprint by sprint

| Sprint | What it builds | Why it sits here | Objective |
|---|---|---|---|
| 1 | The server: the four entities of 7.6, the endpoints FR-16 to FR-18 and FR-30 fix, and authentication | Everything after it needs a profile and a history to read | O11 |
| 2 | The device store moved to the schema in 7.6, and synchronisation against the server | The client has to speak the protocol before anything can be personalised | O11 |
| 3 | The retrieval corpus indexed, and the coaching layer that explains a fault between sets | The corpus is the provenance the specifications already carry, so it exists before the layer that reads it | O7 |
| 4 | The safety guard, its criteria, and the test suite run as a release gate | A generated answer is not shippable until the thing that refuses one works | O8 |
| 5 | Programme generation from session history, and exercises added to measure what each one costs | Both need history that has accumulated, so they come after synchronisation | O9, O10 |
| 6 | The study with real trainees | It measures the product the five sprints before it produced | O12 |

**What the next project inherits.** The requirements of both phases in
Chapter 3, the decisions in Chapter 4 with the condition that would reverse
each one, the architecture in Chapter 5, the assessment design in Chapter 6,
the detailed design and the three stores in Chapter 7, and the interface in
Chapter 8. It also inherits the apparatus that measures them: the benchmark
application, the replay harness, and ten scored recordings against which any
change to the evaluator can be checked before it ships.

**What it adds** is O7 to O12. Nothing in 1.4.3 is added in either phase.

**The order is set by dependency, not by preference.** The server is first
because a profile is what a session attaches to, and the coaching layer, the
programme and the study all read history that does not exist until
synchronisation does. The two sprints that generate language come after the
two that do not, which is also the order in which they can be tested.

**The plan will move once it meets the work**, which is true of every plan and
is the reason it is written down. What it fixes is the order and the
dependency behind each step. A sprint that slips moves the ones after it and
changes nothing about which of them has to come first.
