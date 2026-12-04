# Chapter 2 - Background and Related Work

:::lead
This chapter has three parts. What a person who wants their technique watched
can already buy, and what none of it provides. What a reader needs in hand to
follow the design that answers it. And the technologies this phase is built
from.
:::

## 2.1 Market Survey

Four products are surveyed here. How they were chosen, what each one does, who
each one is sold to, and what none of them provides.

### 2.1.1 Survey Method

Four commercial products were surveyed in September 2026. A product had to
meet three conditions.

First, it claims to observe a user performing an exercise and give feedback on
how the movement was performed. Products that only count repetitions, only
prescribe a programme, or only track heart rate were excluded.

Second, it addresses general strength or bodyweight training. Products confined
to a single specialised discipline were excluded, because their movement
vocabulary and their failure modes do not compare.

Third, enough is published about it to place it on the criteria below. Where a
vendor publishes nothing on a criterion the table says so, because a blank read
as a zero would invite conclusions the survey cannot support.

**Table 2.1** The criteria the four surveyed products are compared against

| Criterion | Why it is compared |
|---|---|
| Who it is sold to | Whether the person training buys it, or an organisation does |
| Hardware required | Decides the addressable market and the setup friction |
| Inference location | Drives latency, privacy exposure and running cost |
| Feedback timing | During the repetition, after the set, or later |
| Feedback modality | Whether the user must look at a screen |
| Coverage | How many movements the product claims |
| Explains the cause | Whether the product says why, not only what |
| Published evaluation | Whether an accuracy claim can be checked |

The survey establishes what each product claims and is reported to do. It does
not establish how well any of them works, and 2.1.3 explains why no survey could.

### 2.1.2 The Four Products

**Table 2.2** Four commercial products, who each is sold to, and what each asks of the user

| Product | Sold to | Hardware and inference | Feedback | Coverage |
|---|---|---|---|---|
| Kemtai | Organisations | Any device with a camera, processed on that device | Real-time, audio and visual | 2,000+ exercises and movement variations |
| Zing Coach | Gym operators | Phone camera, cloud | Real-time form monitoring, on screen | Almost 500 exercises |
| AiKYNETIX | Organisations | Phone camera, cloud | A report in under 60 s, from a recorded clip | 22 activities, from walking gait to weightlifting |
| FormCheck AI | Individuals | Phone camera, cloud | After the set, on screen | Not published |

Three of the four rows come from the vendor's own published material: (Kemtai
product site), (Zing Coach partner announcement) and (AiKYNETIX product site).
FormCheck AI publishes no technical description of its own, so its row says so
where nothing is published and otherwise states only what every available
account of it agrees on. It is the one row with no vendor source behind it.
Prices are left out. They move with the sign-up path, no vendor publishes a
single figure, and price is not one of the criteria in Table 2.1.

Four patterns are worth drawing out.

Three of the four run inference in the cloud. That places a network round trip
inside the feedback path, and it gives the vendor a cost for every repetition
observed, which has to be recovered from the subscription.

Only one of the four speaks. Of the other three, Zing Coach puts its
correction on a screen while the set is running, which is not something a
trainee can read at the bottom of a squat, and the remaining two say nothing
until the set is over. The one that does speak is a platform a clinic or a
digital health provider buys, and the trainee reaches it through them.

Two of the four cannot reach a repetition while it is happening. FormCheck
AI returns its analysis after the set has finished, and AiKYNETIX works from a
recorded clip and returns a report in under a minute. Neither can change the
repetition it is describing. Feedback that arrives after the movement is
review, not coaching.

Three of the four are not sold to the person who trains. Kemtai asks for a
business email and groups its customers as health systems and clinics, digital
health platforms, and medical device and pharmaceutical companies (Kemtai
product site). Zing Coach sells to gym operators and runs under their brand: at
New York Sports Club its technology is the club's own coach (Zing Coach partner
announcement). AiKYNETIX groups its solutions as sports performance, healthcare
and workplace wellness, and markets to physical therapists (AiKYNETIX product
site).

The one product sold directly to a person training alone, FormCheck AI, is also
the one whose feedback arrives after the set is over. Nothing in this survey is
both bought by the trainee and able to speak during the repetition. That
combination is what FORMA is built to be.

