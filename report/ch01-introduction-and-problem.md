# Chapter 1 - Introduction and Problem

:::lead
This chapter sets out the problem the project addresses and what it
undertakes to build against it. It states the six objectives, the boundary of
this phase, what exists at the end of it, and how the report is arranged.
:::

## 1.1 Motivation

Most people who train do so without anyone watching them. That is the ordinary
case, not the deprived one, and it is the case this project is built for.

In Vietnam, 72 percent of people who exercise pay for it in some form, and 90
percent of those surveyed watch sport or fitness video online, from a
nationwide survey of 1,406 respondents aged 13 to 65 conducted in May 2021
(Q and Me consumer survey, 2021). People are already paying for training and
already looking for guidance through a screen.
What they are not getting is anyone who can see them while they move.

The supervised alternative has been under pressure. The number of chain gym
locations fell from 105 in 2024 to 88 in 2025 (Q and Me retail report 2025, via
CafeF), and recovered to 93 in 2026 (CafeF, 20 May 2026). All three figures
count chain outlets, not independent gyms. The premium
end shrank through it: Elite Fitness closed every branch in Ho Chi Minh City,
and Kickfit Sport went from twelve locations to two (CafeF, 3 April 2026).
Membership prices at some gyms rose by about 4 percent over the same period,
while customers cut back on what they spent (Ken Research, via CafeF).

What a person spends on exercise explains the rest. A monthly training budget
of 300,000 to 3,000,000 VND is typical (Cốc Cốc survey, via CafeF), and that is
the whole of it, membership included. Continuous supervision is not a choice
the majority is declining. It is a choice the majority does not have.

A phone, by contrast, is already in the room. It has a camera good enough to see
a whole body, a processor fast enough to interpret what it sees, and an audio
path the user is already wearing headphones on. The question this project asks
is what a phone can usefully say to someone in the middle of a set.

The system built to answer that is FORMA, for Form Observation and Real-time
Multimodal Advisor. Multimodal is meant narrowly: one input, the camera, and
two outputs, a spoken cue and the screen. Anything that must reach the trainee
during a repetition is spoken, because at three metres and mid-movement the
screen cannot be read, and anything that only has to survive a glance is
shown.

## 1.2 Problem Statement

A person training without a coach cannot see themselves, and this is a physical
fact, not a figure of speech. It holds across all three movements this
project covers, and it gets worse as it goes.

In a squat the eyes face forward while the failures that matter occur at the
hip, the knee and the torso, none of which is in view. In a push-up the head is
down, so the line of the body behind it is out of sight entirely. In a plank
the fault is a slow drift of the hips across thirty seconds or more, and the
person holding the position has no reference for where their hips were when
they started.

In each case the correction has to arrive while the movement is still
happening. A controlled squat repetition takes two to three seconds, and after that there
is nothing left to correct.

Three consequences follow, and they compound.

Faults persist because they are invisible to the person committing them. Someone
who stops short of depth or lets the torso pitch forward has no signal that
anything is wrong. The movement feels normal, because it is the movement they
have always performed.

The cost arrives late. A technique fault does not hurt on the repetition that
contains it, which removes exactly the feedback that would otherwise prompt a
correction. By the time the knee hurts, the repetitions behind it are already
done.

There is no record of how well the work was done. Logging that three sets of ten
were completed says nothing about whether they were completed well, so there is
no basis on which to adjust the programme.

A human coach solves all of this, and four separate things stand between most
people and one.

- Price. Coaching is a recurring cost, and 1.1 gives the size of the budget
  that would have to absorb it alongside membership.
- Schedule. A coach is available when the coach is available, so training
  happens where two calendars overlap, not when the user decides to
  train.
- Place. The coach is at the gym. Training at home, in a hotel room, or in the
  twenty minutes before work is training without them.
