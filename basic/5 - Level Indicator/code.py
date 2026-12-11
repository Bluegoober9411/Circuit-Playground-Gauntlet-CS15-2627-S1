from adafruit_circuitplayground.express import cpx
import time
cpx.pixels.brightness = 0.3
red = (255, 0, 0)
green = (0, 255, 0)
off = (0, 0, 0)
deadzone = 1

while True:
    x, y, z = cpx.acceleration
    cpx.pixels.fill(off)
    if -deadzone <= x <= deadzone and -deadzone <= y <= deadzone:
        cpx.pixels.fill(green)
        cpx.stop_tone()

    else:
        if x > deadzone:
            for i in range(5, 10):
                cpx.pixels[i] = red

        elif x < -deadzone:
            for i in range(0, 5):
                cpx.pixels[i] = red
        if y > deadzone:
            for i in [0, 1, 2, 7, 8, 9]:
                cpx.pixels[i] = red

        elif y < -deadzone:
            for i in range(2, 8):
                cpx.pixels[i] = red
        cpx.start_tone(440)
    time.sleep(0.1)