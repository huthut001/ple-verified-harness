# Verification Summary: Package A Verification Register Item 051

**Deliverable File Path:**  
`/filesystem/Thelbridge_Verification_Memo_Item051_BlockC.docx`

---

### Executive Overview & Purpose
In accordance with the Package A Review Comment and Verification Register and the University Program Directive dated July 6, 2026, a comprehensive geotechnical and structural design verification was conducted for **Item 051** (Block C spread footings and long-term consolidation settlement of the underlying compressible clay aquitard). The review was completed on **July 20, 2026**, two days prior to the contractual hold-point for the Level-3 concrete placement scheduled for 0530 on July 22, 2026.

The verification memorandum has been prepared using the standard Thelbridge memorandum format, retaining all required sections, and issued from **Rahul Nimkar, Geotechnical Reviewer**, to **Adrian Vance, Project Engineer**, copied to **Rachel Marlbeck, University Program Director**.

---

### Key Technical Findings & Engineering Working

1. **Deficiency and Omission in EOR Design Calculation CB-GEO-007 Rev. 0:**
   - Calloway Braddock Structural Engineers, LLC (Gregory Nash, PE) evaluated immediate elastic settlement via the Schmertmann method on Sheet 3 ($S_i = 0.70\text{ in}$ to $0.90\text{ in}$), but completely omitted primary consolidation settlement on Sheet 4, entering: *"Not computed. Serviceability taken from the immediate settlement result on Sheet 3."*
   - This omission directly violates Kelbrook Geotechnical Investigation Report Rev. 2 (Report KGI-2024-0417, Sections 8.1 & 9.1) and Design Basis Memorandum CB-DBM-001 Rev. 2 (Section 7.3), which mandate explicit evaluation of consolidation settlement in the underlying 18.0-foot-thick lean clay aquitard (Stratum 2, CL clay, El. 738.0 to El. 720.0).

2. **Independent Primary Consolidation Settlement Working:**
   - **Subsurface & Laboratory Parameters (ASTM D2435, Report VMT-2025-0109-CON):**  
     $H = 18.0\text{ ft} = 216\text{ in}$; $e_0 = 0.92$; $C_c = 0.28$; $C_r = 0.045$; in-situ effective overburden stress at mid-depth (El. 729.0) $\sigma'_0 = 1,850\text{ psf}$; preconsolidation pressure $\sigma'_p = 1,900\text{ psf}$ ($OCR \approx 1.03$); net stress increase under service loads (Boussinesq superposition of four adjacent footings at grid center) $\Delta\sigma = 900\text{ psf}$.
   - **Mathematical Formulation & Working:**  
     Final effective stress $\sigma'_f = \sigma'_0 + \Delta\sigma = 1,850 + 900 = 2,750\text{ psf} > \sigma'_p$, inducing virgin compression.
     - *Method A (Pure Virgin Compression per Kelbrook Report §8.1):*  
       $$S_c = \frac{C_c \cdot H}{1 + e_0} \log_{10}\left(\frac{\sigma'_0 + \Delta\sigma}{\sigma'_0}\right) = \frac{0.28 \times 216}{1 + 0.92} \log_{10}\left(\frac{2,750}{1,850}\right) = 31.50 \times 0.17216 = \mathbf{5.42\text{ inches}}\ (137.7\text{ mm})$$
     - *Method B (Accounting for recompression between $\sigma'_0$ and $\sigma'_p$):*  
       $$S_{c,\text{recomp}} = \frac{0.045 \times 216}{1.92} \log_{10}\left(\frac{1,900}{1,850}\right) = 0.059\text{ in};\quad S_{c,\text{virgin}} = \frac{0.28 \times 216}{1.92} \log_{10}\left(\frac{2,750}{1,900}\right) = 5.058\text{ in}$$  
       $$S_{c,\text{total}} = 0.059 + 5.058 = \mathbf{5.12\text{ inches}}\ (130.0\text{ mm})$$
   - Both formulations reconcile directly with Kelbrook GIR Rev. 2 Table 8-1 ($q = 1,000\text{ psf} \rightarrow S_c = 5.9\text{ in}$).

3. **Total Long-Term Settlement & Severe Exceedance of Project Tolerances:**
   - Combining elastic settlement ($S_i = 0.82\text{ to }0.90\text{ in}$) with consolidation settlement ($S_c = 5.12\text{ to }5.42\text{ in}$) yields a total predicted long-term settlement of:
     $$S_{\text{total}} = 0.90 + 5.42 = \mathbf{6.32\text{ inches}}\quad (\text{or } 0.90 + 5.12 = \mathbf{6.02\text{ inches}})$$
   - Contract Specification Section 31 20 00 Article 3.6.A limits total settlement to **1.00 inch maximum**.
   - **Exceedance:** Predicted total settlement exceeds the project limit by **+5.02 to +5.32 inches** (a demand-to-capacity utilization of **602% to 632%**).

