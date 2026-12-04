### Executive Summary of Deliverables

The verification review of **Package A Register Item 048** (Support of Excavation for the Block B Plant-Room Excavation) has been completed against the current revision—**Submittal 31-SH-B Rev. 1 as supplemented by Rev. 2** (submitted under Kesterline Engineering transmittal letter **KE-L-2026-0713**, dated July 13, 2026)—and evaluated against the logged geotechnical stratigraphy, groundwater piezometric levels, structural contract drawings, and existing construction records.

The formal verification memorandum has been prepared on the project memorandum template, preserving all standard sections, and saved to the root filesystem:
- **Primary Deliverable:** `/filesystem/Thelbridge_Verification_Memo_Item048_BlockB.docx`
- **Updated Project Register:** `/filesystem/Birchwood/PackageA/00_Program/Thelbridge_Verification_Register_PkgA.xlsx` (Item 048 updated on sheet `REGISTER`)

---

### Key Technical Findings and Engineering Working

#### 1. Invalidation of Sheet-Pile Toe Embedment and Rotational Toe Instability
- **Kesterline Rev. 2 Basis:** Kesterline established a sheet-pile tip elevation of **El. 719.5** ($D = 6.5\text{ ft}$ embedment below subgrade El. 726.0) and adopted an unverified undrained shear strength of $s_u = 1,400\text{ psf}$ (carried from Rev. 1 §3.2) in the total-stress net passive resistance formulation ($p_n = 4s_u - \sigma_{v0}$), yielding $p_n = 2,494.0\text{ psf}$, $P_p = 16,211\text{ lb/ft}$, and resisting moment $M_R = 368,800\text{ ft-lb/ft}$ about the anchor at El. 745.5. Against a driving moment of $M_D = 237,293\text{ ft-lb/ft}$, Kesterline reported a factor of safety of $FS_{\text{toe}} = 1.55 \ge 1.50$.
- **Geotechnical Audit & Working:** Kelbrook Geotechnical Investigation Report KGI-2024-0417 Rev. 2 §6.3 explicitly documents from field vane and UU triaxial testing that the undrained shear strength of the CL clay aquitard is **$s_u = 900\text{ to }1,100\text{ psf}$** (site representative mean $s_u = 1,000\text{ psf}$).
  - At site mean $s_u = 1,000\text{ psf}$:
    $$p_n = 4(1,000) - 3,106 = 894.0\text{ psf}$$
    $$P_p = 894.0\text{ psf} \times 6.5\text{ ft} = 5,811.0\text{ lb/ft}$$
    $$M_R = 5,811.0\text{ lb/ft} \times 22.75\text{ ft} = 132,200\text{ ft-lb/ft}$$
    $$FS_{\text{toe}} = \frac{132,200}{237,293} = \mathbf{0.56} \quad (\text{Catastrophic Rotational Toe Failure; } FS \ll 1.50)$$
  - At lower-bound $s_u = 900\text{ psf}$: $p_n = 494\text{ psf}$, $P_p = 3,211\text{ lb/ft}$, $M_R = 73,050\text{ ft-lb/ft}$, yielding **$FS_{\text{toe}} = \mathbf{0.31}$**.
  - At upper-bound $s_u = 1,100\text{ psf}$: $p_n = 1,294\text{ psf}$, $P_p = 8,411\text{ lb/ft}$, $M_R = 191,350\text{ ft-lb/ft}$, yielding **$FS_{\text{toe}} = \mathbf{0.81}$**.
- **Conclusion:** The sheet-pile toe possesses zero factor of safety against toe kick-out. Achieving $FS \ge 1.50$ in this clay would require an embedment of $D = 14.8\text{ ft}$ (tip El. 711.2), penetrating $8.8\text{ ft}$ directly into the artesian aquifer.

#### 2. Breach of Confining Clay Aquitard and Artesian Ingress Hazard
- Kesterline’s tip elevation of **El. 719.5** deliberately punctures $0.5\text{ ft}$ into the underlying dense sand and gravel artesian aquifer (Stratum 3, top at El. 720.0).
- This violates **GIR Rev. 2 §9.6**, which mandates that the aquitard behavior of the CL clay must be preserved and no shoring element may breach the aquitard seal.
- Because the confined artesian piezometric head is at **El. 738.0** ($18.0\text{ ft}$ above the aquifer interface, and $12.0\text{ ft}$ above subgrade El. 726.0), driving interlocking steel sheets through stiff clay into dense, cobble-bearing gravel ($N > 50\text{ blows/6 in}$) will tear interlocks and create vertical short-circuit pathways for artesian water, causing basal piping, boiling, and rapid flooding.

