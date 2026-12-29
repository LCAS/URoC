# Bounding learned policies and foundation models within the URoC Body of Knowledge

**Authors:** Junhao Chen (SIGS, Tsinghua University)
**Perspective:** student or graduate
**Date:** 2026-12-30

## What graduates need that they currently lack

Undergraduate robotics and Artificial Intelligence (AI) programmes increasingly train students to fit supervised perception models, train Reinforcement Learning (RL) controllers in physics simulators, or prompt Vision-Language-Action (VLA) and Large Language Model (LLM) planners.
What graduates routinely lack is the systems-engineering discipline needed to bound, verify and safely integrate a learned component inside a physical robot.

Two distinct uses of AI in robotics are frequently conflated in curricula:

1. **Development-time AI assistants** that draft, refactor or test code under human supervision. The UK Robotics Curriculum (URoC) already captures this well in the AI-assisted engineering Knowledge Area (`AIE-1.1` and `AIE-1.3`) and in `PRO-1.1`.
2. **Runtime learned components** embedded inside perception, state estimation, planning or control loops, whose outputs directly influence physical motion. These belong in the Learning for robotics Knowledge Area (`LRN`), which currently has no items in the draft Body of Knowledge (BoK).

In practice, graduates who excel at offline benchmark accuracy struggle when a learned module meets real hardware.
Common gaps include:

- **Unspecified operational envelopes:** deploying perception or control models without explicit assumptions about lighting, contact dynamics, payload mass, camera intrinsics or sensor latency, and without measuring performance under out-of-distribution (OOD) shift.
- **Unbounded runtime behaviour:** connecting neural outputs directly to actuators or planners without deterministic safety monitors, kinematic or dynamic limits, watchdog timeouts or classical fallback controllers.
- **Simulation-to-reality (sim-to-real) blind spots:** tuning RL policies until they exploit simulator contact artefacts, then failing to diagnose why transfer breaks on physical hardware or how to structure repeatable regression tests across recorded sensor bags.
- **Fragile evaluation habits:** reporting a single mean episode success rate rather than tracking tail failure modes, intervention rates, compute latency and reproducibility across model versions and seeds.

## What the Body of Knowledge should include or change

Populating `bok/LRN/items/` offers an opportunity to keep the BoK tool-independent while addressing one of the fastest-changing parts of robotic systems engineering.
Because `LRN` is scoped as Core introduction with Extended depth (`bok/LRN/README.md`), the Core tier should emphasise engineering boundaries and system integration rather than rapidly shifting model architectures.

Specifically, I propose four concrete changes:

1. **State the boundary between `AIE` and `LRN` explicitly in `scope/scope.md` and `bok/LRN/README.md`.**
   `AIE` covers AI tools used to build and verify robot software (`AIE-1.1`, `AIE-1.3`); `LRN` covers learned components that execute as part of the robotic system at runtime.
   Making this boundary explicit prevents programmes from treating an AI-assisted coding project as coverage of `LRN`, or treating a deep-learning module as coverage of `AIE`.

2. **Add two lean Core items to `LRN` centred on limits, evaluation and safe integration:**
   - **Proposed `LRN-1.1` (Core): Evaluating learned components against operational limits.**
     The graduate can define the operational envelope of a learned perception or control component, evaluate its failure modes under distribution shift using recorded and live data, and justify when a classical or model-based alternative is preferable.
     This item should depend on `SYS-1.1` and `SWE-3.2` (regression testing on recorded sensor data) and connect to `PRO-2.2` (critical evaluation of technical sources).
   - **Proposed `LRN-1.2` (Core): Safe integration and runtime monitoring of learned components.**
     The graduate can integrate a learned component behind explicit interfaces and timing budgets, enclose it with deterministic safety monitors or fallback behaviour, and record its failure modes in a hazard log.
     This item should depend on `SYS-2.1` and `SYS-4.1`, and connect to `PRO-3.2` (regulation, standards and intellectual property, including dataset and model-weight provenance).

3. **Place policy training and foundation-model deployment in Extended `LRN` items coupled to `SIM` and `OPS`:**
   - **Proposed `LRN-2.1` (Extended): Sim-to-real transfer for learned policies.**
     Requires `SIM-1.1` and `SIM-2.3`. Focuses on identifying simulator-exploiting policies, assessing domain-randomisation trade-offs, and validating learned controllers on shared teaching hardware with documented gap analyses.
   - **Proposed `LRN-2.2` (Extended): Bounding foundation and vision-language-action models in robotic systems.**
     Requires `LRN-1.2` and connects to `OPS-1.1`. Focuses on latency, non-determinism, grounding errors, verification limits and incident reporting when pretrained multimodal models guide task planning or manipulation.

