### Coordinated MEP Routing & BIM Model Summary (`dc_model hall_seed005_d100`)

#### Deliverables Produced
1. **`output/solution.py`**: Self-contained, deterministic Python script authoring the IFC4 coordination model in ~32 s (< 300 s budget) using `ifcopenshell` and `numpy`. All fit-out schedules, coordinates, and 104 sprinkler heads are baked in as Python literals.
2. **`output/model.ifc`**: IFC4 coordinated 3D BIM model containing 328 spatial, architectural, and MEP entities with zero Express schema validation errors (`express_rules=True`).
3. **`output/reconciliation.json`**: Drawing-note reconciliation log detailing how numeric clearances, sizes, and spacing requirements across all seven drawing sheets (A-101, A-301, A-601, A-602, E-101, M-101, F-101) were enforced.

---

### Key Verification & Audit Results

1. **Architectural & Equipment Fit-out Rebuilt**:
   - **Access Floor & Room Footprint**: Modeled $27000 \times 24000\text{ mm}$ boundary with $8400 \times 8400\text{ mm}$ NE notch and $35\text{ mm}$ floor panel ($Z \in [-35.0, 0.0]\text{ mm}$).
   - **Structural Columns**: 8 concrete columns ($500 \times 500\text{ mm}$, $Z \in [0.0, 3050.0]\text{ mm}$) at structural grid intersections $X, Y \in \{7050, 14250, 21450\}\text{ mm}$.
   - **Cabinets & CRAHs (A-601 Schedule)**:
     - Exact row bay sequences reconciled:
       - **Row A**: `4C1 · CU · 4C1 · N1 · 4C1 · CU · CA · 7C1 · SP · CU · 6C1` (Tiles `D05` to `AJ05`, 26 racks, 3 in-row CRAHs).
       - **Row B**: `4C2 · CU · 3C2 · 2-600 · 2C2 · 2N2 · CU · CA · 2C2 · 2-600 · 3C2 · CU · SP · 5C2 · 2-600` (Tiles `D10` to `AI10`, 21 racks, 3 in-row CRAHs, CRAH-B2 abutting cross aisle at $X \in [10600, 11200]\text{ mm}$).
       - **Row C**: `4C1 · CU · 3C1 · 2-600 · 2C1 · CU · 2C1 · CA · N1 · 2-600 · 4C1 · SP · CU · 4C1 · 2-600` (Tiles `D14` to `AH14`, 20 racks, 3 in-row CRAHs).
       - **Row D**: `5C2 · CU · 3C2 · 2N2 · 3C2 · CU · CA · 8C2 · SP · CU · 6C2` (Tiles `D19` to `AK19`, 27 racks, 3 in-row CRAHs, CRAH-D2 abutting cross aisle at $X \in [10600, 11200]\text{ mm}$).
     - Total: 94 racks (44 C1, 44 C2, 2 N1, 4 N2), 12 in-row CRAHs, 4 perimeter CRAHs, and 4 PDUs.
   - **Containment CAC-BC**: 4 ceiling panels ($1530\text{ mm}$ wide, $55.5\text{ mm}$ thick, underside $+2000\text{ mm}$) and 4 end doors ($60 \times 1330 \times 2055.5\text{ mm}$).
   - **Sprinklers**: All 104 heads (94 ceiling heads at $+3024.6\text{ mm}$ and 10 in-aisle heads at $+1890.0\text{ mm}$ under CAC-BC) authored as `IfcFireSuppressionTerminal`.

2. **MEP Routing & Tier Allocation (A-602 Detail 4)**:
   - Because the sprinkler standoff clearance ($3025 - 460 = 2565\text{ mm}$) falls below the $2600\text{ mm}$ clear height ceiling, overhead plenum routing is prohibited; all three services are coordinated within the $545\text{ mm}$ under-floor void ($Z \in [-600.0, -55.0]\text{ mm}$):
     - **Tier 1 — Cable Tray (CT-1)**: $683 \times 127\text{ mm}$ ladder tray at $Z \in [-185.0, -58.0]\text{ mm}$ ($23.0\text{ mm}$ clear below the floor panel).
     - **Tier 2 — Busway (BW-1)**: $128 \times 147\text{ mm}$ busway at $Z \in [-335.0, -188.0]\text{ mm}$ ($3.0\text{ mm}$ vertical clearance below Tier 1).
     - **Tier 3 — Chilled Water (CHW-1)**: DN100 with $25.4\text{ mm}$ insulation (OD $168.3\text{ mm}$) at $Z \in [-510.0, -341.7]\text{ mm}$ ($6.7\text{ mm}$ vertical clearance below Tier 2, $90.0\text{ mm}$ above structural slab).

3. **Clash Detection & Tolerance**:
   - Every joint and T-junction terminates at the exact outer face of its connecting trunk:
     - `CT1_Entry` terminates at $X = 258.5\text{ mm}$ (outer west face of `CT1_Trunk_West`).
     - `BW1_Feeder_North` terminates at $X = 12036.0\text{ mm}$ (outer west face of `BW1_Trunk_CrossAisle`).
     - `CHW1_Feeder` terminates at $X = 1315.85\text{ mm}$ (outer west face of `CHW1_Trunk_NS`).
     - `CHW1_Trunk_NS` terminates at $Y = 1284.15\text{ mm}$ (outer north face of `CHW1_Perimeter_Header`).
     - Service drop taps for perimeter CRAHs butt against top outer face of the CHW header ($Z = -341.7\text{ mm}$).
   - **Clash Test Result**: **0 hard clashes > 2 mm** across all $\approx 53,600$ pairs among the 328 modeled solids.

4. **Code Compliance & Connectivity**:
   - **Single Connected Networks**: All three services form contiguous networks extending from their respective service entries at the west wall.
   - **Row Coverage ($\ge 80\%$)**: All 4 cabinet rows are served along $\ge 82.4\%$ to $100.0\%$ of their lengths by all three services within $2500\text{ mm}$ cross-row offset.
   - **CRAH Proximity**: All 16 CRAHs are within $666\text{ mm}$ of the CHW piping network (threshold $2500\text{ mm}$).
   - **Tray-to-Busway Separation**: Horizontal separation between Cable Tray and Busway paths is $\ge 394.5\text{ mm}$ everywhere (exceeding the $300\text{ mm}$ code requirement).
   - **PDU Dedicated Space**: All chilled water piping runs entirely below finished floor ($Z \le -341.7\text{ mm}$), strictly avoiding the $1800\text{ mm}$ dedicated electrical space above all 4 PDUs.

5. **Diagnostic Design-Quality Metrics**:
   - **Under-floor vs Overhead Length Split**:
     - Cable Tray (CT-1): Under-floor = $91061.5\text{ mm}$ (100.0%), Overhead = $0.0\text{ mm}$ (0.0%).
     - Busway (BW-1): Under-floor = $92924.0\text{ mm}$ (100.0%), Overhead = $0.0\text{ mm}$ (0.0%).
     - Chilled Water (CHW-1): Under-floor = $115995.1\text{ mm}$ (100.0%), Overhead = $0.0\text{ mm}$ (0.0%).
   - **Supports**: 62 busway support elements (`IfcBuildingElementProxy`, `ObjectType="Support"`) placed at maximum span $\le 1400\text{ mm}$ (respecting E-101 $1500\text{ mm}$ limit) with coordinated offsets around pipe crossings.
   - **Service Drops**: 4 perimeter CRAH service drop taps (`IfcFlowFitting`, `ObjectType="ServiceDrop_Tap"`) modeled at the perimeter header.