### 2.1.3 The Three Unanswered Questions

Three questions were put to all four products.

**Table 2.3** Three questions put to all four products, and which of them answer each

| Question | Products that answer it |
|---|---|
| Does it explain the cause of a fault, or only name it? | None during a set |
| Does it publish how its accuracy was evaluated? | None |
| Does it state how a new exercise is added? | None. Coverage is announced as a number, never as a mechanism |

The second row matters most. An accuracy figure published without the
procedure, the data and who labelled it cannot be checked or compared, so a
buyer has no basis for preferring one product's accuracy over another's. That
is not an accusation: publishing an evaluation earns a vendor nothing and no
regulation requires it. It does leave a gap this project is in an unusual
position to close.

### 2.1.4 Language

None of the four surveyed products offers coaching in Vietnamese. Where a
product states its languages, Vietnamese is not among them: Kemtai publishes
the locales its embeddable supports (Kemtai developer documentation), Zing
Coach lists English, Spanish and French on Android and adds German and
Brazilian Portuguese on iOS (Zing Coach help centre), and AiKYNETIX and
FormCheck AI publish no list at all. Where Vietnamese does appear it is store
metadata, which describes the listing, not the spoken coaching.

The finding is therefore the narrow one: no product was found that delivers
spoken coaching cues in Vietnamese during a set. For a product whose feedback
path is audio by design, and whose users train in Vietnamese, that is not a
cosmetic difference.

### 2.1.5 FORMA's Position

No product in the survey offers the properties below as a set.

**Table 2.4** Where FORMA differs from the four surveyed products

| | FORMA | Kemtai | Zing Coach | AiKYNETIX | FormCheck AI |
|---|---|---|---|---|---|
| Inference on the user's own phone | **Yes** | Yes | No | No | No |
| No network in the feedback path | **Yes** | Yes | No | No | No |
| Speaks while the set is running | **Yes** | Yes | No | No | No |
| Evaluation method published | **Yes** | No | No | No | No |
| States how an exercise is added | **Yes** | No | No | No | No |
| Vietnamese without a code change | **By design** | No | No | No | No |

The first three rows are read from Table 2.2, the next two from Table 2.3,
and the last from 2.1.4. The table states where FORMA differs, not where it competes: on coverage the
products are far ahead, Kemtai with over two thousand movements against the
three built here. Kemtai is also the only product that matches FORMA on any
row, and it matches on three.

Four properties carry the difference.

**A phone the user already owns, and an application the trainee installs.**
Kemtai also keeps inference on the device and records no video, so that
property it shares. What it does not share is who holds it: a clinic or a
digital health platform buys Kemtai, and the trainee reaches it through them.
The other three send the user's video to a server. FORMA needs no account, no
upload, no network, and nobody to buy it on the trainee's behalf.

**It speaks while the user is still moving.** A person at the bottom of a
squat cannot read a screen. One of the four corrects them there anyway, and
the two that neither speak nor show anything in time arrive after the set has
finished. During a set, audio is not an enhancement of the interface; it is
the interface.

**It is built so that coaching in Vietnamese is an act of authoring.** No
surveyed product offers coaching in Vietnamese. Every spoken line is a pre-authored
asset keyed by language in the specification files, so a Vietnamese cue set is
recorded and dropped in, with nothing in the feedback path altered. That set
has not been authored: the bank holds English and this phase leaves it there.

**A new exercise is a specification file, not a release.** Three exercises run
through one evaluator with no exercise-specific code in it. No product in the
survey states how an exercise is added; coverage is announced as a number and
the mechanism behind it never described.

Underneath these four is a quieter one: they can be checked. Every cue traces
to a published fault taxonomy, and every figure this project reports names the
procedure that produced it.

## 2.2 Theoretical Background

What a pose model actually returns, what can be measured from it, how a
repetition is bounded in time, and what decides whether any of it runs fast
enough on a phone. Then the published work the design builds on, and where the
fault definitions come from.

### 2.2.1 The Output of a Pose Model