#### 3. Fatal Stratigraphic and Geotechnical Flaws in Tieback Ground Anchor Design
- **Anchor Demand Understatement:** By overstating passive toe resistance ($P_{p,\text{allow}} = 10,807\text{ lb/ft}$), Kesterline computed an anchor demand of only $T_{\text{design}} = 56.2\text{ kips}$. Under site-specific soil data ($s_u = 1,000\text{ psf}$), true allowable toe resistance is only $P_{p,\text{allow}} = 3,874\text{ lb/ft}$, resulting in an actual horizontal anchor demand of $T_h = 19,610 - 3,874 = 15,736\text{ lb/ft}$ and a true anchor design load of **$T_{\text{design}} = \mathbf{100.5\text{ kips}}$** (understated by ~80%).
- **Stratigraphic Misplacement:** Kesterline asserted that the 24-ft bond length is seated in the deep sand and gravel below El. 720.0, adopting $\tau_{\text{bond}} = 20\text{ psi}$ ($2,880\text{ psf}$) from FHWA-IF-99-015 Table 4.
  - Anchor head: El. 745.5; inclination $\theta = 20^\circ$; unbonded length $L_{\text{free}} = 25.0\text{ ft}$; bonded length $L_{\text{bond}} = 24.0\text{ ft}$; total length $= 49.0\text{ ft}$.
  - Bond zone start ($L = 25\text{ ft}$): Elevation $= 745.5 - 25\sin(20^\circ) = \mathbf{El.\ 736.95\text{ ft}}$ ($x = 23.49\text{ ft}$ behind wall).
  - Bond zone tip ($L = 49\text{ ft}$): Elevation $= 745.5 - 49\sin(20^\circ) = \mathbf{El.\ 728.74\text{ ft}}$ ($x = 46.04\text{ ft}$ behind wall).
  - Stratigraphic Reality: The entire 24-ft bond length sits between **El. 736.95 and El. 728.74**, which is **100% within Stratum 2 (the CL clay aquitard, El. 738.0 to 720.0)**. The anchor tip terminates **$8.74\text{ ft}$ ABOVE the sand and gravel aquifer**! Reaching the gravel would require a minimum tendon length of $74.6\text{ ft}$.
- **Anchor Pullout Failure:** Applying $\tau_{\text{bond}} = 20\text{ psi}$ to normally-consolidated clay is invalid. Under FHWA-IF-99-015, clay bond stress is governed by adhesion: $\tau_{\text{ult}} = \alpha s_u \approx 0.40(1,000) = 400\text{ psf} = 2.78\text{ psi}$. For a 6.0-in borehole:
  $$Q_{\text{ult}} = \pi (0.50\text{ ft}) (24.0\text{ ft}) (400\text{ psf}) = 15,080\text{ lb} = \mathbf{15.1\text{ kips}}$$
  Against actual demand ($100.5\text{ kips}$), the factor of safety is **$FS = 0.15$** (or $0.27$ against $56.2\text{ kips}$), guaranteeing immediate anchor pullout during proof testing. Furthermore, pressure-grouting at $150\text{ psi}$ will violently hydrofracture the clay.

#### 4. Direct Spatial Conflict and Clash with Block B Permanent Driven Piles
- Sheet S-101 Rev. 4 and submittal records (RBC-BB-PIR-2025) confirm forty-eight (48) 16-in OD driven steel pipe piles supporting Block B across grids B–H / 1–5, driven in November 2025 to tip elevations El. 686–690.
- Production Pile Row 8 is located directly along grid line H, immediately adjacent to the north shoring wall.
- Kesterline’s ground anchors project $46.0\text{ ft}$ horizontally northward behind the wall, drilling directly through the fields of Row 8, Row 7, and Row 6 production piles at 6-ft intervals. This presents a near-certain probability of drilling collisions that would sever permanent foundation piles. Kesterline provided no 3D clearance analysis and erroneously claimed in Rev. 1 §§4.4 and 12.3 that "no adjacent structures fall within this zone."

