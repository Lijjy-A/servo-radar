# Servo Radar System

A makeshift radar built with an Arduino Uno, an ultrasonic sensor, and a servo motor. The servo sweeps the sensor back and forth to measure the distance to objects at each angle. A Python program logs the data, plots it as a radar-style chart, and compares this radar's range and resolution to real radar systems.

## How it works

1. The Arduino sweeps the servo from 0° to 175° and back in 1° steps.
2. At each angle, the ultrasonic sensor measures distance in centimeters.
3. The Arduino sends each reading to the computer over serial as `angle,distance` at 9600 baud.
4. The Python program saves valid readings to `sweep_data.csv`, plots them on a polar chart, and compares the radar's specs to commercial radar.

## Hardware

- Arduino Uno
- HC-SR04 ultrasonic sensor
- SG90 servo motor
- Breadboard and jumper wires

Pin connections:

| Part | Arduino pin |
| --- | --- |
| Sensor trigger | 11 |
| Sensor echo | 12 |
| Servo signal | 9 |

## Files

- `Servo-Radar_C_code.ino`: Arduino code in C. Controls the servo, triggers the sensor, and prints readings to serial.
- `Radar-ServoPythonCode.py`: Python program with a menu to run sweeps, plot results, and compare to real radar.
- `sweep_data.csv`: sample data from one run.

## Requirements

- Python 3 with `pyserial` and `matplotlib`
  `pip install pyserial matplotlib`
- Arduino IDE, with the built-in `Servo` library

## How to run

1. Wire the parts using the pin table above.
2. Open the `.ino` file in the Arduino IDE and upload it to the Arduino.
3. Close the Serial Monitor so the port is free.
4. In the Python file, set `PORT` to your Arduino's port (it is `COM4` in my code) and keep `BAUD = 9600`.
5. Run `python Radar-ServoPythonCode.py` and use the menu:
   - **1.** Start a new radar sweep (you choose how many readings)
   - **2.** View the last sweep as a polar radar plot
   - **3.** Compare this radar to car radar and NEXRAD weather radar
   - **4.** Exit

## Data cleaning

The Python program skips readings that are malformed, have no echo (distance of 0), or are beyond the sensor's roughly 400 cm range, since those are bad data.

## Radar comparison

Option 3 compares this radar's maximum range, range resolution, and angle resolution to a car radar and the NEXRAD weather radar, using specs from the NOAA NEXRAD technical document.

## Author

Lijhon Adhikari, Electrical Engineering at UC Merced
