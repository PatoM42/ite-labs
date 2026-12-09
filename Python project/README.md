# Motion Screw Calculator

## Purpose

A terminal program for MEMI Task 1 (Machine Elements): it designs the thread of a motion screw. It calculates the preliminary mean diameter, picks the smallest standard thread (trapezoidal Tr or buttress S) and checks it for thread pressure and core strength. If a check fails, it moves to the next bigger thread until one passes.

## Installation

* Python 3 (tested with Python 3.14).
* No other packages are needed: only `math` and `unittest` from the standard library.

Download or clone the repository and open the `Python project` folder.

## Usage

```
py Main.py
```

The program asks, in this order:

| Question | Example | Allowed |
|---|---|---|
| Allowable pressure p_D [MPa] | 8 | 1 to 30 |
| Nut height factor psi_h | 2 | 1.5 to 2.5 |
| Friction coefficient f | 0.06 | 0.01 to 0.2 |
| Screw material | 3 (C45) | 1, 2 or 3 |
| Hypothesis | 1 (HMH) | 1 or 2 |
| Designed number of threads z_d (only if z > 8) | 10 | 8 to 10 |

Wrong answers are rejected and asked again. The personal values (day and month of birth) are set in `Variables.py`.

Output: the input values, d_2', and for each thread tried its geometry, nut height, pressure, angles, stresses and safety factor, with OK / NOT OK. The last block is the thread that passes, for example:

```
RESULT: thread S 120 x 32 (P16) passes the pressure and strength check
p = 7.53 MPa,  k = 6.36,  z_d = 10.0,  h = 160.0 mm
```

## Files

| File | Job |
|---|---|
| `Main.py` | Connects the modules and runs the checking loop |
| `Variables.py` | Personal values, constants, materials, hypotheses |
| `Inputs.py` | Questions and input validation |
| `ThreadStandards.py` | Tr and S tables, thread search |
| `Operations.py` | One function per formula |
| `Verification.py` | Pressure, strength and self-locking checks |
| `Report.py` | Printing of the results |
| `tests/test_main.py` | Automated tests |

## Diagrams

The program logic and the UML diagrams (activity, module and sequence diagram) are in [diagrams.md](diagrams.md).

## Tests

```
py tests/test_main.py
```

The testing approach and the sample inputs and outputs are in [tests.md](tests.md).

## Limitations

* Buckling, kinematics, efficiency and the motor power are not calculated yet.
* Some table rows were corrected from the formulas and still have to be confirmed with the ČSN standard.
* The day and month of birth are fixed in `Variables.py`, not asked.
* With the demo inputs the final nut height ratio is h/d_2 = 1.48, slightly below 1.5.

## License

MIT License, see [LICENSE](../LICENSE).
