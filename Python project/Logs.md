## Logs

# 09.12.2026

Added docstrings to every file, one commit per file, so each module and function explains what it returns, the formula and the units. `help()` shows them now.

Added `diagrams.md` with the program logic in text and three UML diagrams made with Mermaid: activity diagram (the flow with the checks and the loop), module diagram (which module uses which) and sequence diagram (one run in time order). Linked it from the README.

Added the MIT license and updated this log and the To-Do list.


# 08.12.2026

Added `.gitignore` so the `__pycache__` folder is not uploaded.

Added the `if __name__ == "__main__":` guard to `Main.py`, so the tests can import it without starting the program.

Added the automated tests in `tests/test_main.py` (22 tests: formulas, limits of the checks, thread tables, input validation and the whole program) and `tests.md` with the testing approach. The expected values come from my hand calculation.

Rewrote the README for the motion screw calculator: purpose, installation, usage, files, tests and limitations.

AI note: I used Claude (AI assistant) to help with the tests, the README, the docstrings and the diagrams. I went through the code to be able to explain it.


# 01.12.2026

Split the program into modules: Main, Variables, Inputs, ThreadStandards, Operations, Verification and Report. The program now picks the smallest thread from the table and tries the next bigger one until the pressure and strength checks pass. Compared the result with my hand calculation.


# 08.11.2026

Continued the calculation in `Calculator.py`.


# 04.11.2026

Advance the code part by adding the variables required for the calculation and the functions in would require to call. Creating everything together then will be divided into different classes and modules. 


e.g. :
* Main(), as in where the program would be started and be calling all the different modules to work on.
* variable module, where the variables would be process or saved.
* Calculation moduel, where all the calculations will be done as it would contain all the formulas
* Verification module, where the program would make comparisons and verify it the thread and nut pass the require test. ej: Strength Test.

Created Log.md, where would submit comments and ideas on what is the plan on the code and project and what was done in class or at my own time.

Created ToDo.md, Where would add some notes for myself and the professor as steps planned to-do and in case feedback is required, a place where the professor can add and suggest things change or add. The professor comments should be done in a different type or visible text as e.g. ||Comments: Need to change process diagram - work on how the modules interact||