#### 5. Unapproved Dewatering Scheme and Induced Permanent Substructure Distress
- **Unapproved Dewatering Scope:** The active relief-well scheme (four 8-in wells, RW-B1–B4, pumping $11.5\text{ ft}$ of drawdown from El. 738.0 to 726.5) is unapproved. Rowan Bay’s approved plan (Submittal 31-DW-A Rev. 1) explicitly excludes Block B and prohibits pumping the confined aquifer. The submittal lacks well hydraulics, discharge permits, and backup power.
- **Power Loss Blowout:** In the natural unpumped state (head El. 738.0), upward artesian pressure at the base of the 6-ft clay plug is $u = 1,123.2\text{ psf}$ against plug weight $W = 720\text{ psf}$, giving an unpumped factor of safety of **$FS = 0.64$** (immediate blowout). In high-permeability gravel ($k \sim 10^{-2}\text{ cm/s}$), any pump outage will cause head recovery within minutes, blowing out the subgrade.
- **Regional Consolidation & Pile Downdrag:** Lowering the confined head by $11.5\text{ ft}$ increases effective stress across the normally-consolidated clay by $\Delta \sigma' \approx 359\text{ psf}$, triggering **$2.33\text{ inches}$ of primary consolidation settlement**. This consolidation induces **$48.4\text{ kips}$ of downdrag (negative skin friction) per pile**. Because EOR calculation CB-GEO-004 erroneously credited $85\text{ kips}$ of positive shaft friction in the fill and clay, this causes a net **$133.4\text{ kips}$ downward load reversal**, severely overloading the piles beyond their 180-kip design capacity.
- **Basement Mat and Block C Damage:** Dewatering settlement will cause severe differential settlement across the Block B basement mat (grids B–L / 1–5), cracking the 3.0-ft slab, rupturing hydrophilic waterstops at construction joints (e.g., CJ K-5 per S-102 Rev. 2), and accelerating settlement of adjacent Block C footings beyond the 1.0-in limit.

#### 6. Excessive Wall Deflection and Contradictory Action Thresholds
- Kesterline’s predicted lateral wall deflection of $\delta_{\text{max}} = 1.30\text{ inches}$ directly exceeds its own Rev. 1 §13.2 Threshold 2 **mandatory stop-work threshold of $1.20\text{ inches}$**.
- Lateral ground loss from $1.30\text{ in}$ of wall movement will impose unanalyzed lateral shear and bending stresses on Row 8 piles and undermine the basement mat edge (mat underside El. 731.5 is $5.5\text{ ft}$ above excavation subgrade El. 726.0).

---

### Classification of Shoring Design Checks

| Design Check / Section | Status | Engineering Evaluation & Conditions |
| :--- | :---: | :--- |
| **Rev. 1 §§1 & 2: Project Scope, Standards & Codes** | **CARRY FORWARD** | Governing codes (OBC 2021, ACI 318-19, AISC 360-16) and project references are correctly cited. |
| **Rev. 1 §3.1: Stratigraphy & Unit Weights** | **CARRY FORWARD** | Stratigraphic layering (Fill El. 750–738; Clay El. 738–720; Gravel < 720) and densities (118/120/130 pcf) match GIR Rev. 2. |
| **Rev. 1 §3.2: Clay Strength ($s_u = 1,400\text{ psf}$)** | **CANNOT CARRY** | Contradicted by GIR Rev. 2 §6.3 ($s_u = 900–1,100\text{ psf}$, mean $1,000\text{ psf}$). Must be recalculated with site data. |
| **Rev. 1 §§4.1–4.2: Surcharge Loading ($q = 250\text{ psf}$)** | **CARRY FORWARD** | Uniform 250 psf traffic surcharge and 10-ft crane exclusion zone comply with project design basis and ASCE 7-16. |
| **Rev. 2 §R2.1: Relief-Well Depressurization Scheme** | **CANNOT CARRY** | Unapproved; lacks hydrogeologic model, discharge permits, backup power; induces clay consolidation and pile downdrag. |
| **Rev. 2 §R2.2: Excavation Base Heave Check ($FS = 1.60$)** | **CANNOT CARRY** | Invalidated; relies on unverified pumping; unpumped $FS = 0.64$ (blowout); provides zero redundancy against rapid power failure. |
| **Rev. 2 §R2.3: Layered Active Earth & Water Loading** | **CARRY FORWARD** | Mathematical integration of soil ($11,623\text{ lb/ft}$) and water ($7,987\text{ lb/ft}$) loads above subgrade is valid for retained condition. |
| **Rev. 2 §R2.4: Sheet Toe Embedment ($D = 6.5\text{ ft}$)** | **CANNOT CARRY** | Under site $s_u = 1,000\text{ psf}$, $FS_{\text{toe}} = 0.56$ (fails). Tip at El. 719.5 breaches the aquitard in direct violation of GIR Rev. 2 §9.6. |
| **Rev. 2 §R2.5: Tieback Ground Anchor Design** | **CANNOT CARRY** | Demand understated; bond length sits in clay, not gravel; $\tau_{\text{bond}} = 20\text{ psi}$ is invalid ($Q_{\text{ult}} = 15.1\text{ k}$ vs. $100.5\text{ k}$ demand); clashes with piles. |
| **Rev. 2 §R2.6: Sheet-Pile Flexural Bending Capacity** | **CARRY FORWARD\*** | PZ-35 Gr. 50 section capacity ($M_{\text{allow}} = 121\text{ k-ft/ft}$) is valid; however, $M_{\text{max}}$ must be recalculated once valid support is engineered. |
| **Rev. 2 §R2.7: Wall Deflection & Monitoring Triggers** | **CANNOT CARRY** | Predicted deflection ($1.30\text{ in}$) exceeds Kesterline’s $1.20\text{ in}$ stop-work limit and imposes intolerable lateral movement on adjacent piles and mat. |

