# Morse Code Trainer (EDES301 Project 1)

**Hardware instructions on Hackster:** https://www.hackster.io/asher-yellen/edes-301-morse-trainer-146c20

## Software Requirements
- Board: PocketBeagle
- OS Image: BeagleBoard.org Debian Buster IoT Image 2022-02-03
- Python: 3.7.3
- Libraries:
    - Adafruit_BBIO (GPIO and PWM modeules)
    - spidev


## Software Setup
1. Flash the OS image to a microSD card, boot PocketBeagle
2. Connect the board to internet
3. Install above libraries
```bash
sudo apt update
sudo apt install -y python3-pip
pip3 install Adafruit_BBIO spidev
```

4. Clone the repository
```bash
cd /var/lib/cloud9
git clone https://github.com/ashyel5/EDES301.git
cd EDES301/project_01

```

5. Configure the display of SPI pins
```bash
config-pin P1_06 spi_cs
config-pin P1_08 spi_sclk
config-pin P1_12 spi_d0
```

## Running Project
```bash 
python3 main.py
```
- Start menu: green button for Training Mode, red for Typing
- Training mode: enter morse with blue button
- Typing mode: blue enters morse, red deletes, green finishes
- `config.py` has settings like pin assignments, buzzer mute, display orientation



## File Overview

    File            |   Purpose 
--------------------|-----------
    button.py       |   Button class
    config.py       |   Pin assignments, settings
configure_pins.sh   |   Display pin assignments
    display.py      |   Display class
    indicator.py    |   Indicator class (LED and buzzer)
    main.py         |   Entry point
    morse_code.py   |   Converts between morse and letters
    morse_key.py    |   Converts button press to morse
    run             |   Handles autorun
    training_mode.py|   Manages Training Mode
    typing_mode.py  |   Manages Typing Mode