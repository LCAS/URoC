<!-- GENERATED FILE: do not edit by hand. Run `make generate` to update. -->

# Concept map

Concepts are the tool-independent ideas that items are written around. They link items across Knowledge Areas, and they are what stays stable when tools change. Edit the registry in `bok/concepts.yaml`.

## Concepts and the items that use them

```mermaid
flowchart LR
  subgraph ka_SYS["SYS"]
    SYS_1_1["SYS-1.1"]
    SYS_2_1["SYS-2.1"]
    SYS_4_1["SYS-4.1"]
  end
  subgraph ka_SWE["SWE"]
    SWE_1_1["SWE-1.1"]
    SWE_2_1["SWE-2.1"]
    SWE_3_2["SWE-3.2"]
    SWE_4_1["SWE-4.1"]
  end
  subgraph ka_AIE["AIE"]
    AIE_1_1["AIE-1.1"]
    AIE_1_3["AIE-1.3"]
  end
  subgraph ka_SIM["SIM"]
    SIM_1_1["SIM-1.1"]
    SIM_2_3["SIM-2.3"]
  end
  subgraph ka_OPS["OPS"]
    OPS_1_1["OPS-1.1"]
  end
  subgraph ka_KIN["KIN"]
    KIN_1_1["KIN-1.1"]
  end
  subgraph ka_EST["EST"]
    EST_1_1["EST-1.1"]
  end
  subgraph ka_PLAN["PLAN"]
    PLAN_1_1["PLAN-1.1"]
  end
  subgraph ka_HW["HW"]
    HW_1_1["HW-1.1"]
  end
  subgraph ka_PRO["PRO"]
    PRO_1_1["PRO-1.1"]
    PRO_1_2["PRO-1.2"]
    PRO_1_3["PRO-1.3"]
    PRO_2_1["PRO-2.1"]
    PRO_2_2["PRO-2.2"]
    PRO_2_3["PRO-2.3"]
    PRO_3_1["PRO-3.1"]
    PRO_3_2["PRO-3.2"]
    PRO_3_3["PRO-3.3"]
  end
  c_accountability(("Professional accountability")):::concept
  c_ai_coding_assistants(("AI coding assistants")):::concept
  c_architecture(("System architecture")):::concept
  c_build_systems(("Build systems and packaging")):::concept
  c_code_review(("Code review")):::concept
  c_component_selection(("Component selection")):::concept
  c_continuous_integration(("Continuous integration")):::concept
  c_critical_appraisal(("Critical appraisal of sources")):::concept
  c_ethics(("Engineering ethics")):::concept
  c_field_trials(("Field trials")):::concept
  c_functional_safety(("Functional safety")):::concept
  c_hardware_in_the_loop(("Hardware-in-the-loop testing")):::concept
  c_hazard_analysis(("Hazard analysis")):::concept
  c_inclusive_design(("Inclusive design")):::concept
  c_interfaces(("Interfaces and contracts")):::concept
  c_localisation(("Localisation")):::concept
  c_middleware(("Robotics middleware")):::concept
  c_navigation(("Navigation")):::concept
  c_observability(("Observability and debugging")):::concept
  c_operational_context(("Operational context")):::concept
  c_path_planning(("Path planning")):::concept
  c_physics_simulation(("Physics simulation")):::concept
  c_professional_development(("Professional development")):::concept
  c_project_management(("Project management")):::concept
  c_quality_management(("Quality management")):::concept
  c_regression_testing(("Regression testing")):::concept
  c_regulation_and_standards(("Regulation, standards and intellectual property")):::concept
  c_reliability_metrics(("Reliability metrics")):::concept
  c_reproducible_environments(("Reproducible environments")):::concept
  c_requirements(("Requirements")):::concept
  c_security_by_design(("Security by design")):::concept
  c_sensor_models(("Sensor models")):::concept
  c_sim_to_real(("Sim-to-real transfer")):::concept
  c_specification(("Specification-first development")):::concept
  c_state_estimation(("State estimation")):::concept
  c_sustainability(("Sustainability")):::concept
  c_technical_communication(("Technical communication")):::concept
  c_testing(("Software testing")):::concept
  c_transforms(("Coordinate frames and transforms")):::concept
  c_verification(("Verification of generated work")):::concept
  c_version_control(("Version control")):::concept
  c_requirements --- SYS_1_1
  c_operational_context --- SYS_1_1
  c_architecture --- SYS_2_1
  c_interfaces --- SYS_2_1
  c_middleware --- SYS_2_1
  c_hazard_analysis --- SYS_4_1
  c_functional_safety --- SYS_4_1
  c_security_by_design --- SYS_4_1
  c_version_control --- SWE_1_1
  c_code_review --- SWE_1_1
  c_build_systems --- SWE_2_1
  c_reproducible_environments --- SWE_2_1
  c_testing --- SWE_3_2
  c_regression_testing --- SWE_3_2
  c_continuous_integration --- SWE_3_2
  c_code_review --- SWE_4_1
  c_observability --- SWE_4_1
  c_interfaces --- SWE_4_1
  c_specification --- AIE_1_1
  c_ai_coding_assistants --- AIE_1_1
  c_verification --- AIE_1_3
  c_ai_coding_assistants --- AIE_1_3
  c_accountability --- AIE_1_3
  c_physics_simulation --- SIM_1_1
  c_sensor_models --- SIM_1_1
  c_sim_to_real --- SIM_2_3
  c_physics_simulation --- SIM_2_3
  c_hardware_in_the_loop --- SIM_2_3
  c_field_trials --- OPS_1_1
  c_reliability_metrics --- OPS_1_1
  c_observability --- OPS_1_1
  c_transforms --- KIN_1_1
  c_state_estimation --- EST_1_1
  c_localisation --- EST_1_1
  c_path_planning --- PLAN_1_1
  c_navigation --- PLAN_1_1
  c_component_selection --- HW_1_1
  c_requirements --- HW_1_1
  c_ethics --- PRO_1_1
  c_accountability --- PRO_1_1
  c_sustainability --- PRO_1_2
  c_ethics --- PRO_1_2
  c_inclusive_design --- PRO_1_3
  c_requirements --- PRO_1_3
  c_technical_communication --- PRO_2_1
  c_critical_appraisal --- PRO_2_2
  c_verification --- PRO_2_2
  c_professional_development --- PRO_2_3
  c_project_management --- PRO_3_1
  c_regulation_and_standards --- PRO_3_2
  c_functional_safety --- PRO_3_2
  c_quality_management --- PRO_3_3
  c_reliability_metrics --- PRO_3_3
  classDef concept fill:#002D5F,stroke:#002D5F,color:#ffffff;
```

