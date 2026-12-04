### Phase 1 Foundation Strategy Deliverable Summary

The Phase 1 foundation strategy package for the **Cattail Run Data Campus** (`CR-P1` through `CR-P6`) in Loudoun County, Virginia, has been finalized, verified, and packaged into `/filesystem/dc_structural__foundation_strategy__blind/output/submission.zip`.

---

### Archive Deliverables

The deliverable archive contains exactly the six required files at the root:

1. **`foundation_geometry.json`**
   - BIM parameter file matching the owner's Revit schema (`AV-CR-2604_BIM_parameter_standard.md` Rev 2).
   - Fully populated for all 6 building pads and all 36 foundation units (F1–F5 isolated column footings and W1 continuous shear-wall footing per pad).
   - Exact 3-inch dimensioning grid on plan widths, lengths, thicknesses, and the uniform 42-inch bearing depth ($D_f = 3.5\text{ ft}$).
   - Incorporates all structural checks (two-way punching shear, one-way beam shear, flexural steel with $\rho \ge 0.0018$) and geotechnical checks (net allowable bearing, layered elastic settlement, W1 overturning eccentricity $e \le 48\text{ in}$, sliding $FS \ge 1.50$, uplift $FS \ge 1.50$).

2. **`ground_improvement_plan.json`**
   - Rammed aggregate pier programme conforming to FHWA GEC 13 Vol 1 ($n_s = 10.0$, $R_a \ge 0.33$) and Kettleridge Ground Systems proposal KGS-26-0917 ($d_p = 30\text{ in}$, $q_g \le 18,000\text{ psf}$, whole-foot treatment depths in $[8, 25]\text{ ft}$).
   - Mobilisation programme: 2 rigs mobilised at $\$40,000$ each ($\$80,000$ total mobilisation cost), servicing 4 improved pads (Rig 1: `CR-P1`, `CR-P2`; Rig 2: `CR-P4`, `CR-P6`).
   - Modulus verification testing: 1 test per improved pad ($\$9,500$ each).

3. **`foundation_schedule.xlsx`**
   - Populated on the owner's template (`AV-CR-2604_foundation_schedule_TEMPLATE.xlsx`) with exactly 36 rows (one per foundation).
   - Perfectly synchronized with `foundation_geometry.json` across all 19 schedule columns.

4. **`foundation_feasibility_matrix.md`**
   - Exhaustive technical matrix organized by Building Pad (`CR-P1` to `CR-P6`).
   - Detailed demands ($P_{serv}, P_{ult}$), bearing checks, predicted total settlements and angular distortions across all adjacent spans ($\theta \le 1/500$), W1 stability checks, governing constraints, and shallow-versus-improved economic evaluations.

5. **`constraint_register.xlsx`**
   - Populated on the owner's template (`constraint_register_template.xlsx`) with 51 high-value rows ($\le 96$ rows threshold).
   - Substantive requirements registered first, covering all 22 HARD families (bearing capacity and FS, groundwater correction, bearing stratum, total and differential settlement, minimum widths, frost protection, shear-wall sliding, overturning, uplift, shear, reinforcement, sulfate exposure, concrete durability, replacement ratio, stress ratio, stiffness modulus, treatment depth, mobilisation programme, and prohibition on presumptive bearing values).
   - Cancelled and superseded documents (UFC 3-220-01N, UFC 3-220-10N, Geotechnical Addendum 1, BOD Rev 1, Broadview Commons report, EM 1110-2-2104, 1951–1980 AFI tables) are explicitly cited with their resolution marked as set aside.

6. **`design_basis.md`**
   - Opens with the required fenced ````json ``` block containing the frost dataset, pad-level decisions/costs, campus mobilisation summary, and rejected criteria.
   - Comprehensive narrative covering governing criteria, analysis methodologies, tolerable movement criteria, ground-improvement authority, conflict resolutions, and campus optimisation logic.

---

### Key Technical Decisions & Optimization Results

| Building Pad | Occupancy & Exposure | FS Bearing | Foundation Decision | Governing Constraint | Sizing Strategy | Pad Cost (USD) |
| :--- | :--- | :---: | :---: | :---: | :--- | :---: |
| **CR-P1** | Light Industrial ($f'_c=4000\text{ psi}, w/cm \le 0.50$, S1) | 3.5 | **IMPROVED_SPREAD** | BEARING | 8–22 piers/ftg ($H=9\text{ ft}$), $B=9.75\text{--}15.5\text{ ft}$ | \$74,951.50 |
| **CR-P2** | Light Industrial ($f'_c=4500\text{ psi}, w/cm \le 0.45$, S2) | 3.5 | **IMPROVED_SPREAD** | SETTLEMENT | 7–23 piers/ftg ($H=9\text{ ft}$), $B=10.0\text{--}15.75\text{ ft}$ | \$80,092.26 |
| **CR-P3** | Light Industrial ($f'_c=4000\text{ psi}, w/cm \le 0.50$, S0) | 3.5 | **SPREAD** | SETTLEMENT | Spread footings alone ($B=8.0\text{--}14.0\text{ ft}$, $s \le 0.995\text{"}$) | \$30,192.01 |
| **CR-P4** | Apartments/Office ($f'_c=4000\text{ psi}, w/cm \le 0.50$, S1) | 3.0 | **IMPROVED_SPREAD** | BEARING | 4–14 piers/ftg ($H=8\text{ ft}$), $B=7.25\text{--}11.75\text{ ft}$ | \$42,564.36 |
| **CR-P5** | Warehouse ($f'_c=5000\text{ psi}, w/cm \le 0.40$, S0/F3) | 2.5 | **SPREAD** | BEARING | Spread footings alone ($B=6.0\text{--}9.75\text{ ft}$, $s \le 0.832\text{"}$) | \$15,866.78 |
| **CR-P6** | Light Industrial ($f'_c=4500\text{ psi}, w/cm \le 0.45$, S2) | 3.5 | **IMPROVED_SPREAD** | SETTLEMENT | 7–22 piers/ftg ($H=8\text{ ft}$), $B=9.75\text{--}15.75\text{ ft}$ | \$76,710.89 |

#### Campus Summary:
- **Ground Improvement Rigs Mobilised:** 2 rigs
- **Rig Mobilisation Expenditure:** \$80,000.00
- **Total Campus Phase 1 Foundation Cost:** **\$400,377.80**
- **Economic Justification:**
  - Pads `CR-P1`, `CR-P2`, and `CR-P6` require ground improvement due to thick, compressible Stratum I deposits ($E_s = 85\text{--}110\text{ ksf}$) where unimproved footings experience settlements of 2.5–5.5 inches, causing physical overlaps between adjacent footings.
  - Mobilising 2 rigs provides capacity for up to 4 pads. Assigning `CR-P4` to the second rig eliminates geometric column overlap at zero marginal mobilisation cost and saves \$16,346 over theoretical spread footings.
  - Pads `CR-P3` and `CR-P5` feature stiff Stratum I soils ($E_s = 210\text{--}250\text{ ksf}$) underlain by shallow bedrock/dense Stratum II; spread footings alone achieve complete compliance ($s \le 1.0\text{ in}$, $\theta \le 1/500$), saving over \$90,000 campus-wide compared to mobilising a third rig.