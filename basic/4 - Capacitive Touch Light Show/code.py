from adafruit_circuitplayground.express import cpx
import time
cpx.pixels.brightness = 0.3
color = (150, 0, 255)
touch_states = {
    "A1": False,
    "A2": False,
    "A3": False,
    "A4": False,
    "A5": False,
    "A6": False,
    "A7": False
}
touch_pads = {
    "A1": [5, 6],
    "A2": [7, 8],
    "A3": [9],
    "A4": [0],
    "A5": [1, 2],
    "A6": [3],
    "A7": [4]
}
previous_touch = {
    "A1": False,
    "A2": False,
    "A3": False,
    "A4": False,
    "A5": False,
    "A6": False,
    "A7": False
}

while True:
    for pad, pixels in touch_pads.items():
        touched = getattr(cpx, "touch_" + pad.lower())
        if touched and not previous_touch[pad]:
            touch_states[pad] = not touch_states[pad]
            for pixel in pixels:

                if touch_states[pad]:
                    cpx.pixels[pixel] = color

                else:
                    cpx.pixels[pixel] = (0, 0, 0)
        previous_touch[pad] = touched

    time.sleep(0.05)