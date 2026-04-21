# Resistor Color Band Calculator

A CLI TOOL THAT CALCULATE RESISTANCE OF A RESISTOR FROM COLOR BAND INPUTS.

## How to run

'''bash
python resistor.py --band1 red --band2 green --multiplier orange --tolerance gold

'''
## Example output

The resistance of the given resistor is 25.0kΩ ±5%

## Features

- 3-band and 4-band (precision) resistor suppoert
- Logs all calculations to resistor.csv
- Error handling for invalid color inputs
- Timing decorator for performance measurement 
- Generator-based log streaming for memory-efficient history reading

## Concept covered

OOP · Inheritance · Decorators · Generators · File I/O · CSV · Logging · argparse · CLI
