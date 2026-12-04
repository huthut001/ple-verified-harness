# Building 4410: Division 26 Project Specifications & Electrical Design Basis

**Contract:** W912XX-27-C-0418 (PN 90417)  
**Facility:** Company Operations Facility (COF), Building 4410, Fort Calder, Georgia  
**Architect-Engineer:** Harlan Sato Engineers LLC  
**Primary Deliverable Archive:** `/filesystem/final_batch4__electrical_task8_electrical_specs__blind/output/submission.zip`

---

## 1. Deliverable Contents

The submission ZIP archive contains all required Division 26 project specification sections tailored to the project requirements and the comprehensive engineering design basis workbook:

```
submission.zip
├── design_basis.xlsx
└── specs/
    ├── 26 05 73.docx (POWER SYSTEM STUDIES)
    ├── 26 20 00.docx (INTERIOR DISTRIBUTION SYSTEM)
    ├── 26 24 13.docx (SWITCHBOARDS)
    ├── 26 32 15.docx (ENGINE-GENERATOR SET STATIONARY 15-2500 KW, WITH AUXILIARIES)
    ├── 26 36 23.docx (AUTOMATIC TRANSFER SWITCHES AND BY-PASS/ISOLATION SWITCH)
    └── 26 51 00.docx (INTERIOR LIGHTING)
```

---

## 2. Key Technical Results by Design Basis Sheet

### 1. `Sections` (6 Project Specification Sections)
Delivered tailored project sections meeting USACE/NAVFAC/AFCEC UFGS standards, SOW Section 3.9, and the Project Manual scope:
- **`26 05 73`**: Power system short-circuit, protective device coordination, and arc flash studies performed on as-built equipment data; provides device settings and arc flash hazard labeling.
- **`26 20 00`**: Interior low-voltage distribution, copper conductors, raceways, dry-type transformers (10 CFR 431 / K-13), commercial bolt-on panelboards, wiring devices, and building grounding electrode system.
- **`26 24 13`**: Service entrance switchboard MSB (1600 A, 480Y/277 V, 3-phase, 4-wire) with 22 kA interrupting rating, main breaker with energy-reducing maintenance switch (ARMS), branch breakers, cascaded SPD, and advanced electronic metering.
- **`26 32 15`**: 150 kW / 187.5 kVA diesel standby engine-generator set GEN-1, outdoor sound-attenuated aluminum enclosure (max 72 dBA at 23 ft), 96-hour sub-base fuel tank, and 24 V DC electric starting.
- **`26 36 23`**: 4-pole open delayed transition automatic transfer switches with in-phase monitors: ATS-L (100 A, NEC Article 700 Life Safety, with drawout bypass-isolation) and ATS-E (260 A, NEC Article 702 Optional Standby).
- **`26 51 00`**: Interior LED luminaires (3500 K CCT, CRI $\ge 80$, 0–10 V dimming), egress/exit lighting fed from emergency panel LE1, and stand-alone localized lighting controls.

