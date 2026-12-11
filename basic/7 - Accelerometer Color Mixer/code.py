from adafruit_circuitplayground.express import cpx
import time
cpx.pixels.brightness = 0.3
def map_value(value):
    value = max(-9.81, min(9.81, value))
    mapped = int((value + 9.81) / 19.62 * 255)

    return mapped

while True:
    x, y, z = cpx.acceleration
    red = map_value(x)
    green = map_value(y)
    blue = map_value(z)
    color = (red, green, blue)
    cpx.pixels.fill(color)
    time.sleep(0.05)