## Which concepts appear together

Edge labels count the items that use both concepts.

```mermaid
flowchart LR
  c_accountability(("Professional accountability"))
  c_ai_coding_assistants(("AI coding assistants"))
  c_architecture(("System architecture"))
  c_build_systems(("Build systems and packaging"))
  c_code_review(("Code review"))
  c_component_selection(("Component selection"))
  c_continuous_integration(("Continuous integration"))
  c_critical_appraisal(("Critical appraisal of sources"))
  c_ethics(("Engineering ethics"))
  c_field_trials(("Field trials"))
  c_functional_safety(("Functional safety"))
  c_hardware_in_the_loop(("Hardware-in-the-loop testing"))
  c_hazard_analysis(("Hazard analysis"))
  c_inclusive_design(("Inclusive design"))
  c_interfaces(("Interfaces and contracts"))
  c_localisation(("Localisation"))
  c_middleware(("Robotics middleware"))
  c_navigation(("Navigation"))
  c_observability(("Observability and debugging"))
  c_operational_context(("Operational context"))
  c_path_planning(("Path planning"))
  c_physics_simulation(("Physics simulation"))
  c_quality_management(("Quality management"))
  c_regression_testing(("Regression testing"))
  c_regulation_and_standards(("Regulation, standards and intellectual property"))
  c_reliability_metrics(("Reliability metrics"))
  c_reproducible_environments(("Reproducible environments"))
  c_requirements(("Requirements"))
  c_security_by_design(("Security by design"))
  c_sensor_models(("Sensor models"))
  c_sim_to_real(("Sim-to-real transfer"))
  c_specification(("Specification-first development"))
  c_state_estimation(("State estimation"))
  c_sustainability(("Sustainability"))
  c_testing(("Software testing"))
  c_verification(("Verification of generated work"))
  c_version_control(("Version control"))
  c_accountability ---|1| c_ai_coding_assistants
  c_accountability ---|1| c_ethics
  c_accountability ---|1| c_verification
  c_ai_coding_assistants ---|1| c_specification
  c_ai_coding_assistants ---|1| c_verification
  c_architecture ---|1| c_interfaces
  c_architecture ---|1| c_middleware
  c_build_systems ---|1| c_reproducible_environments
  c_code_review ---|1| c_interfaces
  c_code_review ---|1| c_observability
  c_code_review ---|1| c_version_control
  c_component_selection ---|1| c_requirements
  c_continuous_integration ---|1| c_regression_testing
  c_continuous_integration ---|1| c_testing
  c_critical_appraisal ---|1| c_verification
  c_ethics ---|1| c_sustainability
  c_field_trials ---|1| c_observability
  c_field_trials ---|1| c_reliability_metrics
  c_functional_safety ---|1| c_hazard_analysis
  c_functional_safety ---|1| c_regulation_and_standards
  c_functional_safety ---|1| c_security_by_design
  c_hardware_in_the_loop ---|1| c_physics_simulation
  c_hardware_in_the_loop ---|1| c_sim_to_real
  c_hazard_analysis ---|1| c_security_by_design
  c_inclusive_design ---|1| c_requirements
  c_interfaces ---|1| c_middleware
  c_interfaces ---|1| c_observability
  c_localisation ---|1| c_state_estimation
  c_navigation ---|1| c_path_planning
  c_observability ---|1| c_reliability_metrics
  c_operational_context ---|1| c_requirements
  c_physics_simulation ---|1| c_sensor_models
  c_physics_simulation ---|1| c_sim_to_real
  c_quality_management ---|1| c_reliability_metrics
  c_regression_testing ---|1| c_testing
  c_interfaces -.->|narrower than| c_architecture
  c_middleware -.->|narrower than| c_architecture
  c_functional_safety -.->|narrower than| c_hazard_analysis
  c_regression_testing -.->|narrower than| c_testing
  c_verification -.->|narrower than| c_testing
  c_sensor_models -.->|narrower than| c_physics_simulation
  c_localisation -.->|narrower than| c_state_estimation
```

