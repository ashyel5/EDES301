"""
--------------------------------------------------------------------------
Training_Mode
--------------------------------------------------------------------------
License:   
Copyright 2026 - Asher Yellen

Redistribution and use in source and binary forms, with or without 
modification, are permitted provided that the following conditions are met:

1. Redistributions of source code must retain the above copyright notice, this 
list of conditions and the following disclaimer.

2. Redistributions in binary form must reproduce the above copyright notice, 
this list of conditions and the following disclaimer in the documentation 
and/or other materials provided with the distribution.

3. Neither the name of the copyright holder nor the names of its contributors 
may be used to endorse or promote products derived from this software without 
specific prior written permission.

THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS" 
AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE 
IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE 
DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT HOLDER OR CONTRIBUTORS BE LIABLE 
FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL 
DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR 
SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER 
CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, 
OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE 
OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.
--------------------------------------------------------------------------
"""

"""
training_mode.py -- terminal stand-in for the Morse trainer.

Flow: mode select -> show letter -> flash/buzz its Morse -> user keys it in
-> correct = next letter, wrong = replay and retry.
"""

import time
import random
import config
from button import Button
from indicator import Indicator
from morse_key import MorseKey
from typing_mode import TypingMode
import morse_code



# ---------------------------------------------------------------------------
# ADAPT ME: three thin wrappers around your real code
# ---------------------------------------------------------------------------
def letter_to_morse(letter):
    return morse_code.encode_char(letter)


def play_morse(indicator, morse):
    """Flash LED + buzz the pattern, e.g. '.-' """
    indicator.play_morse(morse)


def read_letter(key):
    """Block until the user keys in one letter; return it as 'A'-'Z',
    or None if the pattern didn't decode to anything."""
    pattern = key.read_pattern()
    if pattern is None:
        return None

    return morse_code.decode_pattern(pattern)


# ---------------------------------------------------------------------------
# Display stand-in, for use without TFT
# ---------------------------------------------------------------------------
class TerminalDisplay:
    def show_menu(self, options, selected):
        print("\n=== MORSE TRAINER ===")
        for i, (name, enabled) in enumerate(options):
            cursor = ">" if i == selected else " "
            tag = "" if enabled else "  (coming soon)"
            print(f" {cursor} {i + 1}) {name}{tag}")

    def show_letter(self, letter, morse):
        print(f"\n  Letter:  {letter}     Morse:  {morse}")

    def show_message(self, text):
        print(f"  {text}")


# ---------------------------------------------------------------------------
# Training mode
# ---------------------------------------------------------------------------
class TrainingMode:
    LETTERS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

    def __init__(self, display, indicator, key, shuffle=False):
        self.display = display
        self.indicator = indicator
        self.key = key
        self.shuffle = shuffle

    def run(self):
        letters = list(self.LETTERS)
        if self.shuffle:
            random.shuffle(letters)

        self.display.show_message("Training mode -- Ctrl+C to quit")
        total_attempts = 0

        try:
            for letter in letters:
                total_attempts += self._drill_letter(letter)
        except KeyboardInterrupt:
            self.display.show_message("\nExiting training mode.")
            return

        self.display.show_message(
            f"\nAll done! {len(letters)} letters in {total_attempts} attempts."
        )

    def _drill_letter(self, letter):
        """Show/play a letter until the user keys it correctly.
        Returns the number of attempts it took."""
        morse = letter_to_morse(letter)
        attempts = 0

        self.display.show_letter(letter, morse)
        play_morse(self.indicator, morse)

        while True:
            attempts += 1
            self.display.show_message("Your turn...")
            answer = read_letter(self.key)

            if answer == letter:
                self.display.show_message("Correct!")
                time.sleep(0.6)
                return attempts

            shown = answer if answer else "?"
            self.display.show_message(f"Not quite (got {shown}). Watch again:")
            time.sleep(0.5)
            play_morse(self.indicator, morse)


# ---------------------------------------------------------------------------
# Start-screen controller (terminal menu for now)
# ---------------------------------------------------------------------------
class MorseTrainer:
    def __init__(self, display, indicator, key, green_button, red_button):
        self.display = display
        self.indicator = indicator
        self.key = key
        self.green = green_button
        self.red = red_button
        # (name, enabled, button color)
        self.options = [("Training", True, "green"), ("Typing", True, "red")]

    def run(self):
        while True:
            self.display.show_menu(self.options, None)
            if self._wait_for_choice() == "green":
                TrainingMode(self.display, self.indicator, self.key).run()
                time.sleep(2)           # let the last message stay up
            else:
                TypingMode(self.key, self.red, self.green, self.display).run()
                time.sleep(1.5)

    def _wait_for_choice(self):
        """Block until green or red is pressed; returns 'green' or 'red'."""
        while True:
            if self.green.is_pressed():
                self._wait_for_release(self.green)
                return "green"
            if self.red.is_pressed():
                self._wait_for_release(self.red)
                return "red"
            time.sleep(0.02)

    @staticmethod
    def _wait_for_release(button):
        while button.is_pressed():
            time.sleep(0.02)
        time.sleep(0.05)                # debounce


if __name__ == "__main__":
    from display import Display
    indicator = Indicator()
    key = MorseKey(Button(config.BLUE_BUTTON_PIN), indicator)
    green = Button(config.GREEN_BUTTON_PIN)
    red = Button(config.RED_BUTTON_PIN)
    display = Display()
    try:
        MorseTrainer(display, indicator, key, green, red).run()
    except KeyboardInterrupt:
        pass
    finally:
        display.close()
        indicator.cleanup()