from adafruit_circuitplayground.express import cpx
import time
cpx.pixels.brightness = 0.3
count = 0
previous_a = False
previous_b = False

while True:
    button_a = cpx.button_a
    button_b = cpx.button_b

    # Button A increases the count
    if button_a and not previous_a:
        count += 1

    # Button B decreases the count
    if button_b and not previous_b:
        if count > 0:
            count -= 1
    previous_a = button_a
    previous_b = button_b
    cpx.pixels.fill((0, 0, 0))
    ones = count % 10
    tens = (count // 10) % 10
    hundreds = (count // 100) % 10

    # Display ones place (yellow)
    for i in range(ones):
        cpx.pixels[i] = (255, 255, 0)

    # Display tens place (red)
    for i in range(tens):
        current = i
        r, g, b = cpx.pixels[current]
        cpx.pixels[current] = (min(255, r + 255), g, b)

    # Display hundreds place (blue)
    for i in range(hundreds):
        current = i
        r, g, b = cpx.pixels[current]
        cpx.pixels[current] = (r, g, min(255, b + 255))
    time.sleep(0.05)