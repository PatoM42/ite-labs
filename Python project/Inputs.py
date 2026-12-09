"""Questions asked to the user.

Every function keeps asking until the answer is valid, so the calculation only gets acceptable values.
"""

import Variables



## General questions
def ask_number(question, minimum, maximum):
    """Ask for a number until it is valid and between minimum and maximum, then return it as a float."""

    while True:

        answer = input(question);

        try:
            value = float(answer);

        except ValueError:
            print("Invalid input! Please enter a number.");
            continue;

        if value >= minimum and value <= maximum:
            return value;

        print("Invalid input! Please enter a value between " + str(minimum) + " and " + str(maximum) + ".");



def ask_choice(question, options):
    """Print the options, ask until the user enters one of the keys and return its (name, value) pair.

    options: dictionary such as {"1": ("HMH", 1.73), ...}.
    """

    for key in options:
        print("  " + key + ") " + options[key][0]);

    while True:

        answer = input(question).strip();

        if answer in options:
            return options[answer];

        print("Invalid input! Please enter one of: " + ", ".join(options) + ".");



## Calculation questions
def ask_allowable_pressure():
    """Ask for the allowable pressure p_D [MPa], from 1 to 30."""

    return ask_number("Enter the allowable pressure p_D (steel - bronze: 8 - 10) [MPa]: ", 1, 30);



def ask_nut_height_factor():
    """Ask for the nut height factor psi_h, from 1.5 to 2.5."""

    return ask_number("Enter the nut height factor (It can be from 1.5 to 2.5): ", 1.5, 2.5);



def ask_friction_coefficient():
    """Ask for the coefficient of friction f, from 0.01 to 0.2."""

    return ask_number("Enter the coefficient of friction f (steel - bronze, lubricated: about 0.06): ", 0.01, 0.2);



def ask_screw_material():
    """Ask for the screw material and return its (name, sigma_Kd [MPa]) pair."""

    print("Materials of the motion screw:");

    return ask_choice("Choose the material (1, 2 or 3): ", Variables.SCREW_MATERIALS);



def ask_hypothesis():
    """Ask for the reduced stress hypothesis and return its (name, alpha) pair (HMH: sqrt(3), tau MAX: 2)."""

    print("Hypothesis for the reduced stress:");

    return ask_choice("Choose the hypothesis (1 or 2): ", Variables.HYPOTHESES);



def ask_designed_number_of_threads(thread_name, z):
    """Ask for the designed number of threads z_d (8 to 10), used when the calculated z is bigger than 8."""

    return ask_number(thread_name + ": z = " + str(round(z, 2)) + " is bigger than 8. Enter the designed number of threads z_d (It can be from 8 to 10): ", 8, 10);
