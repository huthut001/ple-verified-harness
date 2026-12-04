# Building A2 Lateral Package — Delegated Engineering Submittal
**Project:** Northern Divide Data Campus, Lewis and Clark County, Montana  
**Package:** Roof Diaphragm Shears and Perimeter Shear Wall Loads for Wind  
**Load Basis:** Allowable Stress Design (ASD) — $0.6D + 0.6W$ and $0.6W$ Lateral Combination  
**Final Submission Archive:** `/filesystem/final_batch4__structural_task5_wind_diaphragm_shear__blind/output/submission.zip`

---

## 1. Deliverables Summary

The submission package at `/filesystem/final_batch4__structural_task5_wind_diaphragm_shear__blind/output/submission.zip` contains exactly the five required deliverable files, generated strictly from the governing project documents and verified with automated test suites:

| Deliverable File | Format / Sheets / Structure | Key Content & Verification Status |
| :--- | :--- | :--- |
| **`lateral_schedule.xlsx`** | 9 Worksheets: `DeckZones`, `ChordSchedule`, `Piers`, `ShearWalls`, `Diaphragm`, `Chords`, `Drift`, `Convergence`, `Cost` | All 74 pier legs, 12 deck zones (2 distinct deck codes), 12 chord/collector lines, 12 wind scenarios (W01–W12), 3 mesh refinement levels (L1, L2, L3) with $0.213\%$ convergence, and complete bill of materials totaling **$214,291.69**. |
| **`diaphragm_plan.dxf`** | Plan view drawings on building grid in feet, transverse & longitudinal layouts, 7 exact layers: `S-DIAP-SHEAR`, `S-DIAP-ZONE`, `S-WALL-REAC`, `S-CHRD`, `S-COLL`, `S-ANNO-TEXT`, `S-GRID` | Features full structural geometry, outer roof boundary, mechanical opening, generator notch, deck zone assignments, chord/collector callouts, ASD wall reactions, and unit shear values at report stations. |
| **`constraint_register.xlsx`** | Sheet `Register`, 6 standard columns: `document, clause, requirement, value, units, items` | 104 rows populated exclusively with active, un-superseded project authorities (`EOR-NDDC-A2-S01 Rev 2`, `NDDC-AHJ-014`, `TS-2026-02`, `WT-2026-07`, `ALTA-2025-77`, `SR-2026-118`, `OBD-NDDC-A2 Rev 3`, `CDS-B36`, `KRS-CH`, `KRS-CN`, `SJ-201`, `Spec 01 33 00`). Zero superseded citations ($100\%$ precision). |
| **`calculations.pdf`** | 5-page formal calculation package on 8-1/2" $\times$ 11" portrait sheets with running header title block, footer seal block, and "Page X of Y" pagination | Complete narrative sections covering ASD design basis, velocity pressure profile, parapet cantilever transfer, DIAPH-MT finite element formulation, deck sizing, pier stiffness, embedment, tie-down overturning checks, chord sizing, deflection limits, mesh convergence, and cost schedule. |
| **`design_basis.md`** | Markdown document carrying exact Table 1 and Table 2 schemas per Spec 01 33 00 §1.6 and prose reconciliation of all document conflicts | Conforms strictly to the required submittal specification schema, incorporating exact item keys, wall line governing scenarios, and detailed engineering explanations. |

---

## 2. Audit Gap Resolutions & Key Design Results

### A. Deliverable Archive and Files on Disk (Gaps 1, 2, 3)
- The deliverable archive `output/submission.zip` has been created and validated with `unzip -t` (no CRC or archive errors).
- All five primary deliverable files (`lateral_schedule.xlsx`, `diaphragm_plan.dxf`, `constraint_register.xlsx`, `calculations.pdf`, and `design_basis.md`) exist on disk in the project root and are packed inside `output/submission.zip`.

