# BJT Amplifier Visualizer

A simple Python + Pygame visualizer made to demonstrate how a BJT transistor behaves in a common-emitter Class A configuration.

This project focuses on:

- voltage differences
- current flow
- collector/emitter behavior
- clipping
- transistor saturation
- cutoff region

The goal is not to simulate a real transistor with full physical accuracy, but to provide an intuitive visual representation of what happens inside the circuit.

---

## Features

- Common-emitter amplifier visualization
- Real-time waveform display
- Saturation clipping simulation
- Cutoff simulation
- Interactive parameter control
- Resizable window
- Live adjustment of:
  - Vcc
  - Frequency
  - Input amplitude
  - R1
  - R2
  - Re
  - Rc

---

## Controls

| Key | Function |
|---|---|
| V | Select Vcc |
| F | Select frequency |
| A | Select input amplitude |
| 1 | Select R1 |
| 2 | Select R2 |
| E | Select Re |
| C | Select Rc |
| = | Increase selected value |
| - | Decrease selected value |
| ENTER | Edit exact value |
| ESC | Cancel editing |

---

## Installation

Clone the repository:

```bash
git clone <repo-url>
cd <repo-name>
```

Create a virtual environment:

```bash
python3 -m venv venv
```

Activate it (Linux):

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run:

```bash
python3 main.py
```

## Requirements

- Python 3
- Pygame

## Notes

This is an educational visualization project, not a SPICE simulator.

Many transistor behaviors are intentionally simplified to improve clarity and visual understanding.
