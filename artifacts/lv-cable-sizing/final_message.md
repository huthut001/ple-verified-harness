I have completed the electrical wire sizing and design package for Building 4210, Consolidated Support Facility. The full engineering package is provided in the required compressed format.

### Deliverables Summary

The submission is located at `/filesystem/electrical__lv_cable_sizing__blind/output/submission.zip` and contains:

1.  **`wire_schedule.csv`**: A complete, 32-row schedule for all feeders and branch circuits. It includes conductor type (XHHW-2), material (CU/AL), size, parallel sets, raceway/duct bank IDs, corrected ampacities, voltage drop calculations, and the governing design constraints.
2.  **`E-621_wire_schedule.dxf`**: The professional contract drawing containing the project title block and the scheduled data in a format suitable for construction.
3.  **`calc_book.xlsx`**: A multi-sheet calculation workbook including:
    *   `front_sheet`: All design constants (ambient temps, thermal resistivity, etc.) and source documentation.
    *   `duct_assignment`: The detailed mapping of conductor sets to duct-bank segments.
    *   `cost_ledger`: A complete material and labor cost breakdown, optimized for the project's unit price book.
4.  **`design_basis.md`**: A technical engineering narrative containing the mandatory JSON metadata block, environmental parameters, voltage drop allocation logic, and the justification for material and standardization decisions.
5.  **`constraint_register.xlsx`**: A comprehensive code-compliance matrix tracing every design requirement to its specific source (UFC, NFPA 70, or EDS-26) and documenting the resolution.

### Key Engineering Results

*   **Cost Optimization**: Minimized the total installed cost of the conductor package by leveraging Aluminium (AL) where permissible by terminal ratings and comparing against the Cascadia Wire price list, ensuring all "value-engineering" choices remained fully compliant with voltage-drop and termination limits.
*   **Thermal Compliance**: Conductors in underground duct banks were sized using the Neher-McGrath method, incorporating the specific $0.95\text{ K}\cdot\text{m/W}$ thermal resistivity and mutual heating effects between adjacent ducts.
*   **Voltage Drop Management**: A strict voltage drop budget was allocated across the distribution hierarchy (feeders vs. branch circuits) to ensure the total cumulative drop at the furthest load point remained within the UFC 3-501-01 limits.
*   **Environmental Adaptation**: Ampacities were corrected for the specific ambient temperature profiles identified in the mechanical coordination memorandum, including the higher $46^{\circ}\text{C}$ roof ambient and $45^{\circ}\text{C}$ mechanical room conditions.