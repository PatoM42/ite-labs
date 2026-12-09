"""Motion screw calculator (MEMI Task 1). Start the program with: py Main.py

Asks the inputs, calculates the preliminary diameter, then checks the standard threads from
the smallest suitable one upwards until one passes the pressure and strength check.
"""



## Modules
import Variables
import Inputs
import Operations
import Verification
import Report
import ThreadStandards


## Inputs
def ask_inputs():
    """Ask all the inputs and return them in a dictionary.

    Keys: p_D, nut_height_factor, f, material, sigma_Kd, hypothesis, alpha and z_d (None until asked).
    """

    inputs = {};

    inputs["p_D"] = Inputs.ask_allowable_pressure();
    inputs["nut_height_factor"] = Inputs.ask_nut_height_factor();
    inputs["f"] = Inputs.ask_friction_coefficient();
    inputs["material"], inputs["sigma_Kd"] = Inputs.ask_screw_material();
    inputs["hypothesis"], inputs["alpha"] = Inputs.ask_hypothesis();
    inputs["z_d"] = None;

    return inputs;



## Design values
def get_design_values(inputs):
    """Return a dictionary with Q, thread type, beta, i, height factor and the preliminary d_2' [mm]."""

    design = {};

    design["Q"] = Variables.Q;
    design["thread_type"] = Variables.get_thread_type();
    design["beta"] = Variables.PROFILE_ANGLE[design["thread_type"]];
    design["i"] = Variables.get_thread_multiplicity();
    design["height_factor"] = Variables.HEIGHT_FACTOR[design["thread_type"]];

    design["d_2_min"] = Operations.get_mean_diameter2(design["Q"], design["height_factor"], inputs["nut_height_factor"], inputs["p_D"]);

    return design;



## Designed number of threads
def get_designed_number_of_threads(name, z, inputs):
    """Return z if z <= 8, otherwise the designed z_d (asked only once and kept in inputs)."""

    if z <= 8:
        return z;

    if inputs["z_d"] == None:
        inputs["z_d"] = Inputs.ask_designed_number_of_threads(name, z);

    return inputs["z_d"];



## Thread calculation
def calculate_thread(thread, design, inputs):
    """Calculate and check one thread and return all its values in a dictionary.

    If the pressure check fails, the angles and strength are skipped and strength_ok stays False.
    """

    Q = design["Q"];
    P = thread["P"];
    d_2 = thread["d_2"];

    result = {};
    result["thread"] = thread;
    result["name"] = ThreadStandards.get_thread_name(design["thread_type"], thread, design["i"]);
    result["p_D"] = inputs["p_D"];

    ## Nut height
    result["h"] = Operations.get_nut_height(inputs["nut_height_factor"], d_2);
    result["z"] = Operations.get_number_of_threads(result["h"], P);
    result["z_d"] = get_designed_number_of_threads(result["name"], result["z"], inputs);
    result["h_d"] = result["z_d"] * P;

    ## Thread pressure
    result["p"] = Operations.mean_thread_pressure(Q, result["z_d"], d_2, thread["H_1"]);
    result["pressure_ok"] = Verification.pressure_check(result["p"], inputs["p_D"]);
    result["strength_ok"] = False;

    if result["pressure_ok"] == False:
        return result;

    ## Thread angles
    result["gamma"] = Operations.get_helix_angle(design["i"], P, d_2);
    result["beta_n"] = Operations.get_normal_profile_angle(design["beta"], result["gamma"]);
    result["phi"] = Operations.get_friction_angle(inputs["f"], result["beta_n"]);
    result["self_locking"] = Verification.self_locking_check(result["gamma"], result["phi"]);

    ## Strength
    result["sigma_d"] = Operations.get_compressive_stress(Q, thread["S_3"]);
    result["M_k"] = Operations.get_torque(Q, d_2, result["gamma"], result["phi"]);
    result["W_k3"] = Operations.get_section_modulus(thread["d_3"]);
    result["tau"] = Operations.get_shear_stress(result["M_k"], result["W_k3"]);
    result["sigma_red"] = Operations.get_reduced_stress(result["sigma_d"], result["tau"], inputs["alpha"]);
    result["k"] = Operations.get_safety_factor(inputs["sigma_Kd"], result["sigma_red"]);
    result["strength_ok"] = Verification.strength_check(result["k"], Variables.K_MIN);

    return result;



## Main program
def main():
    """Run the whole program: inputs, preliminary design, thread selection and the checking loop."""

    Report.print_title();

    ## Inputs
    inputs = ask_inputs();

    ## Preliminary design
    design = get_design_values(inputs);
    Report.print_design_values(design, inputs);

    ## Thread selection
    thread = ThreadStandards.select_thread(design["thread_type"], design["d_2_min"]);

    if thread == None:
        Report.print_table_too_small(design["d_2_min"]);
        return;

    ## Checking loop
    while thread != None:

        result = calculate_thread(thread, design, inputs);
        Report.print_thread_result(result);

        if result["pressure_ok"] == True and result["strength_ok"] == True:
            Report.print_final_result(result);
            return;

        thread = ThreadStandards.select_next_thread(design["thread_type"], thread);

    Report.print_no_thread();


## Start
if __name__ == "__main__":
    main();