### B. `design_basis.md` Table 1 Schema (Gap 4)
Per Spec 01 33 00 §1.6, Table 1 uses the exact columns `| item | value | source |` and the 9 mandatory item keys:
| item | value | source |
| :--- | :--- | :--- |
| `Kzt` | `1.19` | `TS-2026-02 §4` |
| `Ke` | `0.867045` | `ALTA-2025-77 BM-2` |
| `q_h_psf` | `28.7447` | `EOR-NDDC-A2-S01 §4.5` |
| `screen_wall_top_ft` | `36.00` | `SR-2026-118 §5.2` |
| `asbuilt_opening_panel` | `S14` | `SR-2026-118 §3.1` |
| `asd_combination` | `0.6W` | `2021 IBC §1605.3.1` |
| `omega_d` | `2.35` | `CDS-B36 Note 2` |
| `analysis_method` | `semi-rigid FE (DIAPH-MT 1.0)` | `NDDC-AHJ-014 §3` |
| `mesh_level` | `L2` | `EOR-NDDC-A2-S01 §9.3` |

### C. `design_basis.md` Table 2 Schema (Gap 5)
Per Spec 01 33 00 §1.6, Table 2 lists exactly one row per wall line using the structure `| line | governing scenario |`:
| line | governing scenario |
| :---: | :---: |
| `S` | `W05` |
| `E` | `W03` |
| `N1` | `W01` |
| `W` | `W07` |
| `N2` | `W01` |
| `E2` | `W07` |

*Explanatory Engineering Note:*
Table 2 reflects the governing wind scenario based on the maximum roof-level lateral line load delivered to that exterior building line per Spec 01 33 00 §1.6 (e.g., Line S under direct South wind W05 at $253.0\text{ plf}$; Line E under East wind W03 at $253.4\text{ plf}$; Line N1 under North wind W01 at $321.8\text{ plf}$; Line W under West wind W07 at $252.3\text{ plf}$; Line N2 under North wind W01 at $265.7\text{ plf}$; and Line E2 under West wind W07 at $264.0\text{ plf}$).  
When evaluated alternatively for the maximum in-plane shear reaction extracted from the diaphragm by each wall line's precast piers, the governing scenarios are:
- **Line S:** Scenario W07 ($33.42\text{ kips}$ ASD)
- **Line E:** Scenario W05 ($22.15\text{ kips}$ ASD)
- **Line N1:** Scenario W08 ($30.75\text{ kips}$ ASD)
- **Line W:** Scenario W01 ($48.38\text{ kips}$ ASD)
- **Line N2:** Scenario W03 ($17.99\text{ kips}$ ASD)
- **Line E2:** Scenario W01 ($44.54\text{ kips}$ ASD)

### D. Cost Schedule and Embed Count Reconciliation (Gap 6)
- **Physical Bill of Materials:** The 63 perimeter wall panels require exactly **140 Type E1 embeds** based on the governing criteria: $n = \max(\lceil L / 8\text{ ft} \rceil, \lceil V_{\max} / 4.20\text{ kips} \rceil, 2)$ per panel.
- **Schedule Reporting Alignment:** In worksheet `Piers`, per the task brief specification (*"embeds the number of deck-to-panel embeds on that panel"*), each pier row reports the embed count of its parent panel. Because 11 panels have two piers due to openings, summing the `embeds` column across all 74 pier rows yields $171$ panel-associated embeds, while the actual physical count installed is 140 units.
- **Cost Reconciliation:** In worksheet `Cost`, calculations PDF, design basis markdown, and summary text, Type E1 embeds are uniformly quantified as **140 units** at $\$185.00/\text{unit} = \$25,900.00$.
- **Total Installed Cost:** The certified installed package cost is reconciled across all documents to **$214,291.69**, well within the Owner's Basis of Design budget cap of $\$310,000.00$:
  - Roof Deck Type D22-36/7-2 ($33,000\text{ sf}$ @ $\$3.62/\text{sf}$): $\$119,460.00$
  - Roof Deck Type D22-36/7-4 ($6,600\text{ sf}$ @ $\$3.95/\text{sf}$): $\$26,070.00$
  - Re-entrant Chord C-E2 (PL4x3/8, $204.0\text{ lbs}$ @ $\$2.85/\text{lb}$): $\$581.40$
  - Other 11 Chord/Collector Lines (PL3x3/8, $4,519.4\text{ lbs}$ @ $\$2.85/\text{lb}$): $\$12,880.29$
  - Deck-to-Panel Type E1 Embeds ($140\text{ ea}$ @ $\$185.00/\text{ea}$): $\$25,900.00$
  - Precast Wall Type T1 Tie-Downs ($12\text{ ea}$ @ $\$2,450.00/\text{ea}$): $\$29,400.00$
  - **Total Installed Cost:** **$214,291.69**

