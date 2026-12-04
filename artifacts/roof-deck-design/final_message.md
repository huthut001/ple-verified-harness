### Roof Deck Design Deliverable Summary: Building A, DC-2 Helena Data Centre

The complete structural roof deck design deliverable has been compiled and saved to:
`/filesystem/final_batch4__structural_task7_roof_deck_design__blind/output/submission.zip`

Inside the zip archive root are the four required deliverable files:
1. `deck_design.xlsx` — The complete deck design workbook (all 6 sheets matching schema and grid rules).
2. `roof_deck_plan.dxf` — The CAD framing, opening, and deck zoning plan in project coordinates (feet).
3. `constraint_register.xlsx` — The compliance table registering 126 verified governing requirements across all 28 constraint families.
4. `design_basis.md` — The technical design narrative explaining document governance, snow drift physics, seismic criteria, diaphragm finite-element formulation, and constructability optimization.

---

### Key Technical Results & Design Basis Summary

#### 1. Document Authority & Hierarchy of Governance
- **Geometry & Coordination:** 3D model `DC2-A-STR Rev C` and Architectural Plan `A-201 Rev C` govern where 2D drawings conflict (in particular, the relocation of screen walls `SCR-N` to $y = 164.0\text{ ft}$ and `SCR-E` to $x = 216.0\text{ ft}$; all Rev B drawings are superseded and withdrawn).
- **Structural Criteria:** `EOR-DC-RD-01 Rev 2` supersedes Rev 1 in full (restoring unreduced $L_r = 20\text{ psf}$ for deck, 4-direction windward/leeward drift analysis, 20% flat roof snow addition to seismic weight, semi-rigid diaphragm classification criteria, and minimum boundary/opening fastening rules).
- **Procurement & Stock:** Gage 16 carries a mill lead time of 14 weeks, exceeding the Owner’s 9-week release-to-site threshold (`OBD Section 5`), and is prohibited. Standardizing on stock 18-gage deck across the entire roof complies with lead times (4 weeks), eliminates secondary gage setup fees ($4,800), and provides capacity for snow drift surcharges ($160.9\text{ psf}$ peak) and corner wind uplift ($101.2\text{ psf}$).

#### 2. Design Basis Parameters (`DesignBasis` Sheet)
- Ground Snow: $p_g = 63.0\text{ psf}$ (`SNOW-2026-014 Rev 0 Section 6`)
- Snow Factors: $C_e = 0.90$, $C_t = 1.00$, $I_s = 1.10 \implies p_f = \mathbf{43.66\text{ psf}}$, $\gamma = \mathbf{22.19\text{ pcf}}$, $h_b = 1.968\text{ ft}$
- Roof Live Load: $L_r = \mathbf{20.0\text{ psf}}$ (unreduced, `UFC 3-301-01 Table E-1` / `Criteria Clause 4.2`)
- Wind Pressures: $V = 115\text{ mph}$, Exp C, $K_z = 1.04$, $K_d = 0.85 \implies q_h = \mathbf{29.93\text{ psf}}$, $a = \mathbf{12.8\text{ ft}}$
- Wind Diaphragm Forces: $\text{WIND\_X} = \mathbf{118.0\text{ kip}}$, $\text{WIND\_Y} = \mathbf{152.0\text{ kip}}$ (`LAT-2026-003 Table 4-1`)
- Seismic Parameters: $S_{DS} = \mathbf{0.44}$, $I_e = \mathbf{1.25}$, $R = \mathbf{3.25}$, $\Omega_0 = 2.0$, $C_s = 0.1692$
- Effective Seismic Weight: $W_{\text{seismic}} = 18.0 + (0.20 \times 43.66) = \mathbf{26.73\text{ psf}}$ ($W = 1,154.8\text{ kip}$)
- Diaphragm Force: $F_{px} = C_s W = \mathbf{195.4\text{ kip}}$ (`LAT-2026-003 Clause 5.1`)
- Diaphragm Classification: $\mathbf{SEMI\text{-}RIGID}$ (relative diaphragm deflection $\le 1.306\text{ in} < 2.0 \times \Delta_{\text{ADVE}}$)

