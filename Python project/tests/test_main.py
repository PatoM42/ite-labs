"""Automated tests of the motion screw calculator. Run them with: py tests/test_main.py

The expected values come from the hand calculation in the technical report (thread S 100 x 24).
"""



## Modules
import os
import sys
import io
import unittest
from unittest.mock import patch

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."));

import Variables
import Inputs
import Operations
import Verification
import ThreadStandards
import Main


## Reference values (hand calculation, technical report, S 100 x 24)
Q = 306740;
SQRT3 = 3**0.5;
S100 = ThreadStandards.BUTTRESS[29];
S120 = ThreadStandards.BUTTRESS[31];

DEMO_ANSWERS = ["8", "2", "0.06", "3", "1", "10"];



## Personal values
class TestVariables(unittest.TestCase):
    """Tests of the personal values in Variables.py."""

    def test_force(self):
        """Q from DB = 31 and M = 3 is 306 740 N."""
        self.assertAlmostEqual(Variables.Q, Q, places=6);

    def test_thread_type_and_starts(self):
        """Odd DB gives an S thread, odd M gives 2 starts."""
        self.assertEqual(Variables.get_thread_type(), "S");
        self.assertEqual(Variables.get_thread_multiplicity(), 2);

    def test_length_is_capped(self):
        """The length L is limited to Lmax = 2000 mm."""
        self.assertEqual(Variables.Lmax, 2000);



## Formulas
class TestOperations(unittest.TestCase):
    """Tests of the formulas in Operations.py against the hand calculation."""

    def test_mean_diameter(self):
        """The preliminary mean diameter d_2' is 90.20 mm."""
        d_2 = Operations.get_mean_diameter2(Q, 0.75, 2, 8);
        self.assertAlmostEqual(d_2, 90.20, places=2);

    def test_nut_height_and_threads(self):
        """For S 100: h = 182 mm and z = 15.17."""
        h = Operations.get_nut_height(2, 91);
        self.assertEqual(h, 182);
        self.assertAlmostEqual(Operations.get_number_of_threads(h, 12), 15.17, places=2);

    def test_pressure_S100(self):
        """For S 100 with z_d = 10 the pressure is 11.92 MPa."""
        p = Operations.mean_thread_pressure(Q, 10, 91, 9);
        self.assertAlmostEqual(p, 11.92, places=2);

    def test_strength_S100(self):
        """For S 100: sigma_d, tau, sigma_red and k match the hand calculation."""
        gamma = Operations.get_helix_angle(2, 12, 91);
        beta_n = Operations.get_normal_profile_angle(3, gamma);
        phi = Operations.get_friction_angle(0.06, beta_n);

        sigma_d = Operations.get_compressive_stress(Q, 4923);
        M_k = Operations.get_torque(Q, 91, gamma, phi);
        tau = Operations.get_shear_stress(M_k, Operations.get_section_modulus(79.174));
        sigma_red = Operations.get_reduced_stress(sigma_d, tau, SQRT3);
        k = Operations.get_safety_factor(345, sigma_red);

        self.assertAlmostEqual(sigma_d, 62.31, places=2);
        self.assertAlmostEqual(tau, 20.73, places=2);
        self.assertAlmostEqual(sigma_red, 71.92, places=2);
        self.assertAlmostEqual(k, 4.80, places=2);



## Checks
class TestVerification(unittest.TestCase):
    """Tests of the checks in Verification.py, exactly at their limits."""

    def test_pressure_limit(self):
        """p equal to p_D passes, a bit more fails."""
        self.assertTrue(Verification.pressure_check(8, 8));
        self.assertFalse(Verification.pressure_check(8.01, 8));

    def test_strength_limit(self):
        """k equal to k_min passes, a bit less fails."""
        self.assertTrue(Verification.strength_check(1.75, 1.75));
        self.assertFalse(Verification.strength_check(1.74, 1.75));

    def test_self_locking(self):
        """gamma < phi is self-locking, gamma > phi is not."""
        self.assertTrue(Verification.self_locking_check(0.05, 0.06));
        self.assertFalse(Verification.self_locking_check(0.08, 0.06));



