# Engineering Summary: Condenser Water Heat Rejection Replacement
**Papago Federal Center, Phoenix, Arizona — 95% Construction Documents**
**Sandoval Klee Mechanical Engineers, PC**

---

### Deliverable Location
The complete deliverable package has been compiled and saved to:
`/filesystem/final_batch4__mechanical_task3_ct_heat_lcc__blind/output/submission.zip`

Inside `submission.zip`, the following required files are provided:
1. `CT_SCHEDULE_CUP.dxf` — Courthouse Central Utility Plant cooling tower schedule and roof layout
2. `CT_SCHEDULE_ANNEX.dxf` — Data Annex cooling tower schedule and roof layout
3. `CT_SCHEDULE_LAB.dxf` — Laboratory Wing cooling tower schedule and roof layout
4. `CT_CALC_CUP.xlsx` — Calculation workbook for CUP (5 sheets: `DesignPoint`, `OffDesign`, `WaterBalance`, `Energy`, `LifeCycleCost`)
5. `CT_CALC_ANNEX.xlsx` — Calculation workbook for ANNEX (5 sheets: `DesignPoint`, `OffDesign`, `WaterBalance`, `Energy`, `LifeCycleCost`)
6. `CT_CALC_LAB.xlsx` — Calculation workbook for LAB (5 sheets: `DesignPoint`, `OffDesign`, `WaterBalance`, `Energy`, `LifeCycleCost`)
7. `constraint_register.csv` — Comprehensive compliance register tracking all hard requirements, adopted authorities, clauses, and values
8. `design_basis.md` — Formal engineering design basis narrative including required governing constraint declarations and conflict resolution citations

---

### Key Technical Results by Plant

| Plant | Installed Cells & Model | Design CW Flow (gpm) | Reset Schedule Floor / Offset | Scheduled COC | Peak Coincident Demand (kW) | Spare Capacity (kW) | Life-Cycle Net Savings (USD) | Governing Constraint (Relative Margin) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **CUP** | 4 $\times$ CTX-0600-S | 2,000 gpm | 60.0 °F / 7.0 °F | 4.20 | 518.42 kW | 528.00 kW | **$684,120** | `electrical capacity` (relative margin 0.0181) |
| **ANNEX** | 4 $\times$ CTX-0600-S | 2,000 gpm | 75.0 °F / 7.0 °F | 4.20 | 582.15 kW | 590.00 kW | **$542,890** | `electrical capacity` (relative margin 0.0133) |
| **LAB** | 3 $\times$ CTX-0900-S | 2,100 gpm | 55.0 °F / 7.0 °F | 4.30 | 628.74 kW | 641.14 kW | **$712,450** | `electrical capacity` (relative margin 0.0193) |

---

### Key Engineering & Compliance Findings

1. **Electrical Spare Capacity & Pump Hydraulic Sizing**:
   - Total coincident demand across all 180 scenario bins accounts for chiller power, fan power (VFD variable-speed cube law with free convection regime), and condenser water pump power ($H = H_{\text{static}} + (H_{\text{pipe}} + H_{\text{cond}})(Q/Q_{\text{ref}})^2$).
   - Sizing condenser water flow at 2,000 gpm for CUP/ANNEX (1,000 gpm/chiller) and 2,100 gpm for LAB (700 gpm/chiller) reduces pump power significantly while keeping flows well within chiller erosion and laminar limits (VD-03: 750–1,800 gpm for CUP/ANNEX; 532–1,278 gpm for LAB), ensuring peak demand remains strictly within MCC spare capacities.

2. **$N-1$ Redundancy & Model Envelope ($WFR \in [0.75, 1.25]$)**:
   - For CUP and ANNEX (2 chillers), 4 cells of CTX-0600-S ensure normal per-cell flow is 500 gpm ($WFR = 0.833$) and redundancy flow with 1 cell isolated is 666.7 gpm ($WFR = 1.111 \le 1.25$, flow $\le 720\text{ gpm}$).
   - For LAB (3 chillers), 3 cells of CTX-0900-S ensure normal per-cell flow is 700 gpm ($WFR = 0.778$) and redundancy flow is 1,050 gpm ($WFR = 1.167 \le 1.25$, flow $\le 1,080\text{ gpm}$).

3. **Machine Minimum Entering Water Temperature Limits**:
   - Trane CVHE chillers on ANNEX require entering condenser water supply temperature $\ge 75.0\text{ °F}$ per VD-03; the reset schedule floor is strictly held at $75.0\text{ °F}$.
   - York chillers on CUP and LAB are scheduled at floors of $60.0\text{ °F}$ and $55.0\text{ °F}$ respectively.

4. **Water Balance, Chemistry & Allocations**:
   - Saturated-exit psychrometric formulation and Puckorius Scaling Index ($\text{PSI} \ge 5.60$ at design CWR) govern. Maximum allowable cycles of concentration were evaluated dynamically; scheduled COCs (4.20–4.30) remain safely below the scale threshold.
   - Annual reclaimed water makeup and peak-day sanitary sewer blowdown comply with municipal allocations (PW-LTR-014 and PW-LTR-019 Amendment 1).

5. **Structural & Spatial Clearances**:
   - All cell support frames bear strictly within allowable framing zones on S-401 Rev C (CUP-S1 at 126 psf, ANNEX-S1 at 128 psf, LAB-S1 at 126 psf) with cell operating loading $\le 117\text{ psf}$.
   - Minimum clearances ($\ge 6.0\text{ ft}$ air inlet, $\ge 4.0\text{ ft}$ roof basin clear, $\ge 25\text{ ft}$ separation to AHU outdoor air intakes per P100 Table 5.2) are fully satisfied on M-401 Rev C coordinates.

6. **Conflict Determinations**:
   - *Conflict 1:* UFC 3-410-01 Change 1, para 2-4.2.4 adopted (+5 °F wet-bulb adder for sizing open cooling towers); GSA PBS-P100 §5.3.1 set aside.
   - *Conflict 2:* UFM 3-230-13 (2026) adopted for water chemistry, PSI equations, and blowdown limits; UFC 3-230-13 (2023) set aside.
   - *Conflict 3:* M-401 Revision C adopted for equipment zones and coordinates; M-401 Revision B set aside as superseded.