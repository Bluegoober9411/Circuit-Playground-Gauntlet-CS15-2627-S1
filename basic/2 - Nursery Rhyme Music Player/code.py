from adafruit_circuitplayground.express import cpx
import time

# Setup code goes here

# Set NeoPixel brightness
cpx.pixels.brightness = 0.1

# Define the notes (frequencies in Hz)
C = 262
D = 294
E = 330
F = 349
G = 392
A = 440

# Define the song
song = [
    C, C, G, G, A, A, G,
    F, F, E, E, D, D, C,
    G, G, F, F, E, E, D,
    G, G, F, F, E, E, D,
    C, C, G, G, A, A, G,
    F, F, E, E, D, D, C
]

# Play the song when a button is pressed
while True:

    # Check if either button is pressed
    if cpx.button_a or cpx.button_b:

        # Play each note in the song
        for note in song:
            cpx.play_tone(note, 0.4)
            time.sleep(0.05)

        # Wait until the button is released
        while cpx.button_a or cpx.button_b:
            time.sleep(0.1)

    time.sleep(0.1)