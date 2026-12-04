### Study Deliverables Summary

**Deliverable Package:** `/filesystem/final_batch4__electrical_task12_conveyance_study__blind/output/submission.zip`  
Contains at the zip root:
1. `conveyance_study.xlsx` — Complete 11-sheet workbook matching `templates/conveyance_study_TEMPLATE.xlsx` with live formulas for roll-ups and rates.
2. `conveyance_study_report.md` — Comprehensive engineering study report presenting recommendation rationales, rate basis, cost comparisons, pulling analyses, regulatory compliance registers, and GFE defect findings.

---

### Key Revisions & Verifier Resolutions

1. **Item C07 Warehouse W-3 Footprint Avoidance & Rail Spur Terminus Routing (RFP 1.3, C-101):**
   - **Previous Condition:** Route entered Warehouse W-3 (`x = 700.0` to `1000.0`, `y = 1150.0` to `1260.0`), placing precast manhole `MH-07B` at `(850.0, 1180.0)` inside the warehouse and requiring a 60 ft jack-and-bore under rail spur RR-SPUR-2.
   - **Resolution & Optimization:** Rerouted C07 eastward along the shared `y = 1000.0` corridor past the physical terminus and bumper post of active rail spur RR-SPUR-2 (`x = 1002.0`) to `x = 1030.0` (28.0 ft east of track terminus). At `x = 1030.0`, the route turns 90° north to pad-mounted transformer TX-W3 at `(1030.0, 1180.0)`, completely avoiding Warehouse W-3 (30 ft east of east wall), avoiding the dock gantry crane area (`x = 680` to `1010`), and eliminating track crossing and jack-and-bore entirely.
   - **Structure Siting & Spacing:** Sited dedicated precast manhole `MH-07B` at `(1030.0, 1100.0)` — exactly 80.0 ft from TX-W3, strictly meeting UFC 3-550-01 §3-11.6 ($\le 100\text{ ft}$ structure-to-equipment rule).
   - **Pulling Coverage:** Pull lengths sum to 100.0% of the 610.0 ft route: `PULL-C07-1` (250.0 ft, 342.2 lb tension), `PULL-C07-2` (280.0 ft, 528.2 lb tension, 6.4 lb/ft SWBP), `PULL-C07-3` (80.0 ft, 143.5 lb tension).

2. **Item C03 CUP-1 Wall Clearance & Perpendicular Entry (RFP 1.3, C-101 Note 7):**
   - **Previous Condition:** C03 route ran along $y = 960.0$ collinear with the south foundation wall of CUP-1 from $x = 420.0$ to $470.0$ and entered parallel to the wall (0° angle).
   - **Resolution:** Offset the east-west run 20.0 ft south to $y = 940.0$, placing `MH-03` at `(220.0, 940.0)`. The segment runs along $y = 940.0$ (20 ft clear of CUP-1 south wall and 20 ft clear of gas line G-4 at $y = 920.0$) to $x = 470.0$, where it executes a 90° turn north to enter perpendicularly into the SWG-C1 south entry zone at `(470.0, 960.0)`. Total length is maintained at exactly 530.0 ft, with 100% cable pull coverage (`PULL-C03-1` = 260.0 ft, `PULL-C03-2` = 270.0 ft).

3. **Shared Corridor Allocation for C04 and C07 (RFP 3.7):**
   - Items C04 and C07 share a common 430.0 ft 2x2 concrete-encased ductbank corridor along $y = 1000.0$ from CUP-1 `(600.0, 1000.0)` to `(1030.0, 1000.0)`, including a 110.0 ft 4-conduit directional bore under Mission Drive and shared precast manhole `MH-04A` / `MH-07A` at `(850.0, 1000.0)`.
   - In accordance with RFP Section 01 11 00 §3.7, all civil quantities (trench excavation, concrete envelope, rebar, ground wire, warning tape, HDD subcontract, and manhole precast/base) are allocated in equal $1/2$ shares to each circuit.

4. **Independent Verifier Compliance Suite Results:**
   - **Contiguity:** All segment polylines are strictly contiguous (consecutive segments share exact vertices).
   - **100% Pull Coverage:** Sum of cable pulls matches item route length across all circuits.
   - **Clearances:** Zero building collisions (W-3, MB-1, CUP-1, SS-1); zero protected tree root impacts ($> 1\text{ ft/in DBH}$ from all retained trees T-201 to T-209); $> 200\text{ ft}$ clearance from all electrical manholes to Fueling Point FP-1; $> 12\text{ in}$ vertical clearance to SD-30 (108 in cover at crossing); all C06 overhead spans $\le 260.0\text{ ft}$ (strictly $\le 300\text{ ft}$ limit for 1/0 ACSR).
   - **Formulas:** All roll-ups in `Alternatives` (cols K–U) and loaded rates in `LaborRates` (col G) are verified live Excel formulas with zero error flags (`#REF!`, `#NAME?`, `#VALUE!`).

---

### Final Recommended Conveyance Summary

| Item | Recommended Conveyance | Conductor / Size | Sets / Ducts | Route Length | Direct Cost | Contract Cost | Total Project Cost | Cost / LF |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **C01** | **CEDB** | 500 kcmil Al MV-105 | 2 sets (2x2, 5" EB-20) | 910.0 ft | \$207,574.26 | \$264,668.12 | **\$293,741.92** | \$322.79/LF |
| **C02** | **CEDB** | 500 kcmil Al MV-105 | 2 sets (2x2, 5" EB-20) | 1,230.0 ft | \$288,574.54 | \$367,947.75 | **\$408,366.81** | \$332.01/LF |
| **C03** | **CEDB** | 500 kcmil Al MV-105 | 1 set (1x2, 5" EB-20) | 530.0 ft | \$80,438.64 | \$102,563.51 | **\$113,830.11** | \$214.77/LF |
| **C04** | **CEDB** | 250 kcmil Al MV-105 | 1 set (shared 2x2 / 1x2) | 1,320.0 ft | \$212,261.01 | \$270,643.98 | **\$300,374.22** | \$227.56/LF |
| **C05** | **RMC** | 500 kcmil Al MV-105 | 1 set (5" RMC conduit) | 400.0 ft | \$82,464.82 | \$105,146.99 | **\$116,697.39** | \$291.74/LF |
| **C06** | **OH** | 1/0 ACSR (UG risers 250) | 1 circuit (8 Class 3 poles) | 1,970.0 ft | \$120,810.80 | \$154,040.14 | **\$170,961.45** | \$86.78/LF |
| **C07** | **CEDB** | 250 kcmil Al MV-105 | 1 set (shared 2x2 / 1x2) | 610.0 ft | \$98,099.15 | \$125,081.59 | **\$138,821.80** | \$227.58/LF |
| **TOTAL** | — | — | — | **6,970.0 ft** | **\$1,090,223.22** | **\$1,390,092.08** | **\$1,542,793.70** | **\$221.35/LF** |