- Fit. A coach is a person. Some talk through the whole set, some never explain
  why, and some are better with experienced lifters than with beginners.
  Changing coach means paying to begin again, and a beginner who is reluctant
  to be watched closely while they are still bad at the movement may not start
  at all.

None of these is a complaint about coaching. They are the reasons a motivated
person ends up training alone despite wanting help.

The remedies available to someone training alone are each incomplete in their
own way. A mirror gives one angle, and only while the user is looking into it,
which is not the moment the fault occurs. Recording a set and watching it
afterwards genuinely works, but it is post hoc: the repetitions it describes
are finished and cannot be changed.

What is missing is something already where the user is at the moment they
decide to train. It watches the movement, not the clock. It costs no more to
use a second time. And it stays quiet when there is nothing worth saying. That is the problem this project addresses.

## 1.3 Objectives

Twelve objectives, six to a phase. The report designs for all twelve. This
phase delivers the first six, and 12.1 reports the delivery against each one.

### 1.3.1 Objectives of This Phase

**O1. Understand the problem well enough to design against it.** Four
commercial products surveyed for what they do and do not do, each of the six
technique faults traced to its source and to a published criterion where one
exists, and both turned into numbered
requirements with a response-time budget that every measurement later in the
report is held to.

**O2. A complete design of the software and its interface.** Each design
decision with its alternatives compared and the condition that would reverse
it, the architecture, the movement assessment design, the detailed design of
every component, the data design, and the interface drawn as eleven screens
and
built as a navigable prototype. The design covers both phases, because the
second phase is meant to implement it, not redesign it.

**O3. Perception and assessment that run on the phone.** Pose estimation
entirely on the device, at a frame rate and a per-frame latency sufficient for
feedback delivered while the user is still moving, and above it a layer that
counts repetitions and detects technique faults for push-up, plank and
bodyweight squat, built so that adding an exercise needs no hand-written rules.
Running on the device, not on a server, is itself part of the objective. It
bounds latency, it removes a per-user running cost, and it keeps the user's
video on the user's phone.

**O4. A corrective cue spoken while the set is still running.** Drawn from a
bank of pre-authored lines, with no dependency on a large language model in the
path between observing a fault and saying something about it.

**O5. A working prototype of the application, the session history it keeps, and
the plan for the second phase.** A mobile application carrying the session flow
end to end on the target handset for the three exercises. Session history held
on the device, with the server-side profile specified as a contract for the
second phase to build against. And a stated plan for that phase: what it
inherits from this one, and what it adds.

**O6. Fault definitions, data and a measurement procedure that can be
checked.** Certified trainers named the two most common technique faults for
each of the three exercises, and each of the six was then matched to a
published criterion where one exists. None of it was invented here. With it
comes a labelling protocol, a labelled video dataset, and a written procedure
for measuring fault detection accuracy, end-to-end latency and session
stability on real devices.

### 1.3.2 Objectives of the Second Phase

These six are designed for in this report and implemented in the next project.
12.4 sets out the plan for them.

**O7. A coaching layer that explains a fault in words.** Between sets, never
inside one. What it says is constrained twice over: by the signals the
assessment layer recorded for that set, and by the domain material retrieved
for the fault being explained.

**O8. A guard on what the system is allowed to say.** Medical questions and
injury diagnosis refused, with the criteria and the test suite that decide
whether a release passes.

**O9. Training programmes generated and adjusted from a trainee's own
history.** Driven by their goal, the equipment they have, and the progress the
session records show.

**O10. More exercises, and a measurement of what each one costs.** The
extensibility claim in 4.6 tested by use instead of by argument.

**O11. The server built, with authentication and data protection complete.**
The contract fixed by FR-16 to FR-18 implemented, packaged and deployed.

**O12. An evaluation with real trainees.** Perceived usefulness and trust,
measured on people who did not build the system.

## 1.4 Scope

### 1.4.1 Scope of the Product

The product is designed in two phases and this report designs both.