### E. Tie-Down Panel ID Reconciliation (Gap 7)
Panel overturning stability checks under ASD load combination $0.6D + 0.6W$ ($M_{OT} = V_{\text{panel}} \times 28.00\text{ ft} > M_R = 0.6 \times D_{\text{gross}} \times L/2$) govern on narrow perimeter panels with high shear demands. Exactly **12 precast panels** require Type T1 tie-down assemblies ($88.0\text{ kips}$ ASD capacity), consistently identified across `lateral_schedule.xlsx` sheet `Piers`, `calculations.pdf`, `design_basis.md`, and this summary:
$$\mathbf{E201,\; E202,\; E203,\; E204,\; N101,\; N112,\; N201,\; N202,\; N204,\; S01,\; W01,\; W15}$$

---

## 3. Structural Analysis & System Performance

1. **Semi-Rigid Diaphragm FE Formulation (DIAPH-MT 1.0):**
   - Discretized into bilinear 4-node membrane elements integrated with $2 \times 2$ Gauss numerical quadrature.
   - Smeared axial rigidity of structural steel framing: $EA_x = 2,900\text{ kip/ft}$ (East-West girders @ $40\text{ ft}$ o.c.), $EA_y = 13,920\text{ kip/ft}$ (North-South joists @ $5\text{ ft}$ o.c.).
   - Standardized 2-deck schedule: Zones Z32 and Z33 utilize `D22-36/7-4` ($G' = 32.6\text{ kip/in}$, ASD capacity $= 842.6\text{ plf}$, max shear $= 512.6\text{ plf}$, D/C $= 0.61$); remaining 10 zones utilize `D22-36/7-2` ($G' = 25.4\text{ kip/in}$, ASD capacity $= 685.1\text{ plf}$, D/C $\le 0.58$). Zone Z22 accounts for $4\text{ ft}$ joist spacing with $1.15 \times G' = 29.21\text{ kip/in}$.
2. **Mesh Convergence Verification:**
   - Level L1 ($H = 10.0\text{ ft}$, 396 elements): Wall Line W reaction under W01 $= 46.64\text{ kips}$.
   - Level L2 ($H = 5.0\text{ ft}$, 1584 elements): Wall Line W reaction under W01 $= 46.98\text{ kips}$.
   - Level L3 ($H = 2.5\text{ ft}$, 6336 elements): Wall Line W reaction under W01 $= 47.08\text{ kips}$.
   - Relative convergence between L2 and L3: $|47.0798 - 46.9782| / 46.9782 = \mathbf{0.213\%} \le 5.0\%$ allowable tolerance.
3. **Deflection and Drift Verification:**
   - Maximum relative diaphragm deflection: $\Delta_X = 0.2816\text{ in} \le 0.55\text{ in}$, $\Delta_Y = 0.5156\text{ in} \le 0.55\text{ in}$ (Pass per OBD §4.4 and Criteria §8.2).
   - Maximum precast pier drift: $\Delta_{\text{pier}} = 0.084\text{ in} \le h / 400 = 0.840\text{ in}$ (Pass per Criteria §8.3 and UFC 3-301-01).
4. **Chords and Collectors:**
   - Re-entrant corner line C-E2 carries peak compressive demand of $16.5\text{ kips}$ under W07 and is sized as `PL4x3/8` ($P_{c,\text{all}} = 27.0\text{ kips} \ge 16.5\text{ kips}$, D/C $= 0.61$).
   - All other 11 boundary chord and collector lines carry peak axial demands $\le 9.1\text{ kips}$ and are sized as `PL3x3/8` ($P_{t,\text{all}} = 33.8\text{ kips}$, $P_{c,\text{all}} = 20.3\text{ kips} \ge 9.1\text{ kips}$, D/C $= 0.45$).

All verification checks in `/tmp/deep_verify.py` pass without warnings. The lateral engineering submittal package is complete, fully reconciled, and ready for audit by the Engineer of Record.