A pose estimation model takes one image and returns a fixed list of body
keypoints. Each keypoint is a position in the image and a confidence between
zero and one. There is nothing else in the output: no identity, no velocity,
no notion that a repetition is under way.

Two things follow, and much of Chapters 5 and 6 rests on them.

**The model is stateless and per-frame.** It does not know the previous frame
existed. Anything that depends on time, which includes counting a repetition
and catching a fault that develops across a thirty-second hold, is built above
the model, not inside it.

**The list of keypoints is fixed by the model's topology.** A joint the
topology does not contain cannot be measured, however accurate the model is.
Two topologies are in use in this field, and Figure 2.1 sets them side by
side.

![The COCO and BlazePose keypoint layouts, side by side](figures/out/fig-2-1-keypoint-topologies.png)

**Figure 2.1** The two keypoint topologies. The torso and the limbs are the same twelve points in both, and every fault this project detects is expressible in either layout. COCO stops at the ankle, so a rule that needed a heel or a toe could not be written against it at all. Topology decides what can be measured; speed decides only how often, and 2.2.5 compares the engines on speed.

Of the two parts of a keypoint, confidence is the one most easily ignored. A
keypoint hidden behind the body is still returned, with a low confidence attached, so a
measurement is only as trustworthy as the weakest keypoint it reads. A system
that does not check confidence will report a fault it could not see.

### 2.2.2 Measurement from Keypoints

Everything this system judges is geometry over those keypoints, and the two
constructions in Figure 2.2 carry all of it.

![An angle at a joint, and a segment measured against the vertical](figures/out/fig-2-2-two-measurements.png)

**Figure 2.2** The two constructions every rule is written from. An angle needs three keypoints, the joint and the point either side of it. An inclination needs two keypoints and the vertical of the image. Both are read from the keypoints alone, and 6.2 defines the five measurement functions they supply.

Both are computed from ratios of differences, so neither changes when the
whole frame is scaled. Moving the trainee closer to the camera changes every
pixel distance in the frame and changes neither quantity. That is what makes
an absolute criterion possible: a rule can require the knee angle to pass
below a stated value without measuring the trainee first, and the same number
holds for a tall person and a short one.

Neither quantity is a physical measurement. A pixel is not a length, the image
plane is not metric, and the coordinate space the engine returns is not
square, so an angle read from it is not the angle the body made. The numbers
are consistent for a fixed camera geometry, which is what a threshold is set
against. 6.2.1 states that consequence in full, and 6.2 sets out what it costs
each measurement function.

### 2.2.3 Repetition Boundaries

Counting is not a property of a frame. A repetition is an interval of time,
opened when a chosen signal crosses a bound in one direction and closed when
it crosses back.

Two consequences follow. A single threshold counts noise twice, because a
signal resting on the bound crosses it repeatedly, so entry and exit need
separate bounds. And a static hold is the same machine with the entry test
reversed: a plank opens its segment when the signal rises past a bound, and
reports seconds instead of a count. 7.4 draws both machines side by side.

### 2.2.4 On-Device Inference

A model on a phone runs through a delegate, which decides what executes it:
the CPU, the GPU, or a vendor accelerator reached through the platform's
neural network API. That choice moves latency further than the choice of model
does, which is why 4.2 measures engines and delegates together, not engines
alone.

Quantisation is the other lever. Holding weights in eight bits instead of
thirty-two makes a model smaller and usually faster, at some cost in numerical
precision.

The quantity that decides whether feedback arrives is per-frame latency, not
the average frame rate. A system can average thirty frames per second and
still miss a cue, if one frame in twenty takes two hundred milliseconds and
that frame is the one where the fault appears. 3.4.1 derives the budget this
project is held to.

### 2.2.5 Mobile Pose Estimation Engines

**Table 2.5** Mobile pose estimation engines, and what their authors publish about each

| Engine | Keypoints and topology | What its authors publish | Source |
|---|---|---|---|
| BlazePose | 33, including heel and foot index | Over 30 fps on a Pixel 2, single person | (Bazarevsky et al., 2020) |
| MediaPipe Pose Landmarker | 33, the shipped form of BlazePose | Lite, Full and Heavy variants | (Google MediaPipe documentation) |
| MoveNet | 17, COCO topology | Pixel 5 latency and COCO mAP published | (TensorFlow Blog, MoveNet, 2021) |
| RTMPose | Configurable, COCO topology by default | Real-time multi-person | (Jiang et al., 2023) |

