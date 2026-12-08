# Track A: Propulsion & Avionics

**Who:** Sughosh, Saharsh

Track A gets the ICUAS simulator running by the check-in, then learns what keeps a NIDAR drone in the air and inside the rules.

## Week 2 (Tue 15 to Mon 21 Dec): ROS 2 and the ICUAS simulator

| Days | Step | Resource | Done when |
| --- | --- | --- | --- |
| Tue 15 to Thu 17 | ROS 2 basics with turtlesim: nodes, topics, services, parameters | [ROS 2 Humble tutorials](https://docs.ros.org/en/humble/Tutorials.html), all of *Beginner: CLI tools* | You can list the running topics and print one with `ros2 topic echo` |
| Fri 18 to Sat 19 | Your first ROS 2 code | Same tutorials, *Beginner: Client libraries*: workspace, package, Python publisher and subscriber, launch file | Your own publisher and subscriber talk to each other, started from one launch file |
| Sun 20 to Mon 21 | Install the ICUAS simulator. Sughosh goes first and Saharsh follows his notes. | [LASER UAV System](https://github.com/LASER-Robotics/laser_uav_system), plus [Bitcraze: Start here](https://www.bitcraze.io/documentation/start/) (30 min) to learn what a Crazyflie is | The sample race world launches on both laptops, and every error you hit is written down with its fix |

**Check-in deliverable (Mon 21 Dec):** the simulator running on both Sughosh's and Saharsh's laptops (screen recordings), plus a setup guide another teammate can follow. Put the guide in `submissions/sughosh/setup-guide.md`.

## Week 3 (Tue 22 to Mon 28 Dec): inside the simulator, and failsafes

| Days | Step | Resource | Done when |
| --- | --- | --- | --- |
| Tue 22 to Wed 23 | Tour the simulator: packages, launch files, the topics that carry camera and pose, and how the drone is commanded | The simulator's code, with `ros2 topic list` and `rqt_graph` | You can draw a one-page diagram of what talks to what |
| Thu 24 | Saharsh: list what the ICUAS simulation stage asks for. Sughosh: try sending the drone one position command. | [ICUAS 2027 rulebook](rulebooks/ICUAS-2027-Rulebook-v1.0.pdf); simulator code | A one-page summary, and a recording of the drone moving on your command |
| Fri 25 to Sat 26 | Failsafes in ArduPilot. NIDAR rule 8.19 requires RTH, comm-loss, low-battery, geofence and abort on every drone. | [Battery](https://ardupilot.org/copter/docs/failsafe-battery.html), [radio](https://ardupilot.org/copter/docs/radio-failsafe.html) and [GCS](https://ardupilot.org/copter/docs/gcs-failsafe.html) failsafe pages, tried in SITL | Each failsafe triggers in SITL and the copter does what you expected |
| Sun 27 to Mon 28 | How a drone estimates where it is | [kalmanfilter.net](https://kalmanfilter.net/), the alpha-beta and one-dimensional Kalman filter chapters, worked by hand | You can explain predict, measure and update with the chapter's example |

## Week 4 (Tue 29 Dec to Mon 4 Jan): power sizing and the written deliverables

| Days | Step | Resource | Done when |
| --- | --- | --- | --- |
| Tue 29 | How our flight controller fuses its sensors | [ArduPilot EKF overview](https://ardupilot.org/copter/docs/common-apm-navigation-extended-kalman-filter-overview.html) | You know which sensors feed the EKF and what a bad GPS or compass does to it |
| Wed 30 | Motors, props and batteries | [Oscar Liang: choosing motors](https://oscarliang.com/motors) and the [motor, prop and battery lookup table](https://oscarliang.com/table-prop-motor-lipo-weight) | You can explain KV, prop size, cell count and C rating |
| Thu 31 to Fri 1 | Power check of the delivery drone | [eCalc xcopterCalc](https://ecalc.ch/xcoptercalc.php) | The eCalc results are saved for the final deliverable below |
| Sat 2 to Mon 4 | Write up: the simulation plan and the failsafe table | Your notes from Weeks 2 to 4 | Both are pushed to your `submissions/` folder |

## Final deliverable (Mon 4 Jan)

- Saharsh and Sughosh: the 2-page ICUAS simulation plan, from first hover to a full 7-lap run.
- Everyone in Track A: a failsafe parameter table for the delivery drone, tested in SITL by killing the GCS link and draining the simulated battery.
- Everyone in Track A: an eCalc check of the NIDAR delivery drone carrying all 5 survivor kits (5 × 200 g = 1 kg of payload). Take the motor, prop, battery and frame figures from the current delivery drone build, and the kit-holder mass from Adrik's estimate. Report hover throttle, thrust-to-weight, and estimated flight time with and without the kits, against the 30 min mission limit.

### Failsafe table format

| Failsafe | Parameters set | Value | Action | How you tested it in SITL | Result |
| --- | --- | --- | --- | --- | --- |
| Low battery | | | | | |
| Critical battery | | | | | |
| Radio loss | | | | | |
| GCS loss | | | | | |
| Geofence | | | | | |
| Mission abort | | | | | |
