# Tests

## Approach

The reference for all expected values is my hand calculation from the technical report of MEMI Task 1 (thread S 100 x 24, p_D = 8 MPa, steel C45, HMH hypothesis).

Testing was done in two steps:

1. **Manual testing.** I ran the program and compared every value with the hand calculation. I also typed wrong answers (text, numbers out of range) to see that they are asked again.
2. **Automated testing.** The same cases are written with `unittest` in `tests/test_main.py`, so they can be repeated with one command after every change.

The automated tests go from small to large:

* **Unit tests**: each module on its own (`Variables`, `Operations`, `Verification`, `ThreadStandards`, `Inputs`).
* **Limit tests**: values exactly on the limit of a check (p = p_D, k = 1.75) and just over it.
* **Input tests**: `input()` is replaced by `unittest.mock.patch`, so the wrong answers are typed automatically.
* **Whole program**: `Main.main()` runs with the demo answers and the printed result is checked.

Decimal values are compared with `assertAlmostEqual(..., places=2)`, because the hand calculation is rounded to two decimals.

## How to run

From the `Python project` folder:

```
py tests/test_main.py
```

Expected result: `Ran 22 tests ... OK`.

## Sample inputs and outputs

| Module | Input | Expected output |
|---|---|---|
| Variables | DB = 31, M = 3 | Q = 306 740 N, thread S, i = 2, Lmax = 2000 mm |
| Operations | Q = 306 740 N, psi_H = 0.75, psi_h = 2, p_D = 8 | d_2' = 90.20 mm |
| Operations | psi_h = 2, d_2 = 91, P = 12 | h = 182 mm, z = 15.17 |
| Operations | S 100 x 24, z_d = 10 | p = 11.92 MPa |
| Operations | S 100 x 24, C45, HMH | sigma_d = 62.31, tau = 20.73, sigma_red = 71.92 MPa, k = 4.80 |
| Verification | p = 8, p_D = 8 / p = 8.01 | True / False |
| Verification | k = 1.75 / k = 1.74 | True / False |
| Verification | gamma = 0.05, phi = 0.06 / gamma = 0.08 | True / False (self-locking) |
| ThreadStandards | S, d_2' = 90.20 | S 100 |
| ThreadStandards | S, d_2' = 500 | None (table too small) |
| ThreadStandards | next after S 100 / after the last row | S 110 / None |
| ThreadStandards | S 100, i = 2 | name "S 100 x 24 (P12)" |
| ThreadStandards | both tables | d_2 grows row by row |
| Inputs | "abc", then "8" | 8.0 |
| Inputs | "50", then "8" (range 1 to 30) | 8.0 |
| Inputs | "1.5" for the nut height factor | 1.5 (limit accepted) |
| Inputs | material "9", then "3" | C45, 345 MPa |
| Main | S 120 x 32, p_D = 8, C45, HMH, z_d = 10 | p = 7.53 MPa, k = 6.36, both checks OK |
| Main | demo answers 8, 2, 0.06, 3, 1, 10 | S 100 and S 110 fail, result S 120 x 32 (P16), k = 6.36 |

## Not tested

* Buckling, kinematics and the motor, because they are not in the program yet.
* The table values themselves against the ČSN standard; only their order is tested.
