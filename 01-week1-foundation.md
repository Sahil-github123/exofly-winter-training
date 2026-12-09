# Week 1 foundation for everyone (Tue 8 to Mon 14 Dec)

By Monday 14 December everyone should be able to fly a simulated ArduPilot copter from the terminal. No hardware is needed, only a laptop.

| Day | Step | Resource | Done when |
| --- | --- | --- | --- |
| Tue 8 to Wed 9 | Install Ubuntu 22.04 (dual boot) and learn the terminal | [Getting started](00-getting-started.md), sections 1 and 2 | You can move between folders, create files and run a small script |
| Thu 10 | Learn Git and GitHub, and fork this repo | [Getting started](00-getting-started.md), section 3 | You have forked this repo and pushed one commit to your fork |
| Fri 11 | How a quadcopter flies and what each part does | [Drone Simulation and Control, Parts 1 to 2](https://www.youtube.com/playlist?list=PLn8PRpmsu08oOLBVYYIwwN_nvuyUqEjrj) and [Oscar Liang's beginner guide](https://oscarliang.com/fpv-drone-guide/) for part names | You can explain to a teammate what the flight controller, ESC, motor and GPS each do |
| Sat 12 | Install ArduPilot's simulator | [Setting up SITL on Linux](https://ardupilot.org/dev/docs/setting-up-sitl-on-linux.html) | `sim_vehicle.py` opens a map and a console |
| Sun 13 | First simulated flight | [Copter SITL/MAVProxy Tutorial](https://ardupilot.org/dev/docs/copter-sitl-mavproxy-tutorial.html), takeoff and GUIDED sections | The copter takes off, moves and lands on your command |
| Mon 14 | Missions, RTL, and what MAVLink is | Rest of the same tutorial, then [ArduPilot MAVLink Basics](https://ardupilot.org/dev/docs/mavlink-basics.html) and [Copter First Time Setup](https://ardupilot.org/copter/docs/initial-setup.html) (skim) | You have recorded the Week 1 check below |

## Week 1 check

In SITL, take off to 20 m in GUIDED, upload a 4-waypoint mission, fly it in AUTO, then RTL. Save a screen recording and put the link in your `submissions/<your-name>/README.md`.

If Ubuntu won't install in time, ArduPilot also documents [SITL on Windows using WSL](https://ardupilot.org/dev/docs/sitl-on-windows-wsl.html). The ICUAS simulator is specified for Ubuntu 22.04, so Track A needs it by Week 2.

### Useful MAVProxy commands for the check

```
mode guided
arm throttle
takeoff 20
wp load <your-mission-file>.txt
mode auto
mode rtl
```

Next: [Track A](02-track-a-propulsion-avionics.md) or [Track B](03-track-b-controls-perception.md).
