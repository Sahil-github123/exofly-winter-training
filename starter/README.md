# Starter scripts

Small scripts for the coding steps in the guide. Each one runs as given, and has `TODO` comments where your part goes. Copy a script into your `submissions/<your-name>/code/` folder before editing it.

| Script | Week | Track | What you add |
| --- | --- | --- | --- |
| `pid_sim.py` | 2 | B, controls | The P, I and D terms that hold a 1 kg mass at a target height |
| `sitl_square.py` | 2 | B, controls | A 10 m square flown in ArduPilot SITL, then a landing |
| `geotag.py` | 3 | B, perception | The pixel-to-GPS conversion, checked by the tests at the bottom |

Install what they need:

```
pip install pymavlink matplotlib
```

`sitl_square.py` uses pymavlink rather than DroneKit. DroneKit 2.9.2 fails to import on Python 3.10 and newer, which includes Ubuntu 22.04's default Python.
