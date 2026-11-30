"""
--------------------------------------------------------------------------
Config File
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

"""Central settings. Change things here, not in the classes."""

# --- Quiet mode: set to False when testing in the library ---
BUZZER_ENABLED = True

# --- Pins (Adafruit_BBIO names). ---
RED_BUTTON_PIN = "P2_2"
GREEN_BUTTON_PIN = "P2_4"
BLUE_BUTTON_PIN = "P2_6"
LED_PIN = "P2_8"
BUZZER_PIN = "P2_1"

# --- Button wiring ---
BUTTON_ACTIVE_HIGH = False    # True: pin reads 1 when pressed. False: reads 0 when pressed
DEBOUNCE_S = 0.02

# --- LED wiring ---
# True:  pin HIGH lights the LED (pin -> resistor -> LED -> ground)
# False: pin LOW lights the LED (3.3V -> resistor -> LED -> pin)
LED_ACTIVE_HIGH = True


# --- Buzzer ---
BUZZER_FREQ_HZ = 600
BUZZER_DUTY = 10

# --- Morse timing (seconds) ---
DASH_MIN_S = 0.25            # press shorter than this = dot, longer = dash
LETTER_GAP_S = 0.75          # silence this long ends a letter
WORD_GAP_S = 1.75            # silence this long ends a word
MORSE_UNIT_SECONDS = 0.2