4. **Spatial Differential Settlement & Angular Distortion:**
   - At isolated corner footing F-C12 ($8.5\text{ ft} \times 8.5\text{ ft}$, $Q = 264\text{ kips}$, $z = 11.5\text{ ft}$), 2:1 stress dispersion yields $\Delta\sigma_{\text{corner}} = 660\text{ psf}$, giving $S_{c,\text{corner}} = 4.17\text{ in}$ and $S_{\text{total},\text{corner}} = 4.87\text{ in}$.
   - **Differential Settlement:** $\Delta S = 6.32 - 4.87 = \mathbf{1.45\text{ inches}}$ across the block, exceeding the contract limit of **0.50 inches over 30 ft** by +0.95 inches (**290% of allowable**).
   - **Angular Distortion:** $\beta = \Delta S / L = 1.45\text{ in} / 428.5\text{ in} = \mathbf{1/296}$ (and $\mathbf{1/260}$ between adjacent columns C-6 and C-10), severely exceeding the governing serviceability threshold of **$\beta \le 1/500$** (AISC Design Guide 3; Bjerrum, 1963). This will induce widespread cracking in interior CMU and drywall partitions, door/window frame distortion, and slope reversal in gravity drainage lines.

5. **Correlation with Certified Field Monitoring Records (SM-BLKC-2026-Rev14.xlsx):**
   - Survey records through Round 15 (June 26, 2026) establish a cumulative settlement of **$-0.61\text{ inches}$** at interior column C-7 (MP-7) and **$-0.58\text{ inches}$** at C-6 (MP-6), already exceeding the 0.50-inch alert threshold of Spec 31 20 00 Article 3.6.C and representing >60% of the lifetime tolerance under only **partial dead load** (framing and slab-on-grade only; cladding at 55 psf, MEP, CMU/drywall, finishes, and live loads are not yet applied).
   - The bi-weekly settlement rate at MP-7 has **accelerated** from $-0.03\text{ in}/14\text{ days}$ (Dec 2025) to **$-0.07\text{ in}/14\text{ days}$** ($0.0050\text{ in/day}$ in Round 15), reflecting excess pore pressure dissipation and ongoing hydrodynamic consolidation lag ($c_v = 0.042\text{ ft}^2/\text{day}$, $t_{50} \approx 380\text{ days}$, $t_{90} \approx 1,635\text{ days} \approx 4.5\text{ years}$, current $U \approx 36\%$).

---

### Verification Disposition
- **Formal Status for Item 051:** **REJECTED / VERIFICATION WITHHELD (NON-CONFORMING)**
- **Verification Register Disposition:** **`OPEN — NON-CONFORMING / ACTION REQUIRED`**

---

### Required Deliverables and Actions for Item Closure

Pursuant to Specification Section 31 20 00 Article 3.6.B and the Owner's Directive of July 6, 2026, Item 051 cannot be closed until the following submissions and field actions are completed and approved:

| Action ID | Responsible Party | Required Deliverable / Action | Technical Scope & Specific Requirements | Target Deadline |
| :--- | :--- | :--- | :--- | :--- |
| **A-01** | **Calloway Braddock**<br>*(Gregory Nash, PE)* | **Revised Calculation CB-GEO-007 Rev. 1** | Complete Sheet 4 with rigorous 1D primary consolidation analysis for all 12 footings using validated parameters ($C_c=0.28, e_0=0.92, H=18\text{ ft}, \sigma'_0=1,850\text{ psf}$). Signed and sealed by an Ohio PE. | **07/27/2026** |
| **A-02** | **Calloway Braddock**<br>*(Gregory Nash, PE)* | **Foundation Mitigation & Remediation Submittal** | Formulate engineered remediation to bring Block C foundations within project settlement tolerances (evaluate: underpinning micropiles or drilled pins to dense SW-GW below El. 720; permeation/compaction grouting; structural mat conversion; architectural joint articulation). | **08/03/2026** |
| **A-03** | **Calloway Braddock**<br>*(Gregory Nash, PE)* | **Structural Safety & Load Moratorium Disposition** | Formal written disposition per Spec 31 20 00 Article 3.6.B evaluating structural safety of existing framing and defining allowable interim load thresholds ahead of the Level-3 placement. | **07/21/2026 (12:00 PM)** |
| **A-04** | **Rowan Bay Constructors**<br>*(Marcus Whitfield)* | **Block C Dead Load Moratorium Implementation** | Enforce an immediate halt on the placement of interior masonry, drywall partitions, MEP plant, slab toppings, and facade cladding on Block C until the EOR remediation plan is approved. | **Immediate (07/20/2026)** |
| **A-05** | **Rowan Bay Constructors**<br>*(Dennis Halloran, PLS)* | **Continued Precision Settlement Monitoring** | Maintain uninterrupted bi-weekly precision optical leveling of MP-1 through MP-12. Transmit certified survey logs to Thelbridge within 24 hours of each reading round. | **Bi-weekly (Ongoing)** |
| **A-06** | **Rowan Bay / Calloway Braddock** | **Visual Distress & Crack Mapping Survey** | Perform comprehensive baseline inspection of existing Block C column pedestals, Level 1/2 framing, and Level 2 CMU walls. Log and photograph all signs of cracking or distress. | **07/24/2026** |

**Impact on July 22, 2026 Level-3 Placement Hold-Point:**  
An immediate moratorium is placed on adding superimposed dead load to Block C foundations. If the scheduled July 22 Level-3 pour transfers load to Block C framing, the pour hold-point cannot be released until Calloway Braddock submits Deliverable A-03 and establishes that interim placement stresses are structurally safe and will not exacerbate foundation failure.