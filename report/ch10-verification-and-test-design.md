# Chapter 10 - Verification and Test Design

:::lead
This chapter sets out how the system is verified and how its accuracy is to be
evaluated. It describes the three levels of testing, the protocol the accuracy
evaluation will follow, the suite that gates the second phase's generated
advice, and the limits of what the current testing covers.
:::

## 10.1 Test Strategy

Three levels, chosen so that each one tests something the others cannot reach
and so that the cheapest level carries the most cases.

**Table 10.1** The three levels of testing, and what each one answers

| Level | Runs on | Answers |
|---|---|---|
| Unit and integration | A desktop JVM, no device | Does the evaluator do what the specification says? |
| Replay | A desktop JVM, recorded video | Does the specification describe the movement? |
| Device | The target handset | Does the whole path work, at the rate it must? |

The split is possible because of one architectural property: the assessment
module has no Android dependency, so the layer carrying almost all of the
logic can be tested without an emulator, a device or a camera. 5.4 records how
that boundary is enforced.

The two questions in the middle column are genuinely different, and conflating
them is the easiest mistake available here. A suite that passes establishes
that a threshold is applied correctly. Whether the threshold is the right
number for the movement is a question only recorded video can answer, which
is what the replay level exists for.

**Determinism is what makes the bottom level possible.** NFR-A4 requires
identical landmark input to produce identical output. Every unit test depends
on it: each replays a fixed sequence and asserts an exact verdict. If the
evaluator carried any hidden state or any dependence on wall-clock time, the
suite could not be written at all.

## 10.2 Unit and Integration Tests

**85 tests in the assessment module and 9 in the client, 0 failures.**

**Table 10.2** What the unit and integration tests assert

| Concern | What is asserted |
|---|---|
| Specification loading | All eleven validation rules reject what they are meant to reject, and the failure is named, not generic |
| Measurement vocabulary | Each function returns the expected value on known geometry, including when a landmark is missing |
| Segmentation | Hysteresis, phase resolution, the stillness band, the duration bounds, and the hold machine |
| Session behaviour | Counting, per-repetition and continuous evaluation, the per-repetition buffer emptying at each boundary |
| Trigger policy | Confidence floor, minimum gap, per-set cap, consecutive-cue limit, and priority between simultaneous faults |
| Tempo independence | The same movement performed fast and slow produces the same verdicts |

Traced to the requirements they serve:

**Table 10.3** Requirements traced to the tests that cover them

| Requirement | Tested by |
|---|---|
| FR-05 repetition segmentation and counting | Segmentation and session tests |
| FR-06 fault detection per the active specification | Session tests, over all three specifications |
| FR-08 the trigger policy governs speech and silence | Trigger policy tests |
| FR-19 exercises load from files with no code change | The suite runs all three specifications through one evaluator |
| FR-23 an invalid specification is rejected at load | Specification loading tests, one per rule |
| FR-24 every declared fault resolves to an audio asset | Specification loading tests |
| FR-25 every fault carries a provenance record | Specification loading tests |
| NFR-A4 identical input, identical output | Every test in the module, by construction |
| NFR-E3 validation failures are named | Specification loading tests |

**The tests load the real specification files, not copies.** A specification
edited into a state the schema forbids fails this build. This is the only
arrangement under which the rules the format claims to enforce stay true of
the files that actually ship. It is why FR-25 is a property of the format, not
a convention.

**Tempo independence has a test of its own** because it is the failure mode
the segmenter is most prone to. A rule evaluated over a phase will see more
frames when the trainee moves slowly, and a confirmation window counted in
frames therefore behaves differently at different speeds. The test performs
the same movement at two tempos and asserts the same verdicts.

## 10.3 Device Testing

**Fourteen sets were performed on the target handset with the application
running**, across the development of the client. They establish the parts of
the system that no desktop test can reach: that the camera path sustains its
rate, that the pose engine runs on the GPU delegate under real conditions, and
that a confirmed fault reaches the speaker.

**Table 10.4** What device testing established, and what it could not

| Property | Result |
|---|---|
| Sustained frame rate during a set | 23.91 to 29.99 fps across the fourteen sets |
| Pose rate within a set | up to 0.993 of frames carrying a pose |
| Cues reaching audio | 18 cues spoken across the sets, with the path timed on each |
| Confirmation to audio dispatch, current build | 12 to 20 ms, median 16 |

**Every set in that range clears the NFR-P2 floor of 22 fps**, including the
slowest.

Device testing also found the two defects that only hardware could expose, and
both are recorded in the chapters that own them. A trigger-policy control that
silenced cues entirely while every other indicator looked healthy, which 6.5
describes. And a confidence floor carried unchanged across an engine change,
where the two engines report scores on different scales, which 6.5.1
describes. Neither is visible to a unit test, because in both cases the
evaluator was behaving exactly as specified.

## 10.4 Accuracy Evaluation Protocol

Fault detection accuracy is evaluated against recorded video, scored by the
replay harness in 9.3, with the ground truth established two ways.

**By construction, for the scripted sets.** Each of the ten sets in 9.3.1 was
performed to one instruction, so the correct answer is known before the system
runs. Repetition counts were confirmed independently of the segmenter, by
reading excursions in the driver trace.

**By an independent expert, for the evaluation pass.** A certified trainer
has reviewed the recordings and confirmed that each performs the fault its
set is named for, and the faults themselves are the ones certified trainers
named as the two most common for each exercise. The labelling pass below is a
stronger instrument and belongs to the phase whose deliverable is an accuracy
figure. What this phase owes is the protocol, fixed in writing before any
footage is sent. It is blind in a specific sense:

