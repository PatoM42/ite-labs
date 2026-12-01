import Variables



## General questions
def ask_number(question, minimum, maximum):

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

    for key in options:
        print("  " + key + ") " + options[key][0]);

    while True:

        answer = input(question).strip();

        if answer in options:
            return options[answer];

        print("Invalid input! Please enter one of: " + ", ".join(options) + ".");



## Calculation questions
def ask_allowable_pressure():

    return ask_number("Enter the allowable pressure p_D (steel - bronze: 8 - 10) [MPa]: ", 1, 30);



def ask_nut_height_factor():

    return ask_number("Enter the nut height factor (It can be from 1.5 to 2.5): ", 1.5, 2.5);



def ask_friction_coefficient():

    return ask_number("Enter the coefficient of friction f (steel - bronze, lubricated: about 0.06): ", 0.01, 0.2);



def ask_screw_material():

    print("Materials of the motion screw:");

    return ask_choice("Choose the material (1, 2 or 3): ", Variables.SCREW_MATERIALS);



def ask_hypothesis():

    print("Hypothesis for the reduced stress:");

    return ask_choice("Choose the hypothesis (1 or 2): ", Variables.HYPOTHESES);



def ask_designed_number_of_threads(thread_name, z):

    return ask_number(thread_name + ": z = " + str(round(z, 2)) + " is bigger than 8. Enter the designed number of threads z_d (It can be from 8 to 10): ", 8, 10);