## Thread tables
class TestThreadStandards(unittest.TestCase):
    """Tests of the thread tables and the search in ThreadStandards.py."""

    def test_select_smallest_fitting_thread(self):
        """d_2' = 90.20 mm selects S 100."""
        thread = ThreadStandards.select_thread("S", 90.20);
        self.assertEqual(thread["d"], 100);

    def test_select_too_big(self):
        """A d_2' bigger than every thread gives None."""
        self.assertIsNone(ThreadStandards.select_thread("S", 500));

    def test_next_thread(self):
        """The thread after S 100 is S 110."""
        thread = ThreadStandards.select_next_thread("S", S100);
        self.assertEqual(thread["d"], 110);

    def test_end_of_table(self):
        """There is no thread after the last one."""
        last = ThreadStandards.BUTTRESS[-1];
        self.assertIsNone(ThreadStandards.select_next_thread("S", last));

    def test_thread_name(self):
        """The name of S 100 with 2 starts is "S 100 x 24 (P12)"."""
        self.assertEqual(ThreadStandards.get_thread_name("S", S100, 2), "S 100 x 24 (P12)");

    def test_tables_go_from_small_to_large(self):
        """Both tables are ordered by d_2, which the search needs."""
        for table in [ThreadStandards.TRAPEZOIDAL, ThreadStandards.BUTTRESS]:
            for n in range(len(table) - 1):
                self.assertLess(table[n]["d_2"], table[n + 1]["d_2"]);



## Inputs
@patch("builtins.print")
class TestInputs(unittest.TestCase):
    """Tests of the input validation in Inputs.py (input() is replaced by prepared answers)."""

    def test_text_is_rejected(self, mock_print):
        """Text is rejected and asked again."""
        with patch("builtins.input", side_effect=["abc", "8"]):
            self.assertEqual(Inputs.ask_number("p_D: ", 1, 30), 8.0);

    def test_out_of_range_is_rejected(self, mock_print):
        """A number out of range is rejected and asked again."""
        with patch("builtins.input", side_effect=["50", "8"]):
            self.assertEqual(Inputs.ask_number("p_D: ", 1, 30), 8.0);

    def test_range_limits_are_accepted(self, mock_print):
        """A value exactly at the limit is accepted."""
        with patch("builtins.input", side_effect=["1.5"]):
            self.assertEqual(Inputs.ask_nut_height_factor(), 1.5);

    def test_wrong_choice_is_rejected(self, mock_print):
        """A material that is not in the list is rejected."""
        with patch("builtins.input", side_effect=["9", "3"]):
            self.assertEqual(Inputs.ask_screw_material()[1], 345);



## Whole program
class TestMain(unittest.TestCase):
    """Tests of the whole program in Main.py."""

    def test_thread_S120_passes(self):
        """S 120 gives p = 7.53 MPa and k = 6.36 and passes both checks."""
        inputs = {"p_D": 8, "nut_height_factor": 2, "f": 0.06, "sigma_Kd": 345, "alpha": SQRT3, "z_d": 10};
        design = Main.get_design_values(inputs);
        result = Main.calculate_thread(S120, design, inputs);

        self.assertAlmostEqual(result["p"], 7.53, places=2);
        self.assertAlmostEqual(result["k"], 6.36, places=2);
        self.assertTrue(result["pressure_ok"] and result["strength_ok"]);

    def test_demo_run(self):
        """A full run with the demo answers ends with the thread S 120 x 32 (P16)."""
        output = io.StringIO();

        with patch("builtins.input", side_effect=DEMO_ANSWERS), patch("sys.stdout", output):
            Main.main();

        text = output.getvalue();
        self.assertIn("S 100 x 24 (P12)", text);
        self.assertIn("S 110 x 24 (P12)", text);
        self.assertIn("RESULT: thread S 120 x 32 (P16)", text);
        self.assertIn("k = 6.36", text);



## Start
if __name__ == "__main__":
    unittest.main(verbosity=2);
