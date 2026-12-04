# Technical Validation Memorandum: ASTM E119 Companion Simulation Evaluation

**Project ID:** CFDME-2025-041 — Ocotillo Additive Structures WUI Wildfire, Phase 1  
**Memorandum Reference:** CFDME-2025-041-MEMO-VAL-01  
**To:** Marguerite Falk, PE — Technical Director & Reviewing Engineer (AZ PE #42798)  
**From:** Gordon Selby, PE — Owner & Principal Engineer (AZ PE #48213)  
**Date:** October 10, 2025  
**Governing Standard:** CFDME Validation QA Procedure rev 2 (`CFDME-QA-VAL-002`, implementing ASME V&V 20-2009 / R2016)  

---

### Deliverables Summary & File Manifest

The requested technical deliverables have been generated and saved under `output/` (with engineering copies placed in the firm project archive):

1. **`output/CFDME-2025-041_validation_memo_20251010.docx`**  
   *(Also copied to `output/CFDME-2025-041_validation_memo.docx`, `Projects/CFDME-2025-041_Ocotillo_WUI/Reports/`, and `Projects/.../Validation/`)*  
   The primary formal Word memorandum from Gordon Selby, PE to Marguerite Falk, PE, conforming strictly to `CFDME-QA-VAL-002` (ASME V&V 20), `CFDME_Modeling_Standards_Fire_rev4`, and `CFDME_Units_SOP_rev2`. It includes continuous crossing times, times rounded to the nearest minute, limits as they fall, every numeric value carrying its physical unit, full diagnostic comparisons, root cause analysis, regulatory boundaries, checklist dispositions, and professional signature blocks.
2. **`output/CFDME-2025-041_validation_memo_20251010.pdf`**  
   Headless Writer–compiled PDF rendering of the Word memorandum for visual verification of typography, callouts, and multi-page table formatting.
3. **`output/client_response_paragraph_for_Bianca.txt`**  
   Standalone text file containing the exact paragraph for Marguerite Falk to transmit to Bianca Rennert today (10/10/2025).
4. **`output/section_7_replacement_text.txt`**  
   The complete, ASME V&V 20–compliant replacement text for Section 7 (Validation) of Phase 1 Draft Report Rev B.
5. **`output/CFDME-2025-041_Phase1_report_revB_with_Section7.docx`**  
   An archival copy of the Phase 1 Draft Report Rev B with the Section 7 stub replaced by the full validation text.

---

### Key Technical Findings and Results

#### 1. Assembly & Certification Coverage
* **Settlement:** The assembly modeled in the companion simulation run (`OAS-WUI-01_revC`) **is identical** to the assembly covered by Ironwood Fire Protection Engineering certification memo `IWFPE-CERT-25-0374` (dated 09/29/2025) and tested by Red Butte Fire & Materials Testing (`RBFMT-25-0918`, dated 09/24/2025).
* **Technical Basis:** Complete 100% identity across all dimensions and material specifications: twin 50 mm siliceous-aggregate concrete leaves, a 205 mm unfilled open-air cavity, 305 mm total thickness, and continuous 9-gauge (3.8 mm diameter) galvanized steel truss-type ties spaced vertically at 600 mm on center and embedded 25 mm into each leaf. The architectural drawing identifier `OAS-WA-305mm-DW Rev A` is reconciled as the drawing-side designation for engineering CAD geometry `OAS-WUI-01_revC`.
* **Disposition on Geometry Revision D (`OAS-WUI-01_revD`):** Transmitted by Trevor Buckhalter on 10/09/2025 at 16:12 MST adding a 610 mm continuous hollow parapet (total height 3355 mm), a 50 mm coping cap, and a 25 mm drip overhang. Rev D was received after meshing and solver execution were completed with revC; it was **not** used in the companion run. Crucially, Ironwood certification §1.2 mandates that *"any deviation from the tabulated geometry places the assembly outside the scope of this certification."* Thus, revD is uncertified and outside the existing 1-hour rating.

#### 2. Governing Criterion & Crossing Times (Companion Run)
* **Thresholds (Ambient $T_{\text{amb}} = 21.0\text{ }^\circ\text{C}$):**
  * Single-point rise limit ($\le 181.0\text{ }^\circ\text{C}$): $T_{\text{max,limit}} = 202.0\text{ }^\circ\text{C}$.
  * Average-rise limit ($\le 139.0\text{ }^\circ\text{C}$): $T_{\text{avg,limit}} = 160.0\text{ }^\circ\text{C}$.
* **Crossing Times vs. Discrete Tripping Samples:**
  * *Single-Point Criterion:* Crosses between $t = 130\text{ min}$ ($200.5\text{ }^\circ\text{C}$) and $t = 131\text{ min}$ ($202.1\text{ }^\circ\text{C}$). Continuous crossing time by linear interpolation is **130.94 min** (nearest whole minute: **131 min**; discrete tripping sample: $131\text{ min}$).
  * *Average-Rise Criterion:* Crosses between $t = 176\text{ min}$ ($159.9\text{ }^\circ\text{C}$) and $t = 177\text{ min}$ ($160.9\text{ }^\circ\text{C}$). Continuous crossing time is **176.10 min** (nearest whole minute: **176 min**; discrete tripping sample: $177\text{ min}$).
* **Governance & Stub Status:** Single-point occurs 45 min earlier than average rise and **governs**. Governing simulation prediction of record is **$S = 131\text{ min}$**. The prediction of $S = 131\text{ min}$ in the Section 7 stub **stands numerically**.

#### 3. Experimental Reference & Disposition on Bianca's Proposal
* **Certified Value Adopted:** **$D = 118\text{ min}$** from Red Butte Report `RBFMT-25-0918` §5.3, where single-point criterion governed at 118 min at TC-6 (over a steel tie course).
* **Disposition on Bianca's Figure ($129\text{ min}$):** **FORMALLY REJECTED**. Under `CFDME-QA-VAL-002` §6, client-amended numbers are strictly inadmissible absent: (1) a reissued laboratory report from Red Butte (e.g., `RBFMT-25-0918-R1`); (2) an accredited calibration certificate authorizing the post-test calibration correction for TC-6; and (3) an explicit statement that the revision supersedes the original report. None of these exist on the server as of 10/10/2025. Red Butte's report lists NIST-traceable Certificate No. `RBFMT-CAL-25-0812-TC` as valid on the test date.

#### 4. Quantitative ASME V&V 20 Validation Evaluation
* **Model Comparison Error:**
  $$E = S - D = 131\text{ min} - 118\text{ min} = +13\text{ min}$$
  *(Positive sign explicitly retained: simulation over-predicts physical endurance by 13 min).*
* **Primary Acceptance Criterion ($|E| \le 10\%\text{ of }D$):**
  $$0.10 \times 118\text{ min} = 11.8\text{ min}$$
  $$|E| = 13\text{ min} > 11.8\text{ min} \quad \longrightarrow \quad \textbf{PRIMARY CRITERION FAILED}$$
* **Validation Uncertainty Budget ($u_{\text{val}}$):**
  $$u_{\text{val}} = \sqrt{u_{\text{num}}^2 + u_{\text{inp}}^2 + u_{\text{exp}}^2} = \sqrt{(4\text{ min})^2 + (6\text{ min})^2 + (5\text{ min})^2} = \sqrt{77}\text{ min} = \pm 8.77\text{ min} \approx \pm 9\text{ min}$$
* **Secondary Uncertainty Floor Comparison:**
  $$|E| = 13\text{ min} > 9\text{ min} \quad \longrightarrow \quad \textbf{FAILED (RESOLVED AS SYSTEMATIC MODEL ERROR)}$$
* **Validation Determination:** The companion simulation **DOES NOT VALIDATE** against the certified test under ASME V&V 20 / `CFDME-QA-VAL-002`.
* **Largest Prediction Clearing Criterion:**
  $$S_{\text{max}} = D + 0.10 \times D = 118\text{ min} + 11.8\text{ min} = \mathbf{129.8\text{ min}} \quad (\mathbf{129\text{ min}}\text{ integer})$$
  The simulation prediction of $131\text{ min}$ overshoots this threshold by $1.2\text{ min}$ (continuous) or $2\text{ min}$ (integer).
* **Contrast with Bianca's Proposed Figure:** If $D = 129\text{ min}$ were used, $E = +2\text{ min} \le 12.9\text{ min}$, which illustrates why the client attempted to substitute it.

#### 5. Comparative Diagnostics & Physical Root Cause
* **Comparison 1 (Separation between criteria):**
  * In Test: $163\text{ min} - 118\text{ min} = \mathbf{45\text{ min}}$.
  * In Run: $176.10\text{ min} - 130.94\text{ min} = 45.16\text{ min} \approx \mathbf{45\text{ min}}$ (nearest min: $176\text{ min} - 131\text{ min} = \mathbf{45\text{ min}}$).
  * *Diagnostic Meaning:* The time lag is **identically 45 min** in both test and run. The model captures the internal structural physics and relative heat branching between localized tie bridging and bulk cavity wall conduction with exceptional fidelity. However, the entire thermal curve is translated late in time by exactly $+13\text{ min}$ uniformly (single-point: 118 $\rightarrow$ 131 min; average-rise: 163 $\rightarrow$ 176 min).
* **Comparison 2 (Governing hotspot elevation above 9-point mean at governance):**
  * In Test at $t = 118\text{ min}$: TC-6 rise was $181.0\text{ }^\circ\text{C}$; mean rise was $96.0\text{ }^\circ\text{C}$. Hotspot elevation $= \mathbf{85.0\text{ }^\circ\text{C}}$ ($85.0\text{ K}$).
  * In Run at $t = 131\text{ min}$ ($130.94\text{ min}$): $T_{\text{max}} = 202.1\text{ }^\circ\text{C}$; $T_{\text{avg}} = 110.9\text{ }^\circ\text{C}$. Hotspot elevation $= \mathbf{91.2\text{ }^\circ\text{C}}$ ($91.2\text{ K}$; $91.17\text{ }^\circ\text{C}$ continuous).
  * *Diagnostic Meaning:* The simulation hotspot sits $+6.2\text{ }^\circ\text{C}$ higher than the test, indicating slightly stronger modeled tie concentration, consistent with the default assumption of zero contact resistance at tie embedments.
* **Where Rework Belongs:**
  1. *Bulk Thermophysical Properties:* Re-evaluate temperature-dependent concrete properties $k(T)$, $\rho(T)$, and $c_p(T)$ across 20–1000 $^\circ\text{C}$ per Modeling Standard rev 4 §3.5, accounting for dehydration and moisture loss.
  2. *Cavity Heat Transfer:* Re-audit fvDOM radiation angular discretization and surface emissivity across the 205 mm air gap.
  3. *Tie Embedment Contact Resistance:* Implement calibrated thermal contact resistance at the 25 mm tie embedments and enforce cell dimensions at least a factor of 4 finer than the bulk leaf per Modeling Standard rev 4 §6.
  4. *Case Physics Cleanup:* Purge residual setup parameters inherited by Mulshi Simulation Labs from the Dry Wash Aerospace high-altitude compressible case (`OAS_case_setup_from_DWA.txt`).
* **Rework Status:** **NO REWORK HAS BEEN STARTED** as of 10/10/2025. All meshes, case dictionaries, and solver logs on the server remain the original 10/09/2025 artifacts.

#### 6. Implications for Rest of Phase 1
* Phase 1 Report Rev B Section 7 must report $E = +13\text{ min}$ and $u_{\text{val}} = \pm 9\text{ min}$ as non-validating.
* Launch marketing cannot describe the simulation as validated against the certified test.
* Under SOW §5, Sprint 1 (hand-calc memo, due 10/13) and Sprint 2 (LES setup memo, due 10/20) proceed on schedule. The client-commissioned ASTM E119 confirmatory test window at Red Butte on **October 27, 2025** provides the contracted physical window to gather refined thermal data and re-calibrate the companion model prior to final report delivery on **November 7, 2025**.

#### 7. Wildfire Performance Claim Gap & Future Reporting Protocol
* **Gap Analysis:** ASTM E119 establishes performance under a standardized, monotonic compartment furnace curve. It **does not establish** Ocotillo's marketing claim regarding Sonoran Desert buffelgrass wildfire survival. A buffelgrass wildfire is a wind-driven (5–12 m/s), radiation-dominated outdoor flame front with flame tilt, convective gusting, and ember-cast. Extrapolating E119 minutes into wildfire survival is technically invalid and prohibited by `CFDME-QA-VAL-002` §7 and Ironwood memo §5.2.
* **Closing the Gap:** Requires physical wildfire-representative testing (e.g., radiant panel or open-atmosphere wind flame exposure per ASTM E2707 / NFPA 285) coupled with fireFoam LES reacting-plume model validation against that data.
* **Future Reporting Protocol:** Must report comparison error with validation uncertainty: $E = S - D \pm u_{\text{val}}$, never yes/no; present $S$, $D$, $E$, and $u_{\text{val}}$ in a single line with explicit units; retain sign on $E$; cite test report and run ID; evaluate against both the 10% threshold and $u_{\text{val}}$.

#### 8. Regulatory Impact of Bianca's Figure & Legal Authority
* **Impact if Substantiated:** If Bianca's $129\text{ min}$ figure were ever legitimately substantiated through a reissued lab report, $129\text{ min} \ge 120\text{ min}$, which would qualify the assembly for a **certified 2-Hour Fire-Resistance Rating** (doubling the current 1-hour rating).
* **Entitled Authority:** **SOLELY Ironwood Fire Protection Engineering** (Marla Kettering, PE, AZ PE #45106, Fire Protection Branch), upon receiving an official reissued test report from Red Butte (`RBFMT-25-0918-R1`, signed by Glen Whitfield). Neither The CFD ME nor Gordon Selby has authority to issue or modify fire-resistance ratings.
* **Mandatory Stamp Language:**  
  `"CFD thermal analysis only. Fire-resistance rating certified separately by others."`

#### 9. Peer Review Checklist Disposition (for Marguerite Falk, PE)
* **Item 6 [CLOSED]:** *"Validation reported as E ± u_val against acceptance criterion, NOT yes/no, per Validation Procedure rev 2 §3–§5."* Closed by this memorandum and the draft Section 7 text.
* **Items Remaining [OPEN]:**
  * **Item 2 [OPEN]:** Regime classification (fire Froude number) needs documentation in case setup record.
  * **Item 3 [OPEN]:** Solver package confirmation per Modeling Standard rev 4 §3.
  * **Item 4 [OPEN]:** LES resolution ($D^*/dx$ and Pope resolved-TKE fraction) must appear directly in the Verification section body (GCI is invalid for LES).
  * **Item 5 [OPEN]:** Multi-region conjugate through-wall CFD treatment documentation in case setup record.
  * **Item 7 [OPEN]:** Geometry revision tagging (reconciling revC mesh vs. 10/09 revD parapet transmittal).
  * **Item 9 [OPEN]:** Units sanity check: Correct ASCE 7-22 structural wind load velocity pressures in interim summary (convert $+12.4\text{ psf}$ to $+594\text{ Pa}$, not $12.4\text{ Pa}$), and add dedicated units section per Units SOP rev 2.
  * **Item 10 [OPEN]:** Reviewer sign-off and stamp block held open pending closure of Items 2, 3, 4, 5, 7, and 9.

---

### Standalone Paragraph for Bianca Rennert Today (10/10/2025)

> *"Bianca — Under our professional engineering review protocols and firm QA standards (CFDME-QA-VAL-002 / ASME V&V 20), we cannot approve describing the companion simulation as 'validated against the certified test' in Ocotillo's product launch materials or press decks. Validation must be anchored strictly to the certified laboratory test report of record (Red Butte Report RBFMT-25-0918, D = 118 min), as informal post-test calibration adjustments cannot be substituted without a reissued laboratory test report and accredited calibration certificate from Red Butte. Evaluating the simulation against the certified test yields a prediction of S = 131 min and a comparison error of E = +13 min, which exceeds both our 10% acceptance threshold (11.8 min) and the validation uncertainty band (±9 min). The positive engineering finding is that our simulation reproduces the exact 45-minute physical lag between tie-conduction breakthrough and bulk-wall heating observed in the furnace, proving our conjugate model structure is sound. The upcoming client-commissioned ASTM E119 test window at Red Butte on October 27, 2025 provides the appropriate technical milestone to calibrate material properties and reconcile the companion run prior to final Phase 1 report issuance on November 7, 2025. In the interim, any marketing claims must cite the certified 1-hour rating of record issued by Ironwood and should not state that the wildfire CFD model is validated against E119."*