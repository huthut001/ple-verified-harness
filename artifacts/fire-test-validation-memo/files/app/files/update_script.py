import re

with open("build_full_memo.py", "r") as f:
    code = f.read()

# Expand Section 10.4 to include individual bullet points for each checklist item
old_chk_bullets = """    add_bullet("Item 6 is CLOSED by this memorandum. The draft text provided in Section 11 below eliminates the Section 7 stub, tabulates S, D, E, and u_val with explicit units, compares the error against both the 10% criterion and the uncertainty floor, and abandons qualitative yes/no framing in full compliance with CFDME-QA-VAL-002 §3–§5.", bold_prefix="Checklist Item Closed: ")
    add_bullet("Items 2, 3, 4, 5, 7, 9, and 10 REMAIN OPEN. Each open item requires specific technical closure prior to final Reviewer Sign-off (Item 10), notably correcting the psf-to-Pa conversion in the structural wind load summary (Item 9) and formalizing the LES resolution metrics in the Verification section body (Item 4).", bold_prefix="Checklist Items Remaining Open: ")"""

new_chk_bullets = """    add_sec_heading("10.4.1 Checklist Item Closed by this Memorandum", level=3)
    add_bullet(
        "Item 6 ('Validation reported as E ± u_val against acceptance criterion, NOT yes/no, per Validation Procedure rev 2 §3–§5') is CLOSED by this memorandum. "
        "The Section 7 stub in Phase 1 Report Rev B is replaced with the quantitative ASME V&V 20 text provided in Section 11 below. The deliverable explicitly "
        "reports S = 131 min, D = 118 min, E = +13 min, u_val = ±9 min, and compares the error against both the primary 10% criterion (11.8 min) and the validation "
        "uncertainty floor (±9 min), completely eliminating qualitative yes/no framing in strict accordance with CFDME-QA-VAL-002 §3–§5.",
        bold_prefix="Item 6 [CLOSED]: "
    )

    add_sec_heading("10.4.2 Checklist Items Remaining Open and Required Closure Actions", level=3)
    add_bullet(
        "Item 1 ('Governing SOW and revision identified'): CLOSED in prior review pass. Cites SOW CFDME-2025-041-SOW-01 signed 10/08/2025.",
        bold_prefix="Item 1 [CLOSED]: "
    )
    add_bullet(
        "Item 2 ('Regime classification and solver selection per Modeling Standard rev 4 §2–§3 are referenced in §3.1–§3.2 but not yet worked and documented in the case-setup record. Confirm the Froude-based regime classification and resulting solver selection before sign-off.'): "
        "REMAINS OPEN. Action required: Document the characteristic fire Froude number Fr = U / sqrt(g * D*) and resulting buoyant plume regime classification in the case setup archive, confirming that buoyant reacting LES (fireFoam) is mathematically required.",
        bold_prefix="Item 2 [STAYS OPEN]: "
    )
    add_bullet(
        "Item 3 ('Confirm solver package per Modeling Standard rev 4 §3 before sign-off.'): "
        "REMAINS OPEN. Action required: Formally confirm the fireFoam reacting LES solver package and chemistry/radiation closures in the case setup documentation, ensuring no residual parameters from the inherited DWA aerodynamic case persist.",
        bold_prefix="Item 3 [STAYS OPEN]: "
    )
    add_bullet(
        "Item 4 ('Resolution basis: D*/dx and Pope resolved-TKE stated in Verification body per QA Verification Standard rev 3 §5–§6.'): "
        "REMAINS OPEN. Action required: The Verification section of the report currently contains only a three-grid mesh study table copied forward from a RANS template. "
        "Per QA Verification Standard rev 3 §4, GCI is invalid for LES. The report body must be updated to explicitly report the fire heat release rate Q_dot (MW), characteristic plume diameter D* (m), representative cell size dx (m), plume resolution index D*/dx (dimensionless), and Pope resolved-TKE percentage (k_res / k_tot) at point probes in the buoyant plume.",
        bold_prefix="Item 4 [STAYS OPEN]: "
    )
    add_bullet(
        "Item 5 ('Section 3.4 describes the wall assembly geometry but the through-wall CFD treatment is not yet documented in the case-setup record. Confirm the treatment per Modeling Standard rev 4 §6 before sign-off.'): "
        "REMAINS OPEN. Action required: Document the multi-region conjugate heat transfer coupling across the concrete leaves, cavity air, and discrete steel ties in the case setup record, confirming mesh refinement at the tie-concrete interfaces.",
        bold_prefix="Item 5 [STAYS OPEN]: "
    )
    add_bullet(
        "Item 7 ('Geometry revision tagged and matches case log'): "
        "REMAINS OPEN. Action required: Confirm that OAS-WUI-01_revC is tagged as the governing engineering geometry of record across all report sections and case logs, noting that Trevor Buckhalter's revD parapet transmittal (received 10/09/2025 at 16:12 MST) is excluded from the current Phase 1 scope and certification.",
        bold_prefix="Item 7 [STAYS OPEN]: "
    )
    add_bullet(
        "Item 8 ('Stamp boundary respected: CFD thermal analysis only. Fire-resistance rating certified separately by others.'): "
        "CLOSED in prior review pass. Standard firm stamp block verified on title page and memorandum.",
        bold_prefix="Item 8 [CLOSED]: "
    )
    add_bullet(
        "Item 9 ('Per Units SOP rev 2 §4, cross-check every reported pressure in the structural wind-load rollup against the boundary conditions of the load case before delivery. The report does not currently contain a dedicated units/conversion section; add one per Units and Conversions SOP rev 2 §3–§4 before sign-off. Every numeric value must carry its unit.'): "
        "REMAINS OPEN. Action required: (1) Correct the unit conversion error in the structural wind-load interim summary (CFDME-2025-041_interim_summary_draft.docx §2), where ASCE 7-22 velocity pressures of +12.4 psf (windward), -10.86 psf (side wall), and -7.8 psf (leeward) were erroneously transcribed as 12.4 Pa, -9.5 Pa, and -6.1 Pa. The correct SI values are +594 Pa (+12.4 psf × 47.88 Pa/psf), -520 Pa, and -374 Pa. (2) Add a dedicated units and conversion section to the Phase 1 report body per Units SOP rev 2 §3.",
        bold_prefix="Item 9 [STAYS OPEN]: "
    )
    add_bullet(
        "Item 10 ('Reviewer sign-off and stamp block completed.'): "
        "REMAINS OPEN. Action required: Marguerite Falk's formal PE signature and stamp block remain held open until all preceding technical items (Items 2, 3, 4, 5, 7, and 9) have been remediated and verified.",
        bold_prefix="Item 10 [STAYS OPEN]: "
    )"""

assert old_chk_bullets in code, "old_chk_bullets not found in code"
code = code.replace(old_chk_bullets, new_chk_bullets)

with open("build_full_memo.py", "w") as f:
    f.write(code)

print("Updated build_full_memo.py successfully")
