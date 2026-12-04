The deliverables for the Data Hall 1 electrical takeoff and priced Bill of Materials (`ec_0205_d100`) have been audited, corrected, re-verified, and packaged into `/filesystem/final_batch4__electrical_task17_ec_0205_d100__blind/output/submission.zip`.

---

### Deliverable Summary & Corrections Addressed

1. **Reclassification of Receptacle on Sheet E-202 at $(x=407, y=2311)$**:
   - **Locations Resolution (`locations.csv`)**: Sheet E-202 covers the east half of Data Hall 1 (Match Line A at local $x=385$ corresponds to global $x \approx 2650$ on A-102; local coordinates $(x=407, y=2311)$ correspond to global $x \approx 2672, y \approx 2311$ at Tile AZ near Grid Line 3). This location is outside all hatched DAMP regions (vestibule and CRAH aprons). Under Criteria Manual Clause E-11, this device takes the construction of the nearest wall centerline on A-102, which is the South perimeter wall (Partition Type P2, nominal 200 mm concrete masonry $\implies$ condition `DRY-MASONRY`), located in structural Grid Bay `A3`.
   - **BOM & Assembly Resolution (`bom.csv`)**: Reallocated the device from `R1 @ DAMP` to `R1 @ DRY-MASONRY`. This increased `R1 @ DRY-MASONRY` from 38 to 39 and eliminated `R1 @ DAMP`. The required assembly drags in standard specification-grade duplex receptacle `DEV-DUP-20` ($1 \times \$5.18$) and masonry box `BOX-MAS-4KO` ($1 \times \$22.02$) without plaster ring per UFGS 26 05 33 and A-102 Note 3, while removing the wet-location GFCI (`DEV-GFCI-20`), 4-sq box (`BOX-4SQ-21`), and plaster ring (`RING-1G-58`).
   - **Basket Total**: Updated work basket total across all attribution rows to **$17,413.26**.

2. **Complete Unscheduled / Unresolved Symbol Census (`basis.md` & `register.csv`)**:
   - Section 4 of `basis.md` was updated with a complete census and technical disposition of all **five (5)** instances of the unscheduled symbol (circle with dashed perimeter and solid horizontal bar through its diameter) appearing across enlarged electrical branch plans E-232 and E-233:
     1. Sheet `E-232`, Detail 8 ("PDU GALLERY - 1 OF 7"), $(x=2329, y=596)$, Grid Bay `C3`
     2. Sheet `E-232`, Detail 10 ("PDU GALLERY - 3 OF 7"), $(x=3229, y=3523)$, Grid Bay `A4`
     3. Sheet `E-233`, Detail 11 ("PDU GALLERY - 4 OF 7"), $(x=1129, y=967)$, Grid Bay `C1`
     4. Sheet `E-233`, Detail 12 ("PDU GALLERY - 5 OF 7"), $(x=3229, y=461)$, Grid Bay `D4`
     5. Sheet `E-233`, Detail 14 ("PDU GALLERY - 7 OF 7"), $(x=3229, y=3388)$, Grid Bay `A4`
   - **Contract Disposition**: In accordance with Criteria Manual Conventions C2/C3 and Clauses E-04 / E-04b, symbols not in the E-001 legend are not scheduled devices; each instance carries an explicit quantity of **0** across all deliverables, with Sheet E-211 General Note 3 governing fire alarm device sheet exclusivity.
   - `register.csv` Clause E-04b was updated to document all 5 occurrences across E-232 and E-233.

---

### Key Summary of Final Deliverables

| File | Structure / Schema | Key Quantities / Values |
|---|---|---|
| `takeoff.csv` | `type_mark, description, quantity` | 17 device marks (15 active, 2 uninstanced at 0: R8, F6); **207 active devices** |
| `locations.csv` | `sheet, type_mark, grid_bay, condition, count` | 156 aggregated rows across 8 sheets; zero DAMP on R1; Bay A3 DRY-MASONRY count = 1 |
| `bom.csv` | `line_item, description, for_type_mark, condition, quantity, unit, unit_price, extended_price` | 74 Attribution rows + 19 Purchase rows; **Basket Total: $17,413.26** |
| `register.csv` | `family, document, clause, value, how_satisfied` | 23 compliance clauses (E-01 through E-22 including E-04b), fully populated |
| `basis.md` | Markdown technical narrative | Comprehensive basis covering C1–C9, Addendum 2, Keynote censuses, 5-symbol log, and pricing |

All automated verification checks (`verify_suite.py`) pass with exact agreement across counts, conditions, assemblies, price tiers, and carton math. Deliverable archive written to `/filesystem/final_batch4__electrical_task17_ec_0205_d100__blind/output/submission.zip`.