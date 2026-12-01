import math
import Variables


## Helpers
def ok_text(passed):

    if passed == True:
        return "OK";

    return "NOT OK";



## Title
def print_title():

    print("==================================================");
    print(" Motion screw calculation - MEMI Task 1");
    print("==================================================");



## Input values
def print_design_values(design, inputs):

    print("\n---------- Input values ----------");
    print(" A = " + str(Variables.A) + "  (DB = " + str(Variables.DB) + ", M = " + str(Variables.M) + ")");
    print(" Q = " + str(round(design["Q"], 2)) + " N");
    print(" L = " + str(round(Variables.L, 2)) + " mm  ->  Lmax = " + str(round(Variables.Lmax, 2)) + " mm");
    print(" Thread type: " + design["thread_type"] + "  (beta = " + str(design["beta"]) + " deg),  i = " + str(design["i"]));
    print(" p_D = " + str(inputs["p_D"]) + " MPa,  psi_h = " + str(inputs["nut_height_factor"]) + ",  f = " + str(inputs["f"]));
    print(" Screw material: " + inputs["material"] + ",  sigma_Kd = " + str(inputs["sigma_Kd"]) + " MPa");
    print(" Hypothesis: " + inputs["hypothesis"] + "  (alpha = " + str(round(inputs["alpha"], 3)) + ")");

    print("\n---------- Preliminary design ----------");
    print(" Preliminary mean diameter d_2' = " + str(round(design["d_2_min"], 3)) + " mm");



## Thread results
def print_thread_result(result):

    thread = result["thread"];

    print("\n==================================================");
    print(" Thread: " + result["name"]);
    print("==================================================");
    print(" d = " + str(thread["d"]) + " mm,  P = " + str(thread["P"]) + " mm,  d_2 = " + str(thread["d_2"]) + " mm,  d_3 = " + str(thread["d_3"]) + " mm");
    print(" D_1 = " + str(thread["D_1"]) + " mm,  H_1 = " + str(thread["H_1"]) + " mm,  S_3 = " + str(thread["S_3"]) + " mm^2");

    print("\n Nut height h = psi_h * d_2 = " + str(round(result["h"], 2)) + " mm");
    print(" Number of threads z = h/P = " + str(round(result["z"], 2)));
    print(" Designed number of threads z_d = " + str(result["z_d"]));
    print(" Designed nut height h = z_d * P = " + str(round(result["h_d"], 2)) + " mm");

    print("\n Mean thread pressure p = " + str(round(result["p"], 2)) + " MPa  (p_D = " + str(result["p_D"]) + " MPa)  -> " + ok_text(result["pressure_ok"]));

    if result["pressure_ok"] == False:
        print(" -> trying the next bigger thread");
        return;

    print("\n Helix angle gamma = " + str(round(math.degrees(result["gamma"]), 3)) + " deg");
    print(" Normal profile angle beta_n = " + str(round(math.degrees(result["beta_n"]), 3)) + " deg");
    print(" Friction angle phi' = " + str(round(math.degrees(result["phi"]), 3)) + " deg");

    if result["self_locking"] == True:
        print(" gamma < phi' -> the thread is self-locking");

    else:
        print(" gamma >= phi' -> the thread is NOT self-locking");

    print("\n Compressive stress sigma_d = Q/S_3 = " + str(round(result["sigma_d"], 2)) + " MPa");
    print(" Torque M_k = " + str(round(result["M_k"], 1)) + " N*mm  (" + str(round(result["M_k"]/1000, 2)) + " N*m)");
    print(" Section modulus W_k3 = " + str(round(result["W_k3"], 1)) + " mm^3");
    print(" Shear stress tau = M_k/W_k3 = " + str(round(result["tau"], 2)) + " MPa");
    print(" Reduced stress sigma_red = " + str(round(result["sigma_red"], 2)) + " MPa");
    print(" Factor of safety k = " + str(round(result["k"], 2)) + "  (k_min = " + str(Variables.K_MIN) + ")  -> " + ok_text(result["strength_ok"]));

    if result["strength_ok"] == False:
        print(" -> trying the next bigger thread");



## Final result
def print_final_result(result):

    print("\n==================================================");
    print(" RESULT: thread " + result["name"] + " passes the pressure and strength check");
    print("  p = " + str(round(result["p"], 2)) + " MPa,  k = " + str(round(result["k"], 2)) + ",  z_d = " + str(result["z_d"]) + ",  h = " + str(round(result["h_d"], 2)) + " mm");
    print("==================================================");



## Messages
def print_table_too_small(d_2_min):

    print("\n No thread in the table is big enough for d_2' = " + str(round(d_2_min, 3)) + " mm. Try a bigger p_D or nut height factor.");



def print_no_thread():

    print("\n No thread in the table passes the checks. Try a bigger p_D or z_d, or a stronger material.");
