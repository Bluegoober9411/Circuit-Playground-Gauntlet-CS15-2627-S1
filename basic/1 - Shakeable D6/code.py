from adafruit_circuitplayground.express import cpx
import random
import time

# Setup code goes here

# Set NeoPixel brightness
cpx.pixels.brightness = 0.3

# Set the NeoPixel color (blue)
color = (0, 0, 255)

# Initialize variables
last_shake = False

while True:

    # Check if the Circuit Playground is shaken
    if cpx.shake(shake_threshold=20):

        # Choose a random number between 1 and 6
        roll = random.randint(1, 6)

        # Turn off all NeoPixels
        cpx.pixels.fill((0, 0, 0))

        # Light up the number of pixels matching the roll
        for i in range(roll):
            cpx.pixels[i] = color

        # Wait so it doesn't roll repeatedly
        time.sleep(1)

    time.sleep(0.1)