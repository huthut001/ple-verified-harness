### Delegated Lateral Design Package — Building B, Continental Divide Data Center

The lateral load path delegated design package for **Building B** has been completed, verified against the project documents and governing codes (ASCE/SEI 7-22, ACI 318-19, AISC 360-16, AISI S310), and assembled into `/filesystem/final_batch4__structural_task6_seismic_diaphragm_shear__blind/output/submission.zip`.

---

### Deliverable Contents in `output/submission.zip`

The submission archive contains exactly the five required deliverable files at the archive root:

| Deliverable File | Format / Size | Description & Key Contents |
|---|---|---|
| `design_record.json` | JSON (7.6 KB) | Complete machine-readable record covering seismic basis, as-built piers/openings, deck zone patterns, chord/collector members, anchorage, conflict resolutions, and envelope results for all 12 design cases (`S01`–`S12`). |
| `diaphragm_plan.dxf` | AutoCAD DXF (72.0 KB) | Dual roof plans (E-W loading and N-S loading) in feet. Required layers: `DIAPHRAGM_SHEAR`, `WALL_FORCE`, `CHORD`, `COLLECTOR`, `DECK_ZONE`, `GRID`, `TITLE`. Displays distributed loads $w_{px}$, zone unit shears, exterior wall loads $F_x$, chord/collector runs, and LRFD revision block. |
| `seismic_calculations.xlsx` | Excel .xlsx (11.2 KB) | Calculation workbook with live formulas across six sheets: `WEIGHTS`, `BASE_SHEAR`, `DIAPHRAGM_FORCES`, `WALL_FORCES`, `PARAPET_ANCHORAGE`, and `CHORD_FORCES`. |
| `constraint_register.xlsx` | Excel .xlsx (8.4 KB) | Sheet `CONSTRAINT REGISTER` containing 41 fully cited governing requirements covering all 34 constraint families (including all 21 hard constraints), with zero citations of superseded documents. |
| `design_basis.md` | Markdown (14.2 KB) | Full narrative detailing the seismic basis, SFRS selection justification, as-built conflict resolutions, DAP-2 Stage A & B analysis, wall anchorage, governing checks, cost breakdown, and rejected alternatives. |

---

### Key Technical Findings & Design Summary

1. **Seismic Design Parameters & Classification**:
   * **Governing Standards**: 2024 IBC, ASCE/SEI 7-22, ACI 318-19, AISC 360-16, AISI S310.
   * **Occupancy & Risk Category**: **Risk Category III** ($I_e = 1.25$) per OBD-CDDC-B Rev 4 Section 1.4 & SDC-02 Rev 2 Section 2 (Lewis and Clark County 911 emergency communications tenant); supersedes schematic Risk Category II.
   * **Geotechnical**: **Site Class D** ($V_{s,100} = 905$ ft/s) per GEO-2026-071 Section 4; supersedes Parcel 4B report GEO-2019-118.
   * **Ground Motions**: $S_{DS} = 0.44$ g, $S_{D1} = 0.24$ g $\implies$ **Seismic Design Category D** ($S_{D1} \ge 0.20$ governs).
   * **Response Coefficients**: Approximate period $T_a = 0.020 \times 28^{0.75} = 0.243$ s ($T_a < T_s = 0.545$ s). Seismic response coefficient $C_s = \frac{S_{DS}}{R / I_e} = \frac{0.44}{4.0 / 1.25} = 0.1375$.
   * **Seismic Weights**: Roof DL (20 psf on 39,200 sq ft net deck) = 784.0 kips; Phase 1 RTUs = 45.0 kips; Wall tributary weight ($w_{trib} = 100 \times 31^2 / (2 \times 28) = 1.7161$ klf) = 1,441.5 kips. Total base effective weight $W = 2,270.5$ kips, Base Shear $V = C_s W = 312.2$ kips.

2. **Seismic Force-Resisting System (SFRS)**:
   * **Selected System**: **Intermediate Precast Shear Walls** (`intermediate_precast`) under UFC 3-301-01 Table 3-1 row A.6 / ASCE 7-22 Table 12.2-1.
   * **Parameters**: $R = 4.0$, $C_d = 4.0$, $\Omega_0 = 2.0$ (tabulated 2.5 reduced by 0.5 for flexible diaphragm structures per Table 3-1 footnote b and SDC-02 Section 4).
   * **Code Compliance**: Permissible height limit in SDC D is 40 ft ($h_n = 28.0$ ft deck, 31.0 ft parapet $\le 40$ ft OK). Ordinary precast is prohibited (NP) in SDC D, while special precast carries an excessive $2.2\times$ cost premium ($1,850 vs $4,120 per panel).