### 2. `Feeders` (17 Power Distribution Runs)
All feeders are evaluated per FDB-01 using 75°C copper conductors in metallic/nonmetallic raceways:
- **Raceway Fill:** All raceways strictly satisfy the 40.0% maximum fill constraint of IES-26 para 4.6.
- **Voltage Drop:** Normal system feeders satisfy $\le 3.0\%$ (max 1.32% on GEN-ATSE; MSB service run 0.79%); Emergency system feeders (ATS-L, T-E1, LE1, GEN-ATSL) strictly satisfy $\le 2.0\%$ (GEN-ATSL: 1.45% with #4 Cu; LE1: 0.17% with #1 Cu).
- **Key Raceway Corrections:** Feeder LE1 corrected from 1.25" EMT (51.27% fill) to 1.5" EMT (37.67% fill); Feeder GEN-ATSL upsized to #4 Cu in 1.25" PVC (1.45% VD).

### 3. `ShortCircuit` (11 Low-Voltage Buses)
Recomputed using the governing 1000 kVA utility service transformer (DD-03 / UP-4410 Rev 2: $Z = 5.75\%$, $X/R = 6.5$; 250 MVA primary fault at $X/R = 12$):
- **MSB (480 V):** 18.03 kA available fault $\rightarrow$ specified rating **22 kA** (FAR 11.002 compliant, resolving over-specification request of 65 kA).
- **480 V Panelboards:** HM1 (12.99 kA avail / 14 kA spec), H1A (16.24 kA avail / 18 kA spec), H2A (12.36 kA avail / 14 kA spec), ATS-E (16.05 kA avail / 18 kA spec), HE1 (15.14 kA avail / 18 kA spec), ATS-L (13.25 kA avail / 14 kA spec).
- **208 V Panelboards:** LP1A (5.92 kA avail / 10 kA spec), LP2A (4.18 kA avail / 10 kA spec), LC1 (2.85 kA avail / 10 kA spec), LE1 (2.92 kA avail / 10 kA spec). All meet UFC 3-520-01 minimums (14 kA for 480 V, 10 kA for 208 V).

### 4. `Photometric` (36 Interior Spaces)
Evaluated using point-by-point direct illuminance plus cavity inter-reflection per PCB-01 ($LLF = 0.81$):
- All 36 spaces meet or exceed target maintained footcandles and uniformity ratios per IES-26 Table 11.6.
- Whole-building interior lighting power density is **0.294 W/sq ft**, well below the ASHRAE 90.1-2022 / UFC 1-200-02 building area limit of 0.61 W/sq ft.

### 5. `StepLoad` (3-Step Emergency/Standby Sequence)
Sequenced per GSB-01, M-601, and IES-26 para 10.7 for generator GEN-1 (150 kW / 187.5 kVA, $X''_d = 0.12$):
- **Step 1 (ATS-L Life Safety, $t = 10\text{ s}$):** Egress Lighting, Fire Alarm, Comm/MNS, Elevator Controller (40.0 kVA start, 2.50% voltage dip, 0.80 s recovery).
- **Step 2 (ATS-E Group 1, $t = 40\text{ s}$):** AHU-1, AHU-2 (189.0 kVA start, 10.55% voltage dip, 1.44 s recovery).
- **Step 3 (ATS-E Group 2, $t = 50\text{ s}$):** CHWP-1, CHWP-2, Exhaust Fans EF-1–4, Panel HE1 Receptacles (137.8 kVA start, 7.69% voltage dip, 1.22 s recovery).
- All steps comply with maximum transient voltage dip $\le 15.0\%$ and recovery time $\le 3.0\text{ s}$. Total running load is 115.2 kW ($\le 150\text{ kW}$).

### 6. `Register` (47 Governing Requirements)
Fully tracks all requirements across SOW, OPR Rev B, IES-26 Rev 4, DD-03, UFC criteria, and design review comments.

### 7. `Findings` (14 Document & Design Defect Resolutions)
Documents all identified defects in furnished materials and their resolution, including:
- **FND-01 / FND-02:** Conductor ampacity and raceway fill violations on Feeder LE1 corrected to #1 AWG Cu in 1.5" EMT.
- **FND-03 / FND-04:** SCB-01 Rev 1 preliminary short-circuit update to 1000 kVA transformer and non-concurrence with 65 kA switchboard over-specification.
- **FND-05:** Fuel storage runtime discrepancy resolved to 96 hours continuous full-load in sub-base tank (OPR Rev B para 5.5 governing over IES-26 para 10.2).
- **FND-06:** Lighting CCT discrepancy resolved to 3500 K (OPR Rev B para 5.6 governing over IES-26 para 11.1).
- **FND-07:** Feeder GEN-ATSL voltage drop violation (2.22%) corrected to #4 Cu (1.45% VD).
- **FND-08:** Superseded raceway H2A-REVB and low-voltage telecom/fire alarm segments filtered from coordination model.
- **FND-09:** Residential load center and series rating clauses purged from Section 26 20 00.
- **FND-10:** Grounding electrode system resistance harmonized to 10 ohms maximum (IES-26 para 6.1 governing).
- **FND-11:** Coordination model lighting power density (0.294 W/sq ft) documented relative to local installation limit (0.285 W/sq ft) and ASHRAE 90.1 (0.61 W/sq ft).
- **FND-12:** Fire pump clauses removed from Sections 26 20 00 and 26 36 23 (facility served by base high-pressure water).
- **FND-13:** Fuel day tank and pneumatic starting removed from Section 26 32 15 in favor of 96-hour sub-base tank and 24 V DC electric motor start.
- **FND-14:** Field-applied painting and BACnet/UMCS control network clauses removed from Section 26 51 00 (factory finishes and stand-alone local controls).

---

## 3. Specification Tailoring Quality

- **Grounding Resistance:** Paragraphs 3.1.12.1 and 3.1.12.4 in Section `26 20 00` set to 10 ohms maximum.
- **Generator Enclosure Acoustic Limit:** Paragraphs 2.1.7 and 2.9 in Section `26 32 15` explicitly require $\le 72\text{ dBA at } 23\text{ ft (7 m)}$ in a free field under full load.
- **ATS Features:** Section `26 36 23` specifies 4-pole open delayed transition with in-phase monitor (ATS-L listed for NEC 700 emergency service with bypass-isolation; ATS-E for NEC 702 optional standby); closed transition, overlapping neutral, service entrance rating, and fire pump controls removed.
- **Switchboard Breakers & Metering:** Section `26 24 13` specifies stationary, manually operated molded-case / insulated-case breakers rated at 22,000 rms symmetrical amperes at 480 V; electronic watthour meter configured for 480Y/277 V Modbus RTU/TCP.
- **Lighting Controls:** Section `26 51 00` specifies stand-alone local controls (occupancy, daylight harvesting, 0–10 V dimming) without external BACnet/UMCS gateways; all luminaires factory-finished.
- **Cross-References:** All cross-references across all 6 sections restricted strictly to active Project Manual sections listed in SOW Table 1 and Appendix A (invalid references to 22 00 00, 26 27 14, 33 56 10, 33 71 01, and 33 71 02 removed).
- **Format Integrity:** Clean plain-text formatting with literal headings, parts, numbered articles, zero unedited brackets or blanks, and `-- End of Section --` termination.