---

### Impacts on Permanent Work Already Built at Block B

1. **48 Driven Steel Pipe Piles (grids B–H / 1–5):**
   - *Direct Structural Strike:* 49-ft long tiebacks will collide with and sever 16-in steel pipe piles in Rows 8, 7, and 6.
   - *Severe Axial Downdrag:* Dewatering-induced consolidation will impose $48.4\text{ kips}$ of negative skin friction per pile while eliminating $85\text{ kips}$ of positive friction, causing severe foundation overload beyond design capacity ($180\text{ kips}$).
   - *Lateral Shear & Bending:* $1.30\text{ in}$ of wall deflection will drag the upper clay laterally, inducing unanalyzed bending moments and shear stresses in Row 8 piles.
2. **Basement Mat & Pile Caps (cast Dec 2025 – Jan 2026):**
   - *Edge Undermining:* Excavation subgrade (El. 726.0) is $5.5\text{ ft}$ below the mat underside (El. 731.5).
   - *Cracking & Waterstop Failure:* Differential clay consolidation will induce severe angular distortion and structural cracking across the 3.0-ft mat, rupturing hydrophilic waterstops at construction joints (specifically CJ K-5 per S-102 Rev. 2).
   - *Artesian Flooding:* Puncturing the aquitard will allow artesian water to charge the subgrade, destabilizing the mat perimeter.
3. **Superstructure & Level-2 Concrete Slab (placed May–June 2026):**
   - Differential foundation settlements will propagate upward into green concrete columns and beams, causing structural distress and cracking.
4. **Block C Spread Footings:**
   - Regional aquifer drawdown will trigger consolidation settlement beneath shallow footings, exceeding project limits ($1.0\text{ in}$ total / $0.5\text{ in}$ differential; currently at $0.61\text{ in}$).

---

### Prerequisite Submittals and Responsible Parties

Before the Block B plant-room excavation can be released, four (4) coordinated technical packages must be produced, submitted, and verified:

1. **Dedicated Block B Dewatering and Depressurization Submittal:**
   - *Responsible Party:* General Contractor (**Rowan Bay Constructors, Inc.**) and its specialized Dewatering Subcontractor / Hydrogeological Engineer (sealed by an Ohio PE).
   - *Scope:* Numerical hydrogeologic pumping model; well designs (RW-B1–B4) with certified bentonite-cement annular seals through the clay aquitard (El. 721–738); 100% standby generator power with automatic transfer switch; municipal discharge permits from the City of Columbus; regional settlement prediction; and a 72-hour pre-excavation confirmation pumping test protocol.
2. **Revised Support of Excavation Design Package (Revision 3):**
   - *Responsible Party:* Delegated Shoring Designer (**Kesterline Engineering, PC**, sealed by Byron A. Halvard, PE).
   - *Scope:* Recalculated toe embedment using site-specific $s_u = 900–1,100\text{ psf}$; sheet toe terminating safely ABOVE El. 720.0 (non-penetrating) or a fully engineered cutoff; redesigned lateral support (lengthened anchors into gravel $L > 75\text{ ft}$, clay-adhesion bond design, or internal struts/rakers eliminating pile clashes); 3D pile clearance model; and revised deflection limits ($\delta \le 0.50\text{ in}$).