All four claim real-time operation on a commodity phone, and one of them
publishes a rate in a form this table can carry. None of it establishes
performance on this project's device, and none of it is carried forward as
though it did.

Two output topologies run across the four. The COCO seventeen-keypoint layout,
which MoveNet and RTMPose use, stops at the ankle with no heel and no toe,
while BlazePose and its shipped form carry thirty-three points including
both. Topology is the stronger
constraint where a fault depends on a landmark the layout does not contain,
because no amount of speed recovers a point the model never emits. Every fault
this project retains is expressible in either layout, so topology does not
settle the choice; measurement has to, and no figure in the table can stand in
for it. 4.2 shortlists on this evidence and then settles what is left on the
target handset, with a benchmark application built for that one job and
described in 9.3.2.

### 2.2.6 Movement Assessment from Skeleton Sequences

**Table 2.6** Published systems that assess movement from skeleton sequences

| System | What it does | Data it used |
|---|---|---|
| Pose Trainer (Chen and Yang, Stanford, 2020) | Form recommendations for four exercises, evaluating geometric heuristics against learned classifiers | Over 100 videos the authors recorded, correct and deliberately incorrect |
| Fitness-AQA (Parmar, Gharat and Rhodin, ECCV 2022) | Self-supervised representations for workout form assessment | Real gym video, form errors annotated by professional trainers |
| EC3D (Zhao et al., ACCV 2022) | Graph convolutional network over pose sequences, identifying the mistake and proposing a correction | Squat, lunge and plank, correct and with deliberate mistakes, four subjects |

All three analyse recorded sequences after the fact. Offline, the whole
repetition is available before a verdict is required. Live, the system has to
commit while the movement is still happening and while a cue can still change
it. That is a different problem, and the accuracy figures these systems report
do not transfer to it.

### 2.2.7 Provenance of the Fault Definitions

Six technique faults across three exercises: in the squat, shallow depth and
forward lean; in the push-up and in the plank, the hips sagging and the hips
piking. Certified trainers named two faults for each exercise, and each was
then matched to published work. Four further faults were considered and
excluded, with the reason recorded in the specification file.

The Functional Movement Screen supplies scored observational criteria for the
Deep Squat and the Trunk Stability Push-up (Cook, Burton and Hoogenboom 2006),
covering both squat faults and push-up hip sag. The plank endurance test
termination criterion names the hips lowering and the pelvis rising (Eimiller
et al., 2025; Rodríguez-Perea et al., 2025), which are the two plank faults;
these are termination rules, not a taxonomy annotated by trainers, which the
specification file records as weaker evidence. Fitness-AQA corroborates
shallow squat depth, though on barbell movements this project does not cover.
Five of the six faults carry a cited criterion on that basis. Push-up piking
does not: it rests on symmetry with a sourced fault, which is an argument, not
a citation, and the specification file marks it unsourced.

What no source supplies is more consequential. Each establishes that a
deviation is a fault and gives an observable condition for recognising it. None
gives the quantity at which it begins. The specifications record the taxonomy
source and the threshold source as separate fields, and the threshold field is
empty throughout, so no result here can be reported without stating how its
threshold was derived.

### 2.2.8 Grounding Generated Text in a Source

The second phase puts a language model between the assessment layer and the
trainee, and a language model that is asked about technique will answer
whether or not it has anything to answer from. Two mechanisms bound that, and
both are already in this system and neither has to be built.

**The first is retrieval.** The model is given material fetched for the
question before it answers, and is constrained to what that material says.
What makes this workable here is that the material exists and is already
cited: 2.2.7 records that every fault definition in this system is traced to a
published criterion, and 6.4.2 records that the specification format refuses a
fault without one. The corpus is the provenance the format already enforces,
keyed by the fault code the evaluator emits, so the question of what a piece
of advice is about is answered by a measurement, not by matching text.

