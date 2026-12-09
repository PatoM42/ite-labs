# UML Diagrams

The diagrams are written in [Mermaid](https://mermaid.js.org/), so GitHub draws them directly from the text.

## 1. Program logic

1. The program prints the title and asks the inputs: p_D, psi_h, f, the screw material and the hypothesis. A wrong answer is rejected and asked again.
2. From the personal values (DB, M) it gets the load Q, the thread type (Tr or S) and the number of starts i, then it calculates the preliminary mean diameter d_2'.
3. It selects the smallest standard thread with d_2 ≥ d_2'. If the table has no such thread, it stops with a message.
4. For the selected thread it calculates the nut height h and the number of threads z. If z > 8, it asks the designed number of threads z_d (only the first time).
5. It calculates the mean thread pressure p and checks p ≤ p_D.
6. If the pressure is OK, it calculates the angles (self-locking), the stresses and the safety factor k, and checks k ≥ k_min.
7. If both checks pass, it prints the RESULT. If not, it takes the next bigger thread and goes back to step 4. If there is no bigger thread, it prints that no thread passes.

## 2. Activity diagram

What the program does, step by step.

```mermaid
flowchart TD
    A(["Start"]) --> B["Print the title"]
    B --> C["Ask the inputs: p_D, psi_h, f, material, hypothesis"]
    C --> D["Get Q, thread type, i and the preliminary d_2'"]
    D --> E["Select the smallest thread with d_2 ≥ d_2'"]
    E --> F{"Thread found?"}
    F -- No --> G["Print: no thread is big enough"]
    G --> Z(["End"])
    F -- Yes --> H["Nut height h and number of threads z"]
    H --> I{"z > 8?"}
    I -- Yes --> J["Ask z_d (only the first time)"]
    I -- No --> K["Mean thread pressure p"]
    J --> K
    K --> L{"p ≤ p_D?"}
    L -- No --> N["Take the next bigger thread"]
    L -- Yes --> M["Angles, self-locking, stresses, safety factor k"]
    M --> O{"k ≥ k_min?"}
    O -- No --> N
    O -- Yes --> P["Print the RESULT"]
    P --> Z
    N --> Q{"Is there a next thread?"}
    Q -- Yes --> H
    Q -- No --> R["Print: no thread passes the checks"]
    R --> Z
```

## 3. Module diagram

The files of the program, their functions, and which module uses which (dashed arrow = "uses").

```mermaid
classDiagram
    direction TB

    class Main {
        <<module>>
        +ask_inputs() dict
        +get_design_values(inputs) dict
        +get_designed_number_of_threads(name, z, inputs) float
        +calculate_thread(thread, design, inputs) dict
        +main()
    }

    class Variables {
        <<module>>
        +DB, M, A
        +Q, L, Lmax
        +E, K_MIN
        +PROFILE_ANGLE, HEIGHT_FACTOR
        +SCREW_MATERIALS, HYPOTHESES
        +get_thread_type() str
        +get_thread_multiplicity() int
    }

    class Inputs {
        <<module>>
        +ask_number(question, minimum, maximum) float
        +ask_choice(question, options) tuple
        +ask_allowable_pressure() float
        +ask_nut_height_factor() float
        +ask_friction_coefficient() float
        +ask_screw_material() tuple
        +ask_hypothesis() tuple
        +ask_designed_number_of_threads(thread_name, z) float
    }

    class ThreadStandards {
        <<module>>
        +TRAPEZOIDAL
        +BUTTRESS
        +get_table(thread_type) list
        +select_thread(thread_type, d_2_min) dict
        +select_next_thread(thread_type, current_thread) dict
        +get_thread_name(thread_type, thread, i) str
    }

    class Operations {
        <<module>>
        +get_mean_diameter2(Q, height_factor, nut_height_factor, p_D) float
        +get_nut_height(nut_height_factor, d_2) float
        +get_number_of_threads(h, P) float
        +mean_thread_pressure(Q, z_d, d_2, H_1) float
        +get_helix_angle(i, P, d_2) float
        +get_normal_profile_angle(beta, gamma) float
        +get_friction_angle(f, beta_n) float
        +get_compressive_stress(Q, S_3) float
        +get_torque(Q, d_2, gamma, phi) float
        +get_section_modulus(d_3) float
        +get_shear_stress(M_k, W_k3) float
        +get_reduced_stress(sigma_d, tau, alpha) float
        +get_safety_factor(sigma_Kd, sigma_red) float
    }

    class Verification {
        <<module>>
        +pressure_check(p, p_D) bool
        +strength_check(k, k_min) bool
        +self_locking_check(gamma, phi) bool
    }

    class Report {
        <<module>>
        +ok_text(passed) str
        +print_title()
        +print_design_values(design, inputs)
        +print_thread_result(result)
        +print_final_result(result)
        +print_table_too_small(d_2_min)
        +print_no_thread()
    }

    class test_main {
        <<tests>>
        TestVariables
        TestOperations
        TestVerification
        TestThreadStandards
        TestInputs
        TestMain
    }

    Main ..> Variables : reads
    Main ..> Inputs : asks
    Main ..> ThreadStandards : selects thread
    Main ..> Operations : calculates
    Main ..> Verification : checks
    Main ..> Report : prints
    Inputs ..> Variables : materials, hypotheses
    Report ..> Variables : A, Q, L, K_MIN
    test_main ..> Main : tests
```

## 4. Sequence diagram

How the modules talk to each other during one run.

```mermaid
sequenceDiagram
    actor User
    participant Main
    participant Inputs
    participant ThreadStandards
    participant Operations
    participant Verification
    participant Report

    User->>Main: py Main.py
    Main->>Report: print_title()
    Main->>Inputs: ask p_D, psi_h, f, material, hypothesis
    Inputs-->>Main: valid answers
    Main->>Operations: get_mean_diameter2()
    Operations-->>Main: d_2'
    Main->>ThreadStandards: select_thread(type, d_2')
    ThreadStandards-->>Main: smallest fitting thread

    loop until a thread passes or the table ends
        Main->>Operations: h, z, p
        Main->>Verification: pressure_check(p, p_D)
        Main->>Operations: angles, stresses, k
        Main->>Verification: strength_check(k, k_min)
        Main->>Report: print_thread_result()
        Main->>ThreadStandards: select_next_thread() if a check failed
    end

    Main->>Report: print_final_result()
    Report-->>User: RESULT: thread S 120 x 32 (P16)
```
