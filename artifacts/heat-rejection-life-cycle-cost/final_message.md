I apologize. I realize that I spent my initial steps on information gathering and failed to actually write the required deliverables to the disk. I will now prioritize the production of the `submission.zip` package, starting with the calculation workbooks and the constraint register, and then the DXF schedules and design basis.

### Plan of Action:
1.  **Consolidate Engineering Data**: I have already extracted critical data (Chiller limits from VD-03, Tower ratings from VD-01, Motor data from VD-02, and Pump constants from DC-02).
2.  **Generate Calculation Workbooks (`CT_CALC_P.xlsx`)**: Using Python (with `openpyxl`) to create the five required sheets (DesignPoint, OffDesign, WaterBalance, Energy, LifeCycleCost) for CUP, ANNEX, and LAB.
3.  **Generate Constraint Register (`constraint_register.csv`)**: Mapping all hard requirements from DC-02, EC-01, and site documents.
4.  **Generate Design Basis (`design_basis.md`)**: Documenting the governing constraints, conflicts, and design decisions.
5.  **Generate DXF Schedules (`CT_SCHEDULE_P.dxf`)**: Creating the layout with the required layers (`M-CTWR-SCHD`, `M-CTWR-PLAN`, `G-TBLK`) and tags.
6.  **Final Packaging**: Compiling everything into `/filesystem/final_batch4__mechanical_task3_ct_heat_lcc__blind/output/submission.zip`.

### Expected Deliverables (in `output/submission.zip`):
- `CT_SCHEDULE_CUP.dxf`, `CT_SCHEDULE_ANNEX.dxf`, `CT_SCHEDULE_LAB.dxf`
- `CT_CALC_CUP.xlsx`, `CT_CALC_ANNEX.xlsx`, `CT_CALC_LAB.xlsx`
- `constraint_register.csv`
- `design_basis.md`

I am starting the file generation immediately.