4. **Extend `bok/concepts.yaml` with tool-independent safety and learning concepts.**
   Adding concepts such as `distribution-shift`, `runtime-monitoring` and `safety-envelopes` (linked as narrower than `hazard-analysis` or `functional-safety`) preserves URoC's "outcomes, not tools" principle.
   Specific frameworks (such as PyTorch, ONNX Runtime or Robot Operating System 2 (ROS 2) nodes) remain in `reference_implementation`, keeping the BoK durable across model churn.
   This also informs the open scoping question in `scope/scope.md` on whether safe and secure physical systems should become a dedicated Knowledge Area: whichever structure is chosen, non-deterministic learned components and third-party model weights need explicit representation alongside classical software hazards in `SYS-4.1`.

## Evidence

- **Industry and service-robotics engineering practice:** García et al. (2020) surveyed 156 robotics practitioners and interviewed 18 experts, finding that integration, testing, robustness under environmental variation and lack of standardised engineering practices are primary bottlenecks in real-world robotics software development.
- **Testing and component-integration challenges:** Afzal et al. (2020) interviewed robotics practitioners and identified real-world environmental complexity, component integration and gaps in testing practices and standards as recurring barriers to systematic verification, reinforcing the link between `LRN`, `SIM-2.3`, `SWE-3.2` and `OPS-1.1`.
- **Sim-to-real transfer in reinforcement learning:** Zhao et al. (2020) documented systematic reality gaps in contact dynamics, actuation delays and sensor noise that cause policies trained in simulation to degrade sharply on physical robots without structured transfer validation.
- **Safe learning and runtime assurance:** Brunke et al. (2022) reviewed learning-based control and safe reinforcement learning, highlighting the gap between empirical reward optimisation and formal safety guarantees and showing why safety filters, shielding and constraint-aware wrappers are essential for physical deployment.
- **Production middleware architecture:** Macenski et al. (2022) described how real-time constraints, lifecycle management and explicit quality-of-service contracts in ROS 2 underpin industrial robot architectures, motivating explicit interface and latency budgets for learned modules (`SYS-2.1`, `LRN-1.2`).
- **Foundation models in robotics:** Firoozi et al. (2025) surveyed multimodal and VLA foundation models in robotics and identified real-time latency, hallucinated or ungrounded plans, OOD generalisation limits, safety verification and evaluation reproducibility as open barriers to physical deployment.

### References

- Afzal, A., Le Goues, C., Hilton, M., & Timperley, C. S. (2020). A Study on Challenges of Testing Robotic Systems. *2020 IEEE 13th International Conference on Software Testing, Validation and Verification (ICST)*, 96–107. doi:10.1109/ICST46399.2020.00020
- Brunke, L., Greeff, M., Hall, A. W., Yuan, Z., Zhou, S., Panerati, J., & Schoellig, A. P. (2022). Safe Learning in Robotics: From Learning-Based Control to Safe Reinforcement Learning. *Annual Review of Control, Robotics, and Autonomous Systems*, 5(1), 411–444. [https://doi.org/10.1146/annurev-control-042920-020211](https://doi.org/10.1146/annurev-control-042920-020211)
- Firoozi, R., Tucker, J., Tian, S., Majumdar, A., Sun, J., Liu, W., Zhu, Y., Song, S., Kapoor, A., Hausman, K., Ichter, B., Driess, D., Wu, J., Lu, C., & Schwager, M. (2025). Foundation models in robotics: Applications, challenges, and the future. *The International Journal of Robotics Research*, 44(5), 701–739. [https://doi.org/10.1177/02783649241281508](https://doi.org/10.1177/02783649241281508)
- García, S., Strüber, D., Brugali, D., Berger, T., & Pelliccione, P. (2020). Robotics software engineering: a perspective from the service robotics domain. *Proceedings of the 28th ACM Joint Meeting on European Software Engineering Conference and Symposium on the Foundations of Software Engineering*, 593–604. [https://doi.org/10.1145/3368089.3409743](https://doi.org/10.1145/3368089.3409743)
- Macenski, S., Foote, T., Gerkey, B., Lalancette, C., & Woodall, W. (2022). Robot Operating System 2: Design, architecture, and uses in the wild. *Science Robotics*, 7(66). [https://doi.org/10.1126/scirobotics.abm6074](https://doi.org/10.1126/scirobotics.abm6074)
- Zhao, W., Queralta, J. P., & Westerlund, T. (2020). Sim-to-Real Transfer in Deep Reinforcement Learning for Robotics: a Survey. *2020 IEEE Symposium Series on Computational Intelligence (SSCI)*, 737–744. doi:10.1109/SSCI47803.2020.9308468
