"""Week 2, controls: fly a square in ArduPilot SITL from Python.

The helper functions below connect, switch to GUIDED, arm and take off.
Your job is the TODO in main(): fly a 10 m square, then land.

1. Start SITL in one terminal:
       cd ~/ardupilot/ArduCopter
       sim_vehicle.py -v ArduCopter --console --map
   MAVProxy forwards MAVLink to UDP ports 14550 and 14551.
2. Run this in another terminal:
       python3 sitl_square.py --connect udp:127.0.0.1:14551

Needs: pip install pymavlink
Reference: https://ardupilot.org/dev/docs/copter-commands-in-guided-mode.html
"""

import argparse
import time

from pymavlink import mavutil

# type_mask for SET_POSITION_TARGET_LOCAL_NED that uses position only
# (ignores velocity, acceleration, yaw and yaw rate)
POSITION_ONLY = 0b0000110111111000   # = 3576, the value in the ArduPilot guided-mode docs


def connect(address):
    master = mavutil.mavlink_connection(address)
    master.wait_heartbeat()
    print(f"Connected to system {master.target_system}")
    return master


def set_guided(master):
    master.set_mode("GUIDED")
    while master.flightmode != "GUIDED":
        master.recv_match(type="HEARTBEAT", blocking=True, timeout=1)
    print("Mode: GUIDED")


def arm_and_takeoff(master, altitude_m):
    master.arducopter_arm()
    master.motors_armed_wait()
    print("Armed")
    master.mav.command_long_send(
        master.target_system, master.target_component,
        mavutil.mavlink.MAV_CMD_NAV_TAKEOFF, 0,
        0, 0, 0, 0, 0, 0, altitude_m)
    while True:
        msg = master.recv_match(type="LOCAL_POSITION_NED", blocking=True, timeout=1)
        if msg and -msg.z >= 0.95 * altitude_m:   # NED: z is negative when above home
            print(f"Reached {altitude_m} m")
            return


def goto_local(master, north_m, east_m, altitude_m):
    """Send a position target in metres from home (NED frame: down is positive)."""
    master.mav.set_position_target_local_ned_send(
        0, master.target_system, master.target_component,
        mavutil.mavlink.MAV_FRAME_LOCAL_NED, POSITION_ONLY,
        north_m, east_m, -altitude_m,
        0, 0, 0, 0, 0, 0, 0, 0)


def current_local(master):
    msg = master.recv_match(type="LOCAL_POSITION_NED", blocking=True, timeout=1)
    return (msg.x, msg.y, -msg.z) if msg else None


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--connect", default="udp:127.0.0.1:14551")
    parser.add_argument("--alt", type=float, default=10.0)
    args = parser.parse_args()

    master = connect(args.connect)
    set_guided(master)
    arm_and_takeoff(master, args.alt)

    # TODO: fly a 10 m square: (10, 0) -> (10, 10) -> (0, 10) -> (0, 0)
    # For each corner:
    #   1. call goto_local(master, north, east, args.alt)
    #   2. loop on current_local(master) until you are within 1 m of the corner
    # Then land: master.set_mode("LAND")

    time.sleep(1)


if __name__ == "__main__":
    main()
