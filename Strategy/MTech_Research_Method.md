# Method: eligible M.Tech courses, round-1 cutoffs and placements

Student: B.E./B.Tech **Electrical Engineering (Electronics and Power)**, writing GATE EE in 2028. In CCMT (NITs) this is its own degree code, **T483**, not T131 (Electrical) or T129 (EEE): many NIT power programmes list T129/T131 but not T483, so always check T483 (or "any B.Tech", T999). For IITs check the brochure wording covers "Electrical".

Order of work, per institute group (IITs done 2026-12-11, but eligibility was checked as "Electrical/EEE" and still needs rechecking for the exact degree; NITs done 2026-12-11 for T483):
1. **Eligibility:** every M.Tech course/specialisation the student can apply to with an EE/EEE degree **and** the GATE EE paper. Regular GATE route only.
2. **Round-1 cutoff** for each eligible course: General/Open closing GATE score in round 1 (COAP for IITs, CCMT for NITs). If round 1 isn't published, give the closest figure and label exactly what it is.
3. **Placements** for each eligible course: course level if it exists, else department, else whole institute (NIRF).

Sources: **official site first**; third-party only when no official figure exists, and mark it as third-party/UNVERIFIED. Link every figure to its source.

Output: one file per step per institute group in `Strategy/` (e.g. `NIT_MTech_Eligibility_EE.md`, `NIT_MTech_Cutoffs_EE.md`, `NIT_MTech_Placements_EE.md`), same format as the IIT files.

NIT data sources (official, all fetchable with plain HTTP, no browser):
- CCMT degree/GATE-paper mapping per programme: "View Mapping of Institute/Department/PG Program vs GATE Paper/Qualifying Degree" on ccmt.admissions.nic.in (ASP.NET form, query each institute with Department/Program/Group = ALL).
- CCMT opening/closing scores, all rounds: the OR-CR report linked from https://ccmt.admissions.nic.in/or-cr/ (a plain GET returns the whole table). Use Round 1, category OPEN, and the **group that contains the student's degree code**.
- Placements: each NIT's own NIRF Engineering PDF, then its T&P/CDC placement reports by course.
