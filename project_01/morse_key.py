"""
--------------------------------------------------------------------------
Morse_Key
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
import config


class MorseKey:
    """Turns presses of one Button into Morse symbols and letters."""

    def __init__(self, button, indicator=None):
        self.button = button
        self.indicator = indicator  # optional: LED/buzzer follow the key

    def read_symbol(self, timeout=None):
        """Wait for one press. Returns '.', '-', or None if timeout hit."""
        if not self.button.wait_for_press(timeout):
            return None
        start = time.time()
        if self.indicator:
            self.indicator.on()
        self.button.wait_for_release()
        held = time.time() - start          # measure before anything slow
        if self.indicator:
            self.indicator.off()
        return "-" if held >= config.DASH_MIN_S else "."

    def read_pattern(self, first_timeout=None):
        """Collect symbols until a letter-length silence. Returns e.g. '.-',
        or None if nothing was pressed within first_timeout."""
        symbol = self.read_symbol(first_timeout)
        if symbol is None:
            return None
        pattern = symbol
        while True:
            symbol = self.read_symbol(timeout=config.LETTER_GAP_S)
            if symbol is None:
                return pattern
            pattern += symbol