**The second is evaluation against a written rubric.** A safety property
stated in prose cannot be regression-tested. Stated as cases with expected
behaviour, it can. The precedent is HealthBench (Arora et al., 2025), which
evaluates a model's answers to five thousand health conversations against
rubric criteria written by physicians, each criterion carrying its own weight
and its own axis. It is cited here for its method, not its content: FORMA is
not a medical system and must not become one, which is the whole point of the
refusal in 1.4.3. What transfers is the shape, a suite of cases with expected
behaviour, run as a gate and not read as a report, which is what NFR-A8 makes
a release condition and 10.6 designs.

Neither mechanism makes a generated sentence true. Retrieval bounds what the
model has to work from, and a rubric suite measures how often the bound held.
Both are weaker than the guarantee Module 1 offers, where a cue is a
pre-authored line selected by a fault code and there is nothing to generate.
That difference is why the two modules are separated and why 4.4 keeps the
model out of the live path.

## 2.3 Technology Stack

The design chapters name each technology where they use it. This section
states them once, together, with what each is there to do.

**Table 2.7** What each part of the system is built with

| Part | Built with | What it is there to do |
|---|---|---|
| Mobile client | Kotlin, Jetpack Compose, CameraX | The session flow, the interface and the camera feed |
| Frame delivery | Kotlin Flow | Carries frames and results between layers without blocking the camera |
| Pose estimation | TensorFlow Lite, GPU delegate, MoveNet | Turns one frame into keypoints |
| Assessment | Kotlin, no framework | Evaluates a specification against each pose |
| Exercise specifications | JSON | Declares the measurements, phases and faults of one exercise |
| Spoken cues | Pre-rendered audio assets | Says the line a fault code selects |
| Server, specified | FastAPI over SQLite | Holds the profile and the session history, in the second phase |
| Measurement | The benchmark application, the replay harness | Produce the engine figures and the fault figures in Chapter 9 |

### 2.3.1 The Mobile Client

The application is Kotlin on Android, with the interface in Jetpack Compose
and the camera in CameraX. Frames and results move between the layers as
Kotlin Flows, which is what keeps the camera from waiting on anything
downstream. A frame arriving while the engine is busy is dropped and never
queued, and 5.5.2 sets out why dropping is the correct behaviour.

Spoken cues are pre-rendered audio assets played by the client, not speech
synthesised at the moment of playback. 4.4 compares the two. The reason in one
line is that a bank of fixed lines can be checked before it ships and costs
nothing at the moment it is needed.

### 2.3.2 Inference and the Model

Pose estimation runs through TensorFlow Lite with the GPU delegate, executing
MoveNet. MediaPipe Pose Landmarker was the measured alternative and carries
the BlazePose topology of Figure 2.1. Eight configurations of the two were
benchmarked on the target handset before either was chosen, which 4.2 reports.

### 2.3.3 The Assessment Library and Specification Format

The assessment layer is plain Kotlin with no framework. It reads an exercise
specification, a JSON file declaring the measurements an exercise uses, the
phases it passes through and the faults it can raise, and evaluates that
specification against each pose. No code in it names an exercise. Adding one
is adding a file, which is the claim 4.6 makes and Chapter 6 defines the
format for.

### 2.3.4 The Server and the Tooling

The server is specified and not built in this phase. Its shape is a single
FastAPI service in Python over SQLite, holding the user profile and the
session history that FR-16 to FR-18 describe, and 12.4 places building it in
the second phase.

Two tools sit outside the product and produce the engine figures and the fault
figures this report states. The benchmark application is a separate Android
application that drives the pose engine and nothing else, so a frame rate it
reports is the engine's, not the product's. The replay harness runs recorded
video through the assessment library the application ships with, so a fault
figure comes from the same code the trainee would run. 9.3 describes both, and the
repository in Appendix A holds every run.

:::lead
This chapter has shown that three of the four surveyed products send the
user's video to a server, and that only one of them says anything out loud. It has set out what a pose model returns and what
can be measured from it, shown that the fault criteria and a pose engine fast
enough for a phone both already exist, and named the technologies the rest of
the report is built from. What remains is to assemble them and to judge where
the thresholds sit.
:::