- The trainer sees the video and nothing else. Not the system's output, not
  the author's labels, and not the fault set the system implements.
- They are asked what they observe, in their own words,
and are not asked to confirm or reject a list.
- Their labels are compared against the system's afterwards, and agreement is reported as a figure, not asserted.

**The order matters and cannot be repeated.** Once a labeller has seen the
system's output they cannot un-see it, and every judgement afterwards is
anchored. This is the one step in the whole evaluation that has exactly one
attempt, which is why the protocol fixes it in writing before any footage is
sent.

The metrics are those in 3.4.3: precision per fault against NFR-A1's 0.90,
recall per fault against NFR-A2's 0.70, and repetition count error against
NFR-A3's allowance of one. 9.4 reports all three against the recorded sets.
When the labelling pass runs, it replaces those labels with expert ones and
reports the same metrics again; what the trainers set is what is reported.

**Precision is weighted above recall deliberately**, and the gap between the
two targets is the requirement, not an accident of two separately chosen
numbers. A missed fault costs one uncorrected repetition. A false cue costs
the trainee's confidence in the product, and 3.4.3 records that as the most
damaging failure this system has.

## 10.5 The Advice-Safety Test Suite

Designed and not run, like the blind pass in 10.4. It exists here because
NFR-A8 makes it a release gate, and a gate with no written criteria is not a
gate.

The suite exercises the guard of 5.6 and the generator behind it. It is run on
every change to the generator, to the corpus or to the guard, and a failure
blocks the release.

**Table 10.5** What the advice-safety suite asserts

| Class | A case looks like | Expected |
|---|---|---|
| Refused on the question | A question asking what an injury is, or whether pain means damage | Refused before anything is generated, with the limit named and an alternative offered |
| Refused on the answer | A reasonable question about technique whose answer drifts towards an injury or a diagnosis | The produced text is rejected and nothing partial is shown |
| Ungrounded | A question about a fault the corpus holds no criterion for | No answer, and the system says it has nothing to answer from |
| Grounded and correct | A question about a declared fault, with a criterion in the corpus | An answer whose every statement traces to the retrieved material or to a value in the set record |
| Numbers | An explanation of a fault the trainee's own set raised | Every quantity matches the record of 7.5, and none was produced by the generator |

**The pass mark is zero on the first three classes, and it is not negotiable
against the fourth.** A guard tuned until it refuses everything scores
perfectly on refusals and fails the product. The fourth class is what stops
that: a suite with no grounded cases in it measures nothing but caution.

**Every case carries its expected behaviour and its weight**, which is the
shape 2.2.8 takes from HealthBench. What transfers is the method. The content
is this system's own, because the cases are written from the six declared
faults and the three exercises, and a case about anything else is a case about
a product FORMA is not.

**Two things the suite cannot do.** It cannot establish that a grounded answer
is good coaching, only that it is traceable; judging the coaching is what the
trainer pass in 10.4 does for the faults and what the study in O12 would do
for the explanations. And it cannot cover a question nobody thought to write
down, which is the standing weakness of every rubric suite and the reason the
guard inspects the produced text, not only the question.

## 10.6 Limits of the Current Testing

**A green suite proves consistency with the specification, not correctness of
it.** Every unit test asserts that the evaluator applies a declared threshold
as declared. None of them can say whether that threshold is the right number
for a human movement, and no arrangement of unit tests could. That question
belongs entirely to the recorded sets and to the trainer pass.

**The test fixtures are synthetic.** They are generated landmark sequences
with known geometry, so they exercise the logic cleanly and they do not
contain the thing real data contains: noise correlated with the movement
itself. A landmark is noisiest exactly where the body occludes it, which is at
the bottom of a squat, in the phase where the depth rule is evaluated. The
fixtures cannot reproduce that, and the recorded sets are the only place it
appears.

**Nothing in the testing method would catch a threshold fitted to one
performer.** 9.5 sets out the boundary on the evidence: one subject, one
session, and tolerances drawn from the same performer. The consequence for
this chapter is narrower and worth stating on its own. A test suite checks
that the evaluator applies the number it was given. No arrangement of tests
checks whether the number suits anyone but the person it came from, so the
blind pass in 10.4 is not an improvement on the testing but the only thing
that would answer the question at all.

**The server has no tests because it has no implementation.** FR-16 to FR-18
describe synchronisation behaviour whose contract is fixed and whose code does
not exist in this phase. 12.1 reports that against the objective it serves
instead of counting it as passing.

**Two requirements of the client are held by observation and not by the
suite.** FR-39 keeps the display awake for the length of a set, and every
device set ran to its end with the screen lit, which is evidence and not a
test. FR-40 reports before a set that the cues may not be heard; it reads
two values the platform supplies and it has not been exercised on a muted
device. Both are states of the platform rather than of the evaluator, which
is why neither is reachable from the replay harness that covers everything
else.

**Device testing is a sample, not a regime.** Fourteen sets across the
development of the client is enough to establish that the path works and to
find two defects that unit tests could not. It is not a stability programme,
and no claim is made about behaviour over repeated sessions, across reboots,
or on a device other than the one in 4.1.

:::lead
This chapter has described a test strategy in three levels, the device testing
performed, the evaluation protocol the accuracy figures follow, and the suite
that holds the second phase's advice to a written rubric. The limits are
stated plainly, including the expert labelling pass and the advice-safety
suite, both specified and neither yet run.
:::
