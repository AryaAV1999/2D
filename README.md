# 2D PCB Layout 

# Description
This project creates a 2D PCB layout using Python and also shows the layout as SVG files.

 #  Approach

The project follows a simple and structured approach to generate a 2D PCB layout.

- Define the PCB board dimensions.
- Store the component information 
- Specify the position, size, and number of pins for each component.
- Draw the electrical connections (nets) between component pins.
- Export as an SVG file.
- Open the generated SVG file in SVG viewer to visualize the 2D PCB layout.

# Features
- Creates 2D PCB layouts
- Supports electronic components such as:
  - Resistors
  - Capacitors
  - LEDs
  - Diodes
  - Battery
- Creates SVG output 

# Project Files
- main.py
- Code.py (Example 1)
- LED Blinking.py (Example 2)
- Sample.py (Example 3)
- pcb_layout.svg
- pcb_layout_2d.svg
- pcb_layout_light.svg
# Requirements
- Python 3.x


# Assumptions

- Component positions are manually specified using x and y coordinates.
- Components do not overlap unless intentionally placed.
- Only basic electronic components (resistor, capacitor, LED, diode, battery, etc.) are supported.
- The program generates a 2D PCB layout only. 
- Net connections are predefined and are not generated automatically.
- The output is exported in SVG format.
- Python 3.x is installed on the system before running the program.

 # Limitations

- Automatic component placement is not supported.
- Automatic PCB routing is not implemented.
- The program is intended for simple PCB layouts 

# How to Run

```bash
python main.py
```

# Output

The program generates PCB layout as SVG files

# Author

Arya AV