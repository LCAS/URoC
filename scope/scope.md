# URoC scope (draft for v0.1)

## Purpose

URoC is an open, versioned reference curriculum for undergraduate robotic systems education in the UK. It is a shared reference point that programmes adopt voluntarily and map to the accreditation they already hold. It is not a national syllabus. UK universities set their own curricula, and the QAA states that its benchmark statements are deliberately not a national curriculum.

## In scope

- Undergraduate programmes (BEng, MEng, BSc and integrated master's) that educate robotic systems engineers. These range from mechatronics through robotics engineering and computing-based degrees to the newer robotics and AI degrees.
- Degree apprenticeships at Level 6, through alignment with the ST1317 standard. One BoK should serve both routes.

## Out of scope (for now)

- Postgraduate taught programmes, school curricula and short courses
- Prescribing modules, credit sizes, teaching methods or specific tools

## Structure

- **Five industry-gap Knowledge Areas:** SYS, SWE, AIE, SIM and OPS.
- **A lean classical core:** MATH, KIN, CTRL, PER, EST, PLAN, LRN, HW, MAN and HRI.
- **Professional practice (PRO),** threaded through everything.

Tiers are Core and Extended. See `bok/README.md`.

## Decisions so far

1. **Outcomes, not tools.** Items are written around concepts (`bok/concepts.yaml`). ROS 2 and other tools appear only as `reference_implementation`, which is reviewed each release, so the BoK survives tool churn (2026 workshop).
2. **Map, don't mandate.** Recognition is earned through mappings and crosswalks, in four stages: self-declared, community-recognised, professional body guidance, certified.
3. **Artefacts first.** The BoK, the mappings and open labs are shipped together, and labs are developed alongside items.
4. **Yearly releases,** reviewed in public and released at ROSCon UK.

## Open questions

- Should safe and secure physical systems be a separate Knowledge Area, or a stronger SYS and PRO? (2026 workshop; currently carried by SYS-4.1)
- Which body should anchor stages 3 and 4: IET, UK-RAS, or a joint arrangement?
- Can one BoK serve both engineering and computing programmes through a shared Core and pathways?
- Which low-cost robots should be shared reference platforms?