**Phase one reads the movement.** Pose estimation on the device, a layer that
counts repetitions and judges technique against declared criteria, and a spoken
cue delivered while the set is still running. Three exercises. Session history
held on the phone.

**Phase two explains it.** A coaching layer that puts a fault into words
between sets, grounded in the same published criteria the fault definitions
came from. A guard that refuses medical questions. Training programmes that
adapt over months. The server, with accounts and history that follow a trainee
across devices. Wider exercise coverage.

The boundary between the two is language. Nothing in phase one generates any,
and 4.4 shows why nothing in the live feedback path ever can.

### 1.4.2 Scope of This Phase

Three exercises: the bodyweight squat, the push-up and the front plank. All
three are performed at floor level, need no equipment, can be recorded in any
room, and are readable from a single viewpoint.

A single camera in a single position. The user places the phone to one side and
the system reads the movement from that view. No second camera, no depth sensor
and no wearable.

One target device. The system is built and measured on a Samsung Galaxy Z
Flip5 running Android, with a Snapdragon 8 Gen 2 for Galaxy and 8 GB of
memory.

Feedback during the set, delivered as speech. The screen is secondary during a
set by necessity, not by preference: the camera faces the user, so the
display does not.

### 1.4.3 Permanent Exclusions

Two things sit outside both phases on domain and safety grounds. The
registration states both as out of scope from the start, so neither is a
deferral.

**Nutrition and meal planning.** A different knowledge domain from movement
assessment, with its own safety requirements.

**Medical advice and injury diagnosis.** The system observes movement. It
cannot distinguish a technique fault from a structural limitation or an
existing injury, and it does not attempt to. O8 exists to make that refusal a
property of the build instead of a line in a document.

## 1.5 Contributions

Five things exist at the end of this phase that did not exist before it.

A path from a camera frame to a spoken correction that runs on a commodity
phone, with no network in the feedback path and no video leaving the device.

A declarative format for describing an exercise, such that adding one is an
act of authoring, not of programming. Three exercises of two different kinds,
a repeated movement and a static hold, run through one evaluator that contains
no code specific to any of them.

A fault set named by practitioners and traced to published criteria, with the
evidence that a deviation is a recognised fault recorded separately from the
evidence for the threshold at which it fires. Five of the six carry a cited
criterion, one does not, and no threshold carries a source at all.

A nine-screen interface for a product used while the screen cannot be looked
at, and a prototype built from it.

A measurement procedure specific enough to be repeated by someone else, and the
data collected under it.

## 1.6 Report Structure

This report is the complete software design for FORMA across both phases.
Phase one implements and measures the core of it, which is the evidence that
the design is buildable. The report is in four parts.

**What the problem is, and what the system must do.** Chapter 2 surveys four
commercial products and the research background, and establishes where the
fault definitions come from. Chapter 3 states the requirements of both phases,
and derives the response-time budget that every performance figure afterwards
is measured against.

**Why the system is built the way it is.** Chapter 4 gives the design
decisions, each with the alternatives compared, the evidence weighed, and the
condition that would reverse it.

**The design.** Chapter 5 gives the architecture, Chapter 6 the movement
assessment design, Chapter 7 the detailed design and the data design, and
Chapter 8 the interface. These four chapters describe the whole product and
mark what of it is implemented.

**What was built, and what it does.** Chapter 9 reports what was implemented
and what it measured. Chapter 10 gives the test strategy and the protocols
that are written and not yet run, including the blind labelling pass.
Chapter 11 reports the project against its plan, its risks, and what each
sprint produced. Chapter 12 reports the delivery against each objective,
states the limits of the claim, and sets out the work the next phase has
left to do.

Appendix A gives the repository, which holds every run this report cites, so
that any figure in it can be recomputed from the data that produced it.

:::lead
This chapter has established that most people train without anyone watching
them, set twelve objectives across the two phases, and bounded this phase to
three exercises on one device. The five contributions named here are what the
chapters that follow set out to support.
:::
