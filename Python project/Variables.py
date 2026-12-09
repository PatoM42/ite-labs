"""Fixed values of the assignment: personal values, load, length, constants and tables.

DB (day of birth) and M (month) give A, the load Q [N] and the length L [mm].
The thread type and multiplicity also come from DB and M.
"""

import math


## Personal values
DB = 31;
M = 3;
A = int(str(DB) + str(M) + "0");


## Load and length
Q = 0.098 * A * 1000;
L = (DB + 18) * math.sqrt(A);

if L >= 2000:
    Lmax = 2000;

else:
    Lmax = L;


## Constants
E = 2.06 * 10**5;
K_MIN = 1.75;

PROFILE_ANGLE = {"Tr": 15, "S": 3};

HEIGHT_FACTOR = {"Tr": 0.5, "S": 0.75};

SCREW_MATERIALS = {
    "1": ("11 500 (1.0050, E295)", 265),
    "2": ("12 040 (1.0501, C35)", 285),
    "3": ("12 050 (1.0503, C45)", 345),
};

HYPOTHESES = {
    "1": ("HMH", math.sqrt(3)),
    "2": ("tau MAX", 2),
};



## Thread type and multiplicity
def get_thread_type():
    """Return the thread type: "Tr" (trapezoidal) if DB is even, "S" (buttress) if DB is odd."""

    if DB % 2 == 0:
        return "Tr";

    return "S";



def get_thread_multiplicity():
    """Return the number of thread starts i: 1 if M is even, 2 if M is odd."""

    if M % 2 == 0:
        return 1;

    return 2;
