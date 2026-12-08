# Track B: Controls & Perception

**Who:** Samith, covering both perception and controls

Track B ends the break with two things NIDAR scores directly: a trained person detector, and code that turns a detection into a GPS position. Samith covers both halves, so he also leaves with a search-pattern script for two drones.

## Week 2 (Tue 15 to Mon 21 Dec): learning how models and controllers work

### Perception

| Days | Step | Resource | Done when |
| --- | --- | --- | --- |
| Tue 15 to Wed 16 | What a neural network is and how it learns | [3Blue1Brown: Neural Networks](https://3blue1brown.com/neural-networks), chapters 1 to 4, then [Google ML Crash Course](https://developers.google.com/machine-learning/crash-course) linear regression and classification modules | You can explain loss and gradient descent in your own words |
| Thu 17 | Training vs testing, and overfitting | Crash Course modules on datasets, generalization and overfitting, and neural networks | Your notes show how to spot overfitting from two loss curves |
| Fri 18 | How detectors are scored | [Ultralytics: YOLO performance metrics](https://docs.ultralytics.com/guides/yolo-performance-metrics) | You can work out the IoU of two boxes by hand and explain precision vs recall |
| Sat 19 to Mon 21 | Train YOLO. First learn the flow on a small sample dataset, then train on the team dataset or a public person dataset. | [Ultralytics: Train mode](https://docs.ultralytics.com/modes/train/) and [YOLO on Google Colab](https://docs.ultralytics.com/integrations/google-colab) | Trained weights and a short note on what the results plots show |

### Controls

| Days | Step | Resource | Done when |
| --- | --- | --- | --- |
| Tue 15 to Wed 16 | What P, I and D each do | [Understanding PID Control](https://www.youtube.com/playlist?list=PLn8PRpmsu08pQBgjxYFXSsODEF3Jqmm-y) (Brian Douglas), Parts 1 to 2 | [`starter/pid_sim.py`](starter/pid_sim.py) holds the height of a falling mass with your PID, plotted with matplotlib |
| Thu 17 | Real-world PID problems | Same series, Parts 3, 4 and 7: noise, tuning, cascaded loops | Your script handles a step change in target height without large overshoot |
| Fri 18 | How a quadcopter's loops fit together | [Drone Simulation and Control](https://www.youtube.com/playlist?list=PLn8PRpmsu08oOLBVYYIwwN_nvuyUqEjrj), Parts 3 to 5 | You can sketch the altitude, attitude and position loops |
| Sat 19 to Mon 21 | Fly a copter from Python | [ArduPilot: Copter commands in Guided mode](https://ardupilot.org/dev/docs/copter-commands-in-guided-mode.html) and [DroneKit: guiding Copter](https://dronekit-python.readthedocs.io/en/latest/guide/copter/guided_mode.html), tried in SITL. Start from [`starter/sitl_square.py`](starter/sitl_square.py). | Your script arms, takes off, flies a square and lands |

**Check-in deliverable (Mon 21 Dec):** perception shows a Colab notebook with trained weights and a short metrics summary. Controls shows a Python script that arms, takes off and flies a square in SITL.

## Week 3 (Tue 22 to Mon 28 Dec): one drone, one survivor

| Days | Who | Step | Resource | Done when |
| --- | --- | --- | --- | --- |
| Tue 22 to Wed 23 | Perception | Calibrate a camera (a laptop webcam or phone is fine) with a printed chessboard | [OpenCV: camera calibration](https://docs.opencv.org/4.x/dc/dbb/tutorial_py_calibration.html) | You have a camera matrix and distortion values, and undistorted images look straight |
| Thu 24 to Mon 28 | Perception | Write a pixel-to-GPS function for a camera pointing straight down over flat ground. Start from [`starter/geotag.py`](starter/geotag.py). | [Roboflow: georeferencing drone videos](https://blog.roboflow.com/georeferencing-drone-videos) | Given a box centre, drone position, altitude, heading and field of view, it returns a latitude and longitude |
| Tue 22 to Mon 28 | Controls | Fly one SITL drone over a rectangle in a lawnmower pattern, then RTL | Your Week 2 script, extended | The flown track on the map covers the whole rectangle |

## Week 4 (Tue 29 Dec to Mon 4 Jan): two drones, and testing

| Days | Who | Step | Resource | Done when |
| --- | --- | --- | --- | --- |
| Tue 29 to Thu 31 | Perception | Test the geotagging function against points you know in SITL | SITL map positions | Your error in metres is written next to each test point |
| Fri 1 to Mon 4 | Perception (optional) | Try finding the ICUAS gates in simulator images. All gates are one colour, so start with an OpenCV colour threshold. | Simulator camera images from Track A | A short note comparing the threshold result with YOLO |
| Tue 29 to Mon 4 | Controls | Launch 2 SITL drones, give each half of the rectangle, fly both, then RTL | [Multiple vehicles in SITL](https://ardupilot.org/dev/docs/using-sitl-for-ardupilot-testing.html) | One recording shows both drones covering their halves and returning |

## Final deliverable (Mon 4 Jan)

- Perception: the pixel-to-GPS geotagging function with its SITL test results. In NIDAR, each correctly geotagged survivor is worth 25 points.
- Controls: the 2-drone lawnmower search in SITL. This is the starting point for RescueSwarm area allocation, worth 50 points for collaboration.
- Optional: the ICUAS gate-detection note.

### A note on DroneKit

DroneKit-Python 2.9.2 is no longer maintained and fails to import on Python 3.10 and newer, which includes Ubuntu 22.04. Read its guided-mode page for the ideas. For code, the starter script uses [pymavlink](https://mavlink.io/en/mavgen_python/), which sends the same MAVLink messages and is maintained by ArduPilot.
