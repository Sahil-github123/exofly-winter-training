"""Week 2, controls: hold the height of a falling mass with a PID controller.

A 1 kg mass moves only up and down. Gravity pulls it down; your controller
chooses an upward thrust between 0 and 20 N. Right now the controller only
outputs the hover thrust, so the mass stays at 0 m and never reaches the
target. Your job is to replace that with a PID controller.

Run:  python3 pid_sim.py
Needs: pip install matplotlib
"""

import matplotlib.pyplot as plt

MASS = 1.0          # kg
G = 9.81            # m/s^2
DT = 0.01           # s, controller and simulation step
T_END = 10.0        # s
THRUST_MAX = 20.0   # N, like a motor's limit


def target_height(t):
    """Target height in metres. Step 1: 5 m. Step 2 (Thursday): change at t = 5 s."""
    return 5.0  # TODO Thursday: return 5.0 if t < 5.0 else 2.0


class PID:
    def __init__(self, kp, ki, kd):
        self.kp, self.ki, self.kd = kp, ki, kd
        self.integral = 0.0
        self.prev_error = None

    def update(self, error, dt):
        """Return the controller output for this error.

        TODO:
        1. P term: kp * error
        2. I term: add error * dt to self.integral, then ki * self.integral
        3. D term: (error - prev_error) / dt, times kd (skip it on the first call)
        """
        return 0.0


def simulate(pid):
    t, z, vz = 0.0, 0.0, 0.0   # time, height, vertical speed
    log_t, log_z, log_target, log_u = [], [], [], []
    while t < T_END:
        target = target_height(t)
        error = target - z
        # Hover thrust cancels gravity; the PID adds a correction on top.
        thrust = MASS * G + pid.update(error, DT)
        thrust = min(max(thrust, 0.0), THRUST_MAX)   # motors cannot push down or exceed their limit

        az = thrust / MASS - G
        vz += az * DT
        z += vz * DT
        if z < 0.0:                                  # the ground
            z, vz = 0.0, max(vz, 0.0)

        log_t.append(t); log_z.append(z); log_target.append(target); log_u.append(thrust)
        t += DT
    return log_t, log_z, log_target, log_u


if __name__ == "__main__":
    pid = PID(kp=0.0, ki=0.0, kd=0.0)   # TODO: try kp first, then add kd, then ki
    ts, zs, targets, us = simulate(pid)

    fig, (ax1, ax2) = plt.subplots(2, 1, sharex=True, figsize=(8, 6))
    ax1.plot(ts, targets, "--", label="target")
    ax1.plot(ts, zs, label="height")
    ax1.set_ylabel("height (m)")
    ax1.legend()
    ax2.plot(ts, us)
    ax2.set_ylabel("thrust (N)")
    ax2.set_xlabel("time (s)")
    plt.tight_layout()
    plt.show()