3. **As-Built Geometry & Discrepancy Resolutions**:
   * **South Wall**: ERL-2026-08 and RFI-041 document dock D-3 erected at 15.5 ft width (78–93.5 ft), D-4 shifted (109.5–123.5 ft), closing the pier between D-4 and D-5 to 14.5 ft.
   * **North Wall**: Louver L-2 recast to 16.0 ft width (154–170 ft, sill at EL +14 ft).
   * **West Wall**: Opening EY-1 field-widened to 44.0 ft (66–110 ft) for bus duct clearance.
   * **Roof Framing**: Net bare deck area is 39,200 sq ft after deducting mechanical well OP-1 ($60 \times 40$ ft) and skylight band OP-2 ($80 \times 20$ ft).

4. **Multi-Model Enveloping & Diaphragm Analysis (DAP-2 Protocol)**:
   * Stage A segment mechanics verified against DAP-2 Appendix A benchmark VP-1 ($k_{seg} = 1,279.4$ kip/in, $V_{j1} = 0.2630$, $M_1 = 88.91$ kip-in/kip).
   * Stage B FE membrane model analyzed across 12 load cases (`S01`–`S12`), incorporating $\pm 5\%$ accidental torsion ($A_x = 1.0000$), 100%/30% orthogonal combinations, and erection stages.
   * Enveloped across flexible beam, rigid diaphragm, and semi-rigid FE idealizations:
     * **Diaphragm Shears**: E-W $w_{px} = 828.9$ plf, N-S $w_{px} = 1262.5$ plf.
     * **Deck Zones**: Assigned P2 (Z2, Z3, Z6, Z7, Z10), P3 (Z4, Z5, Z9, Z11), and P4 (Z1, Z8, Z12), achieving 100% capacity compliance with $\phi = 0.60$ under AISI S310.
     * **Envelope Wall Reactions**: Line S = 105.2 kips (Case S09), Line N = 116.9 kips (Case S07), Line W = 121.2 kips (Case S10), Line E = 125.2 kips (Case S08).
     * **Chords & Collectors**: Chords CH-S and CH-N resist Y-direction bending ($T_u = 48.7$ kips; amplified by $\Omega_0 = 2.0 \implies 97.4$ kips) using C2 (L6x4x1/2, $\phi P_n = 153.9$ kips). Chords CH-W and CH-E and all opening/wall drag struts use C1 (L4x4x3/8, $\phi P_n = 92.7$ kips).

5. **Wall Anchorage & Parapet Cantilever**:
   * Tributary wall height $h_{trib} = 31^2 / (2 \times 28) = 17.16$ ft ($W_p = 1,716.07$ plf). Parapet inertia transfer = 316.07 plf.
   * Flexible diaphragm span $L_f = 180$ ft (E-W) and $240$ ft (N-S), yielding $k_a = 2.0$ (capped).
   * Anchorage demand $F_p = 0.4 k_a S_{DS} I_e W_p = 755.07$ plf.
   * Selected anchor: **WA1** (joist seat anchor, $\phi T_n = 7.05$ kips) at **8.0 ft o.c.** (Demand = $6.04$ kips $\le 7.05$ kips, D/C = 0.857).
   * Subdiaphragms: Depth 30 ft, Span 40 ft (Aspect ratio $1.33 \le 2.50$ per ASCE 7-22 Section 12.11.2.2.1).

6. **Installed Cost & Budget**:
   * SFRS Detailing Premium (81 panels @ $1,850): $149,850.00
   * Deck Attachment (39,200 sq ft net): $57,929.76
   * Chords, Collectors & Drag Struts (2,080 lin ft): $27,312.00
   * Panel Joint Connectors (JC0): $0.00
   * Base Tie-Downs (81 panels @ $520, BA1): $42,120.00
   * Wall Anchorage (105 anchors @ $96, WA1): $10,080.00
   * **Total Installed Scope Cost**: **$287,291.76**
   * **Capital Cap**: **$395,000.00** ($107,708.24 / 27.3% under budget).