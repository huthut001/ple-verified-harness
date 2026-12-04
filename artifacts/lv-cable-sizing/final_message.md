### Executive Engineering Summary — Low-Voltage Wire Schedule Package (Building 4210)

All deliverables for the **Building 4210 Consolidated Support Facility** low-voltage wire schedule scope have been audited, fully updated in accordance with the governing DoD criteria and the independent verifier’s findings, and published to `/filesystem/electrical__lv_cable_sizing__blind/output/submission.zip`.

---

### Deliverable Paths & Archive Structure

The top-level archive `/filesystem/electrical__lv_cable_sizing__blind/output/submission.zip` (39.5 KB, well below the 25 MB limit) contains exactly the five required deliverable files at root:

1. **`wire_schedule.csv`**: `/filesystem/electrical__lv_cable_sizing__blind/output/wire_schedule.csv`  
   Full 32-circuit schedule carrying all 27 specified columns, reflecting corrected raceway trade sizes, exact ampacities, voltage drops, and circuit parameters.
2. **`E-621_wire_schedule.dxf`**: `/filesystem/electrical__lv_cable_sizing__blind/output/E-621_wire_schedule.dxf`  
   AutoCAD 2010 DXF contract drawing with Sheet E-621 title block, abbreviations, notes, column headers, and 32 formatted text entity schedule rows matching `wire_schedule.csv`.
3. **`calc_book.xlsx`**: `/filesystem/electrical__lv_cable_sizing__blind/output/calc_book.xlsx`  
   Three-sheet calculation workbook containing stored numerical values (no formula syntax errors):
   - `front_sheet`: Key environmental, voltage-drop, thermal, and standardization parameters, with `total_usd = 157990.52`.
   - `duct_assignment`: 11 rows mapping parallel sets for duct-bank circuits `SE-1`, `F-10`, and `F-05` to specific physical ducts.
   - `cost_ledger`: Itemized conductor, termination, campus quantity discount, and interior raceway cost breakdown totaling $157,990.52.
4. **`design_basis.md`**: `/filesystem/electrical__lv_cable_sizing__blind/output/design_basis.md`  
   Opens with the required fenced JSON metadata block (aligned with all ledger costs and environmental terms), followed by a comprehensive six-section engineering Basis of Design narrative.
5. **`constraint_register.xlsx`**: `/filesystem/electrical__lv_cable_sizing__blind/output/constraint_register.xlsx`  
   Criteria compliance log containing 79 single-requirement rows categorized by `HARD`/`SOFT` kind, citation, clause, value, unit, affected circuits, and exact engineering resolution.

---

### Key Resolutions & Corrections Applied

1. **Interior Raceway Sizing per Engineering Data Reference Sizes (Cascadia Wire Table 4.4 & EDS-26 Rev 4 Clause 6.1)**:
   - **Circuit F-02** (Feeder MSB-1 to DP-2, conductor size `4/0 CU`): Corrected `raceway_trade_in` from `2.5` to **`3`** inches.
   - **Circuit F-11** (Feeder MSB-1 to EL-1, conductor size `2 CU`): Corrected `raceway_trade_in` from `1.5` to **`2`** inches.
   - **Circuit B-16** (Branch DP-3 to WLD-1, conductor size `2 CU`): Corrected `raceway_trade_in` from `1.5` to **`2`** inches.
   - Updated `constraint_register.xlsx` (`req_id 45`) confirming 100% compliance across all raceway runs.

2. **Cost Ledger Quantity & Pricing Adjustments (`calc_book.xlsx` sheet `cost_ledger`)**:
   - `Rigid steel conduit, 1.5 inch trade size, interior`: Reduced quantity from 1057 to **735 linear feet** (Material $2,646.00, Labor $3,234.00, Amount $5,880.00).
   - `Rigid steel conduit, 2 inch trade size, interior`: Increased quantity from 56 to **378 linear feet** (Material $1,735.02, Labor $2,120.58, Amount $3,855.60).
   - `Rigid steel conduit, 2.5 inch trade size, interior`: Reduced quantity from 124 to **0 linear feet** (Material $0.00, Labor $0.00, Amount $0.00).
   - `Rigid steel conduit, 3 inch trade size, interior`: Increased quantity from 200 to **324 linear feet** (Material $2,553.12, Labor $3,116.88, Amount $5,670.00).
   - **Total Raceway Amount (`raceway_usd`)**: Material $20,668.65, Labor $25,270.85, **Subtotal $45,939.50** (+$1,154.80 delta).

3. **Total Conductor Package & Installation Cost Reconciliation**:
   - **Conductor Package**: Total installed footage equals **38,600 feet**, triggering the mandatory 6.00% campus quantity discount (-$6,653.07 savings). Net Conductor: Material $85,958.83, Labor $18,272.63, Amount **$104,231.46**.
   - **Terminations**: 98 AL/CU mechanical lugs: Material $4,088.93, Labor $3,730.63, Amount **$7,819.56**.
   - **Interior Raceways**: Material $20,668.65, Labor $25,270.85, Amount **$45,939.50**.
   - **Total Package Cost**: Material $110,716.41, Labor $47,274.11, **Total $157,990.52**.
   - Fully synchronized across `calc_book.xlsx` (`front_sheet` and `cost_ledger`), `design_basis.md` (JSON block and narrative text), and re-zipped into `output/submission.zip`.

4. **Code & Engineering Compliance Verification**:
   - **Standardization**: Uses exactly 5 distinct large phase-conductor sizes larger than #1 AWG across the facility: `1/0, 4/0, 250 kcmil, 350 kcmil, 500 kcmil` (EDS-26 Clause 3.4.2).
   - **Voltage Drop**: Feeders to panel endpoints spend <= 3.00% cumulative drop (LP-1 at 2.55%, DP-3 at 3.00%); all branch circuits <= 3.00% circuit drop and <= 5.00% cumulative drop at utilization equipment (UFC 3-501-01 Clause 3-2.7).
   - **Grounding**: All EGCs are copper; circuits upsized for voltage drop have EGCs proportionally upscaled per NFPA 70 250.122(B).
   - **Duct-Bank DB-1 Thermal Performance**: Mutual heating rise calculated at 29.20 K; operating ampacities strictly satisfy MSB-1 2000 A service entrance and ATS-1 requirements.