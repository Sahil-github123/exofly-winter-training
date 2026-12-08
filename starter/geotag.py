"""Week 3, perception: turn a detection's pixel into a latitude and longitude.

Assumptions for this first version (write them in your notes):
- the camera points straight down (nadir), fixed to the drone;
- the ground is flat, and altitude is height above that ground;
- the top of the image points the way the drone is heading;
- no lens distortion (undistort first, using your Week 3 calibration).

Run the tests:  python3 geotag.py
Read first: https://blog.roboflow.com/georeferencing-drone-videos
"""

import math

EARTH_RADIUS_M = 6378137.0   # WGS84 equatorial radius


def ground_footprint(altitude_m, hfov_deg, image_w, image_h):
    """Width and height of the ground area the image covers, in metres.

    TODO: width = 2 * altitude * tan(hfov / 2); height scales by image_h / image_w.
    """
    raise NotImplementedError


def offset_latlon(lat_deg, lon_deg, north_m, east_m):
    """Move a latitude/longitude by small north and east offsets in metres.

    Flat-earth approximation, fine for offsets under a few hundred metres.
    """
    dlat = north_m / EARTH_RADIUS_M
    dlon = east_m / (EARTH_RADIUS_M * math.cos(math.radians(lat_deg)))
    return lat_deg + math.degrees(dlat), lon_deg + math.degrees(dlon)


def pixel_to_latlon(u, v, image_w, image_h, drone_lat, drone_lon,
                    altitude_m, heading_deg, hfov_deg):
    """Return (lat, lon) of the ground point seen at pixel (u, v).

    u is the column (0 at left), v is the row (0 at top).
    heading_deg is the drone's yaw: 0 = north, 90 = east.

    TODO:
    1. Pixel offset from the image centre, in pixels (right = +x, up = +y).
    2. Convert to metres using ground_footprint().
    3. Rotate by the heading to get north and east metres.
    4. Use offset_latlon() from the drone's position.
    """
    raise NotImplementedError


def _test():
    lat, lon = 19.1334, 72.9133   # IIT Bombay, for testing
    w, h = 1920, 1080

    # 1. The centre pixel is directly below the drone.
    got = pixel_to_latlon(w / 2, h / 2, w, h, lat, lon, 30.0, 0.0, 80.0)
    assert abs(got[0] - lat) < 1e-7 and abs(got[1] - lon) < 1e-7, got

    # 2. Heading north: the top edge centre is due north of the drone.
    got = pixel_to_latlon(w / 2, 0, w, h, lat, lon, 30.0, 0.0, 80.0)
    assert got[0] > lat and abs(got[1] - lon) < 1e-7, got

    # 3. Heading east: the top edge centre is now due east of the drone.
    got = pixel_to_latlon(w / 2, 0, w, h, lat, lon, 30.0, 90.0, 80.0)
    assert got[1] > lon and abs(got[0] - lat) < 1e-7, got

    # TODO: add a test with a number you worked out by hand.
    print("All tests passed")


if __name__ == "__main__":
    _test()