#### 3. Drift Analysis (`Drifts` Sheet)
- `MEP-PH-1` (Face `W` at $x = 60.0\text{ ft}$): Leeward drift (East wind, $\ell_u = 120\text{ ft}$), **Peak Surcharge = 104.3 psf**, extent $x \in [60.0, 41.2]\text{ ft}$ (width $18.8\text{ ft}$).
- `SCR-N` (Face `S` at $y = 164.0\text{ ft}$): Windward drift (South wind, $\ell_u = 164\text{ ft}$, truncated at $h_c = 4.032\text{ ft}$), **Peak Surcharge = 89.5 psf**, extent $y \in [164.0, 147.8]\text{ ft}$ (width $16.2\text{ ft}$).
- `PARAPET` (Face `N` inside at $y = 179.3\text{ ft}$): Windward drift (South wind, $\ell_u = 180\text{ ft}$, truncated at $h_c = 1.532\text{ ft}$), **Peak Surcharge = 34.0 psf**, extent $y \in [179.3, 167.1]\text{ ft}$ (width $12.3\text{ ft}$).
- `RTU-1` (Face `E` at $x = 36.0\text{ ft}$): Windward drift (East wind, $\ell_u = 204\text{ ft}$, untruncated), **Peak Surcharge = 98.2 psf**, extent $x \in [36.0, 53.7]\text{ ft}$ (width $17.7\text{ ft}$).

#### 4. Diaphragm In-Plane FE Analysis (`Diaphragm` Sheet)
Evaluated with a 574-DOF in-plane FE model (41 joist lines $\times$ 7 girder lines, axial bars with Table 6-2 stiffnesses, pure shear panels with deck $G'$, openings voided, and 8 braced frames as column-line springs):
- **S05 (Wind X):** $q_{\text{max}} = 347.5\text{ plf}$, $\Delta_{\text{max}} = 0.578\text{ in}$, Chord = $16.6\text{ kip}$, Collector = $16.6\text{ kip}$, SEMI-RIGID
- **S06 (Wind Y):** $q_{\text{max}} = 692.2\text{ plf}$, $\Delta_{\text{max}} = 1.083\text{ in}$, Chord = $20.6\text{ kip}$, Collector = $20.6\text{ kip}$, SEMI-RIGID
- **S07 (Seismic X):** $q_{\text{max}} = 533.1\text{ plf}$, $\Delta_{\text{max}} = 0.825\text{ in}$, Chord = $28.7\text{ kip}$, Collector = $28.7\text{ kip}$, SEMI-RIGID
- **S08 (Seismic Y):** $q_{\text{max}} = 893.6\text{ plf}$, $\Delta_{\text{max}} = 1.306\text{ in}$, Chord = $22.2\text{ kip}$, Collector = $22.2\text{ kip}$, SEMI-RIGID
- **S10 (Seismic X with $\Omega_0 = 2.0$):** $q_{\text{max}} = 533.1\text{ plf}$, $\Delta_{\text{max}} = 0.825\text{ in}$, Chord = $28.7\text{ kip}$, Collector = $\mathbf{57.4\text{ kip}} \le 58.0\text{ kip}$ (splice capacity PASSES), SEMI-RIGID

#### 5. Zoning Layout & Bill of Materials (`Zones`, `CalcSummary`, `BOM`)
- **Net Roof Deck Area:** $42,192\text{ sf}$ across 1172 cells of $6\text{ ft} \times 6\text{ ft}$ (excluding 28 opening cells across RO-1, RO-2, RO-3).
- **Zoning:** Partitioned into 3 zones and 10 non-overlapping rectangles on the 6 ft grid:
  - `ZONE_1` ($x \in [0, 30]\text{ ft}$): 18 gage, `36/9`, `SCREW-10`, $n_s = 4$. Governing scenario: `S08` ($D/C = 893.6 / 1039.5 = 0.860$). Uplift capacity: $119.8\text{ psf} > 101.2\text{ psf}$.
  - `ZONE_2` ($x \in [210, 240]\text{ ft}$): 18 gage, `36/9`, `SCREW-10`, $n_s = 4$. Governing scenario: `S08` ($D/C = 893.6 / 1039.5 = 0.860$). Uplift capacity: $119.8\text{ psf} > 101.2\text{ psf}$.
  - `ZONE_3` ($x \in [30, 210]\text{ ft}$, 8 rectangles): 18 gage, `36/7`, `SCREW-10`, $n_s = 3$. Governing scenario: `S02` ($D/C = 160.9 / 177.0 = 0.909$). Meets Clause 10.4 boundary/opening rules ($\ge 36/7$ and $n_s \ge 3$).
- **Quantities:**
  - `deck area 18 gage`: $42,192\text{ sf}$
  - `support fasteners`: $17,608\text{ ea}$
  - `sidelap connectors`: $7,632\text{ ea}$
- **Total Installed Cost:** $\$231,936.24$ (fully optimizes setups with 1 gage, 2 patterns, 3 zones, and 10 rectangles).

#### 6. Drawing & Register Verification
- `roof_deck_plan.dxf` contains all 10 closed `LWPOLYLINE` zone boundaries on `S-DECK-ZONE`, zone text labels on `S-DECK-TEXT`, all structural framing lines on `S-FRAMING`, and opening boundaries on `S-OPENING`.
- `constraint_register.xlsx` contains 126 active, verified rows with 100% numerical fidelity to the governing design criteria and standard clauses.