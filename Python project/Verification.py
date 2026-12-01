## Checks
def pressure_check(p, p_D):

    return p <= p_D;



def strength_check(k, k_min):

    return k >= k_min;



def self_locking_check(gamma, phi):

    return gamma < phi;
