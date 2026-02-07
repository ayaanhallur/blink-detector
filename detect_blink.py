import numpy as np
import read_data as rd


def detect_blink():
    window_mean = np.mean(rd.read_data())

    x = 200
    y = -200

    if window_mean > x or window_mean < y:
        return True
    else:
        return False

