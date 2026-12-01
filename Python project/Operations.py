import math



## Preliminary design
def get_mean_diameter2(Q, height_factor, nut_height_factor, p_D):

    return math.sqrt(Q/(math.pi*height_factor*nut_height_factor*p_D));



## Nut height and number of threads
def get_nut_height(nut_height_factor, d_2):

    return nut_height_factor * d_2;



def get_number_of_threads(h, P):

    return h/P;



## Thread pressure
def mean_thread_pressure(Q, z_d, d_2, H_1):

    return Q/(z_d*math.pi*d_2*H_1);



## Thread angles
def get_helix_angle(i, P, d_2):

    return math.atan((i*P)/(math.pi*d_2));



def get_normal_profile_angle(beta, gamma):

    return math.atan(math.tan(math.radians(beta))*math.cos(gamma));



def get_friction_angle(f, beta_n):

    return math.atan(f/math.cos(beta_n));



## Strength
def get_compressive_stress(Q, S_3):

    return Q/S_3;



def get_torque(Q, d_2, gamma, phi):

    return Q*(d_2/2)*math.tan(gamma + phi);



def get_section_modulus(d_3):

    return math.pi*d_3**3/16;



def get_shear_stress(M_k, W_k3):

    return M_k/W_k3;



def get_reduced_stress(sigma_d, tau, alpha):

    return math.sqrt(sigma_d**2 + alpha**2 * tau**2);



def get_safety_factor(sigma_Kd, sigma_red):

    return sigma_Kd/sigma_red;