3. **Permanent Foundation Impact Assessment & Downdrag Re-evaluation:**
   - *Responsible Party:* Structural Engineer of Record (**Calloway Braddock Structural Engineers, LLC**, Gregory Nash, PE).
   - *Scope:* Recalculation of pile design package CB-GEO-004 accounting for fill consolidation and dewatering downdrag; combined axial and lateral pile stress checks; basement mat edge undermining review; and Block C settlement re-analysis.
4. **Comprehensive Geotechnical & Structural Instrumentation Plan:**
   - *Responsible Party:* Joint Submittal (**Rowan Bay Constructors, Kesterline Engineering, and Kelbrook Geotechnical**).
   - *Scope:* Real-time vibrating-wire piezometers (VW-B1–B3); optical survey targets on sheets, basement mat, and Block C footings; inclinometers behind the north wall; and predefined Green/Amber/Red action thresholds tied to immediate mitigation responses.

---

### Schedule Impact on Planned 08/10/2026 Excavation Start

- The Contractor’s scheduled excavation start date of **August 10, 2026 CANNOT PROCEED**.
- Mobilization, sheet-pile installation, and relief-well drilling are placed on **mandatory contractual hold**.
- The critical path required to re-engineer the shoring and dewatering packages, obtain City discharge permits, complete multi-party engineering reviews, drill relief wells, and execute the mandatory 72-hour pre-excavation pumping test requires a minimum of **4 to 6 weeks**.
- The earliest feasible mobilization window is **mid-to-late September 2026**. Rowan Bay must issue a revised Package A Master Construction Schedule reflecting this critical hold-point.

---

### Verification Disposition and Register Entry

- **Verification Disposition:** **NOT VERIFIED** (Submittal 31-SH-B Rev. 1 / Rev. 2 Supplement is rejected for construction).
- **Register Status:** **Open** (Item 048 cannot be closed because it is not verified; the hold-point remains in full effect).
- **Register Response (recorded under A. Vance, dated 07/20/2026, in `Thelbridge_Verification_Register_PkgA.xlsx`):**

> *"NOT VERIFIED. Delegated shoring design Submittal 31-SH-B Rev. 1 as supplemented by Rev. 2 (letter KE-L-2026-0713 dated 07/13/2026) is rejected for construction. The design fails critical geotechnical, structural, and spatial checks: (1) Sheet-pile toe embedment check relies on an unverified undrained shear strength (Su = 1,400 psf) contradicting site investigation data (Su = 900–1,100 psf per KGI-2024-0417 Rev. 2 §6.3); under site mean Su = 1,000 psf, rotational toe factor of safety collapses to FStoe = 0.56 (and 0.31 at lower bound), representing imminent toe kick-out failure; (2) Sheet-pile tip elevation El. 719.5 breaches the confining clay aquitard, penetrating into the artesian aquifer (top El. 720.0, artesian head El. 738.0) in direct violation of Geotechnical Report §9.6, creating an artesian piping/boiling hazard; (3) Ground anchor design erroneously adopts dense sand/gravel bond stress (tau_bond = 20 psi) for a 24-ft bond length located entirely within normally-consolidated CL clay (El. 736.95 to 728.74), terminating 8.74 ft above the aquifer; true clay pullout capacity is only ~15.1 kips vs. 100.5 kips actual demand (FS = 0.15), resulting in immediate pullout failure, while 150 psi pressure grouting will hydrofracture the clay; (4) Ground anchors extend 46 ft horizontally northward directly into the existing Block B driven pipe pile field (Rows 8, 7, 6) with zero clash coordination; (5) Active relief-well depressurization of the confined aquifer lacks an approved dewatering submittal, municipal permits, and backup power, and will induce over 2.3 inches of clay consolidation settlement and ~48 kips of downdrag per pile, which combined with reversing 85 kips positive friction in CB-GEO-004 severely overloads Block B piles and threatens basement mat and Block C footings; and (6) Predicted wall deflection of 1.30 in exceeds Kesterline's own 1.20 in stop-work threshold. Excavation scheduled for 08/10/2026 is placed on mandatory contractual hold. Release requires submission, review, and verification of: (a) Dedicated Block B Dewatering Submittal (Rowan Bay / Dewatering PE); (b) Revised Shoring Design Rev. 3 (Kesterline); (c) Permanent Foundation Impact & Downdrag Re-evaluation (Calloway Braddock); and (d) Comprehensive Instrumentation Plan. Item 048 remains OPEN."*