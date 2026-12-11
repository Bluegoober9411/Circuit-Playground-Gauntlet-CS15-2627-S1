from adafruit_circuitplayground.express import cpx
import time
cpx.pixels.brightness = 0.3
colors = [
    (255, 0, 0),      # Red
    (255, 127, 0),    # Orange
    (255, 255, 0),    # Yellow
    (0, 255, 0),      # Green
    (0, 255, 255),    # Cyan
    (0, 0, 255),      # Blue
    (127, 0, 255),    # Purple
    (255, 0, 255),    # Magenta
    (255, 50, 100),   # Pink
    (255, 255, 255)   # White
]
for i in range(10):
    cpx.pixels[i] = colors[i]

while True:
    switch = cpx.switch

    if switch:
        last_color = colors.pop()
        colors.insert(0, last_color)

    else:
        first_color = colors.pop(0)
        colors.append(first_color)
    for i in range(10):
        cpx.pixels[i] = colors[i]
    time.sleep(0.25)