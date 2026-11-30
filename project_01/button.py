"""
--------------------------------------------------------------------------
Button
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

import time
import Adafruit_BBIO.GPIO as GPIO
import config


class Button:
    def __init__(self, pin, active_high=config.BUTTON_ACTIVE_HIGH):
        self.pin = pin
        self.active_high = active_high
        GPIO.setup(self.pin, GPIO.IN)

    def _raw_pressed(self):
        value = GPIO.input(self.pin)
        return bool(value) == self.active_high

    def is_pressed(self):
        """Debounced read: state must hold for DEBOUNCE_S."""
        first = self._raw_pressed()
        time.sleep(config.DEBOUNCE_S)
        return first if first == self._raw_pressed() else False

    def wait_for_press(self, timeout=None):
        """Block until pressed. Returns True, or False if timeout hit."""
        start = time.time()
        while not self.is_pressed():
            if timeout is not None and time.time() - start >= timeout:
                return False
            time.sleep(0.005)
        return True

    def wait_for_release(self):
        while self.is_pressed():
            time.sleep(0.005)
