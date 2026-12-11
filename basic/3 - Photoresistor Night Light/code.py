from adafruit_circuitplayground.express import cpx
import time

# Setup code goes here

# Set NeoPixel brightness
cpx.pixels.brightness = 0.3

# Choose the NeoPixel color (yellow)
color = (255, 255, 0)

# Set the light threshold
light_threshold = 50

while True:

    # Read the amount of light detected
    light_level = cpx.light

    # Check if the environment is dark
    if light_level < light_threshold:

        # Turn on all NeoPixels
        cpx.pixels.fill(color)

    else:

        # Turn off all NeoPixels
        cpx.pixels.fill((0, 0, 0))

    # Small delay before checking again
    time.sleep(0.1)