# Team Exofly Winter Learning 2026-27

Learning plan for the **Propulsion & Avionics** and **Controls & Perception** members of Team Exofly, IIT Bombay.

It runs from **Tue 8 Dec 2026** to the **final submission on Mon 4 Jan 2027**, with a **mid check-in on Mon 21 Dec 2026**. Everything can be done on a laptop.

## Start here

1. New to Ubuntu, the terminal or Git? Do [Getting started](00-getting-started.md) first.
2. Read this page, then [How to submit your work](SUBMITTING.md).
3. Everyone: [Week 1 foundation](01-week1-foundation.md) (8 to 14 Dec).
4. From Week 2, follow your track:
   - [Track A: Propulsion & Avionics](02-track-a-propulsion-avionics.md) (Sughosh, Saharsh)
   - [Track B: Controls & Perception](03-track-b-controls-perception.md) (Samith, covering both perception and controls)
5. Tick things off in [CHECKLIST.md](CHECKLIST.md).
6. Finished early? See [Stretch reading](04-stretch-reading.md).

Your individual winter task is in [winter-tasks.pdf](winter-tasks.pdf). This guide is the learning path that gets you there.

## The plan at a glance

```mermaid
gantt
    title Winter plan 8 Dec 2026 to 4 Jan 2027
    dateFormat YYYY-MM-DD
    axisFormat %d %b
    section Everyone
    Week 1 foundation                    :2026-12-08, 7d
    section Track A
    ROS 2 and ICUAS sim setup            :2026-12-15, 7d
    Sim tour and failsafes and Kalman    :2026-12-22, 7d
    EKF and eCalc and write-ups          :2026-12-29, 7d
    section Track B
    ML and YOLO and PID and SITL script  :2026-12-15, 7d
    Calibration and geotag and 1 drone   :2026-12-22, 7d
    Geotag tests and 2-drone search      :2026-12-29, 7d
    section Checkpoints
    Mid check-in                         :milestone, 2026-12-21, 0d
    Final submission                     :milestone, 2027-01-04, 0d
```

Weeks 1 and 2 build the tools. Weeks 3 and 4 point them at NIDAR and ICUAS.

## How the work is paced

Most of you are in second year, and much of this will be new. That is expected. Plan for about 2 to 3 hours a day.

- **One step a day.** Each row in the week tables is 1 to 3 days of work, with a "done when" test so you know when to move on.
- **Stuck for 45 minutes? Ask.** Open a GitHub issue in this repo, or post in the team group, with the exact command, the full error text and what you already tried. Fixing setup errors together is normal, not a failure.
- **Work in pairs where you can.** Sughosh and Saharsh already share the simulator setup. Samith covers all of Track B alone, so he should ask early rather than lose a day to one error.
- **Show something every Monday.** Mondays 14 Dec, 21 Dec, 28 Dec and 4 Jan end each week. Push a short screen recording link or a notebook link to your folder in `submissions/`.
- **Stay on schedule.** The NIDAR finals are in January and ICUAS code is due 28 Feb, so the drones need flight testing soon after the break. Every row is there because a competition needs it.

## Why we are learning this

| | NIDAR RescueSwarm (finals Jan 2027) | ICUAS 2027 UAV Competition |
| --- | --- | --- |
| Task | 2 or more drones search up to 10 ha, geotag up to 10 survivors and drop a 200 g kit near each | One Crazyflie-class quadrotor flies 7 laps through gates in a 5 m × 5 m × 2 m arena |
| Points that depend on us | 25 per correctly geotagged survivor (250); 20 / 14 / 8 per kit within 1 / 2 / 3 m (200); 50 each for multi-drone collaboration, a single GCS and finishing in under 15 min | Ranked on lap time plus 5 s per gate hit or missed entry; a crash or skipped gate voids the run |
| Hard rules | One operator, one GCS, no internet; RTH, comm-loss, low-battery, geofence and abort failsafes on every drone; -50 per manual input | Phase 1 in simulation (ROS 2, Ubuntu 22.04, LASER UAV System); forward camera only; all gates are one colour with no markers |
| Next dates | Final mission in January 2027 | Registration 15 Jan 2027; Phase 1 code due 28 Feb 2027 |

Competition facts come from the [NIDAR 2026-27 Rulebook v2.2](rulebooks/NIDAR-2026-27-Rulebook-v2.2.pdf), the [NIDAR RescueSwarm problem brief](rulebooks/NIDAR-RescueSwarm-Problem-Brief.pdf) and the [ICUAS 2027 Rulebook v1.0](rulebooks/ICUAS-2027-Rulebook-v1.0.pdf). Rules can change, so check the official versions before you rely on a detail.

## Repo layout

```
README.md                          this page
SUBMITTING.md                      how to hand in weekly work
CHECKLIST.md                       everything due, by date
00-getting-started.md              Ubuntu, terminal, Git and ROS 2 for beginners
01-week1-foundation.md             everyone, 8 to 14 Dec
02-track-a-propulsion-avionics.md  Track A, 15 Dec to 4 Jan
03-track-b-controls-perception.md  Track B, 15 Dec to 4 Jan
04-stretch-reading.md              optional, after your deliverables
rulebooks/                         NIDAR and ICUAS rulebook PDFs
starter/                           small starter scripts for the coding steps
submissions/                       one folder per person
winter-tasks.pdf                   the winter task sheet from the meeting
```
