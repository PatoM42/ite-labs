"""Formulas of the motion screw calculation.

Each function calculates one value and returns it. Units: N, mm, MPa, angles in radians
(except beta, which is given in degrees).
"""

import math



## Preliminary design
def get_mean_diameter2(Q, height_factor, nut_height_factor, p_D):
    """Return the preliminary mean diameter d_2' = sqrt(Q / (pi * psi_H * psi_h * p_D)) [mm].

    Q: axial force [N], height_factor: psi_H, nut_height_factor: psi_h, p_D: allowable pressure [MPa].
    """

    return math.sqrt(Q/(math.pi*height_factor*nut_height_factor*p_D));



## Nut height and number of threads
def get_nut_height(nut_height_factor, d_2):
    """Return the nut height h = psi_h * d_2 [mm]."""

    return nut_height_factor * d_2;



def get_number_of_threads(h, P):
    """Return the number of threads in the nut z = h / P (h and pitch P in mm)."""

    return h/P;



## Thread pressure
def mean_thread_pressure(Q, z_d, d_2, H_1):
    """Return the mean pressure in the thread p = Q / (z_d * pi * d_2 * H_1) [MPa].

    Q: axial force [N], z_d: designed number of threads, d_2: mean diameter [mm], H_1: working height [mm].
    """

    return Q/(z_d*math.pi*d_2*H_1);



## Thread angles
def get_helix_angle(i, P, d_2):
    """Return the helix angle gamma [rad] from tan(gamma) = i * P / (pi * d_2).

    i: number of starts, P: pitch [mm], d_2: mean diameter [mm].
    """

    return math.atan((i*P)/(math.pi*d_2));



def get_normal_profile_angle(beta, gamma):
    """Return the flank angle in the normal plane beta_n [rad] from tan(beta_n) = tan(beta) * cos(gamma).

    beta: flank angle [deg], gamma: helix angle [rad].
    """

    return math.atan(math.tan(math.radians(beta))*math.cos(gamma));



def get_friction_angle(f, beta_n):
    """Return the friction angle phi' [rad] from tan(phi') = f / cos(beta_n).

    f: coefficient of friction, beta_n: normal flank angle [rad].
    """

    return math.atan(f/math.cos(beta_n));



## Strength
def get_compressive_stress(Q, S_3):
    """Return the compressive stress in the screw core sigma_d = Q / S_3 [MPa] (S_3 in mm^2)."""

    return Q/S_3;



def get_torque(Q, d_2, gamma, phi):
    """Return the torque M_k = Q * d_2/2 * tan(gamma + phi') [N*mm] (angles in rad)."""

    return Q*(d_2/2)*math.tan(gamma + phi);



def get_section_modulus(d_3):
    """Return the section modulus in torsion of the core W_k3 = pi * d_3^3 / 16 [mm^3]."""

    return math.pi*d_3**3/16;



def get_shear_stress(M_k, W_k3):
    """Return the shear stress from torsion tau = M_k / W_k3 [MPa]."""

    return M_k/W_k3;



def get_reduced_stress(sigma_d, tau, alpha):
    """Return the reduced stress sigma_red = sqrt(sigma_d^2 + alpha^2 * tau^2) [MPa].

    alpha: sqrt(3) for HMH, 2 for tau MAX.
    """

    return math.sqrt(sigma_d**2 + alpha**2 * tau**2);



def get_safety_factor(sigma_Kd, sigma_red):
    """Return the safety factor k = sigma_Kd / sigma_red (sigma_Kd: yield strength in compression [MPa])."""

    return sigma_Kd/sigma_red;