## Concept registry

| Concept | Definition | Broader | Used by |
|---|---|---|---|
| `accountability` Professional accountability | The engineer remains responsible for every change they commit, whatever tools produced it. | - | AIE-1.3, PRO-1.1 |
| `ai-coding-assistants` AI coding assistants | LLM-based tools that write, edit and run code from natural-language instructions. | - | AIE-1.1, AIE-1.3 |
| `architecture` System architecture | Decomposition of a system into components and their relationships, with the rationale for the trade-offs made. | - | SYS-2.1 |
| `build-systems` Build systems and packaging | Tools and conventions that turn source code into installable, versioned components with declared dependencies. | - | SWE-2.1 |
| `code-review` Code review | Structured examination of changes by others before they are merged, to find defects and share knowledge. | - | SWE-1.1, SWE-4.1 |
| `component-selection` Component selection | Choosing parts and materials against requirements, with explicit trade-offs and verification of their real performance. | - | HW-1.1 |
| `continuous-integration` Continuous integration | Automatically building and testing every change so problems are found early. | - | SWE-3.2 |
| `critical-appraisal` Critical appraisal of sources | Judging the credibility, relevance and limits of information before relying on it. | - | PRO-2.2 |
| `ethics` Engineering ethics | Reasoned ethical choices informed by professional codes of conduct and the impact of robots on people. | - | PRO-1.1, PRO-1.2 |
| `field-trials` Field trials | Planned, time-boxed operation of a robot in its real environment to gather evidence about performance. | - | OPS-1.1 |
| `functional-safety` Functional safety | Assurance that safety functions perform correctly in response to inputs and failures, as framed by standards such as IEC 61508. | hazard-analysis | SYS-4.1, PRO-3.2 |
| `hardware-in-the-loop` Hardware-in-the-loop testing | Testing software against real hardware components in a controlled loop with simulated parts. | - | SIM-2.3 |
| `hazard-analysis` Hazard analysis | Systematic identification of hazards, their causes and consequences, and the risk controls that address them. | - | SYS-4.1 |
| `inclusive-design` Inclusive design | Designing systems and processes so that they work for people of different abilities, backgrounds and circumstances, and do not disadvantage any group. | - | PRO-1.3 |
| `interfaces` Interfaces and contracts | Explicit definitions of what components exchange, including data types, timing and quality-of-service guarantees. | architecture | SYS-2.1, SWE-4.1 |
| `localisation` Localisation | Estimating a robot's pose relative to a map or reference frame. | state-estimation | EST-1.1 |
| `middleware` Robotics middleware | Software layer for communication, discovery and composition of distributed robot components. | architecture | SYS-2.1 |
| `navigation` Navigation | Combining localisation, planning and control so a mobile robot reaches goals in its environment. | - | PLAN-1.1 |
| `observability` Observability and debugging | Logging, diagnostics and recorded data that let engineers understand and debug a running distributed system. | - | SWE-4.1, OPS-1.1 |
| `operational-context` Operational context | The environment, users, conditions and duration in which a robot is expected to operate. | - | SYS-1.1 |
| `path-planning` Path planning | Computing collision-free paths from a start to a goal under constraints. | - | PLAN-1.1 |
| `physics-simulation` Physics simulation | Numerical simulation of robot dynamics, contact and environments for development and testing. | - | SIM-1.1, SIM-2.3 |
| `professional-development` Professional development | Reflecting on one's own competence and planning and recording learning throughout a career. | - | PRO-2.3 |
| `project-management` Project management | Planning, resourcing, tracking and adapting work to deliver an outcome within time, cost and quality constraints. | - | PRO-3.1 |
| `quality-management` Quality management | Systematic processes that make an organisation's output meet requirements and improve over time. | - | PRO-3.3 |
| `regression-testing` Regression testing | Re-running tests, including on recorded data, to show that changes have not broken existing behaviour. | testing | SWE-3.2 |
| `regulation-and-standards` Regulation, standards and intellectual property | The legal requirements, standards and rights in ideas and software that constrain how a product is designed, sold and used. | - | PRO-3.2 |
| `reliability-metrics` Reliability metrics | Quantities such as mean distance or time between interventions that characterise how dependably a robot operates. | - | OPS-1.1, PRO-3.3 |
| `reproducible-environments` Reproducible environments | Environments, such as containers, that give every developer and machine the same tools and dependencies. | - | SWE-2.1 |
| `requirements` Requirements | Statements of what a system must do and the constraints it must meet, traceable to stakeholder needs. | - | SYS-1.1, HW-1.1, PRO-1.3 |
| `security-by-design` Security by design | Treating threats to confidentiality, integrity and availability as design requirements, including for physical systems. | - | SYS-4.1 |
| `sensor-models` Sensor models | Simulated sensors and their noise and failure characteristics, and the limits of those models. | physics-simulation | SIM-1.1 |
| `sim-to-real` Sim-to-real transfer | Moving behaviour from simulation to hardware and explaining the differences that appear. | - | SIM-2.3 |
| `specification` Specification-first development | Writing precise task specifications, constraints and acceptance tests before code is produced, by a person or an AI assistant. | - | AIE-1.1 |
| `state-estimation` State estimation | Inferring a robot's state from noisy sensor data and motion models. | - | EST-1.1 |
| `sustainability` Sustainability | Reducing the environmental and societal harm of a system across its lifecycle, from materials and energy to end of life. | - | PRO-1.2 |
| `technical-communication` Technical communication | Conveying technical work, results and limitations accurately to an audience, in the form that audience needs. | - | PRO-2.1 |
| `testing` Software testing | Checking that software behaves as intended at unit, integration and system level. | - | SWE-3.2 |
| `transforms` Coordinate frames and transforms | Representing poses in different frames and converting between them with rigid-body transforms. | - | KIN-1.1 |
| `verification` Verification of generated work | Gathering evidence that code or designs, especially AI-generated ones, are correct, including review and testing. | testing | AIE-1.3, PRO-2.2 |
| `version-control` Version control | Recording, branching and merging changes to code and configuration so that work is traceable and reversible. | - | SWE-1.1 |
