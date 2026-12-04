### Executive Summary of Work & Deliverables

As requested by Standards Engineering, the technical evaluation, equipment carriage audit, witness-test scope and scheduling package, and System Operations Center (SOC) Permission to Operate (PTO) release authorizations have been established for the municipal commissioning batch. All determinations reflect the official DER Program records as they stand on **July 14, 2025**, well in advance of the August 15, 2025 Alleron Municipal League (AML) response deadline and upcoming APUC regulatory proceedings.

The official deliverable has been compiled and filed in the Program Office's municipal commissioning folder in the document store:
- **Document Store (Nextcloud):** `/DER_Program/Commissioning/Municipal/Municipal_Witness_Test_Package.docx`
- **Sandbox Working Copy:** `/filesystem/Commissioning/Municipal/Municipal_Witness_Test_Package.docx`
- **File Integrity:** 54,350 bytes; SHA-256: `c40b8c5e4c379461a3f13b7f91f43c0d55004fdf394b9f7de97df16c64905866` (verified identical across local and remote stores).

---

### Key Technical Determinations & Master Register

#### 1. Batch Scope Determination (as of July 14, 2025)
Six municipal arrays initially submitted commissioning checklists pre-marked as "waiver eligible" (`Checklist_Cravenwood_High.pdf` through `Checklist_Tresbay_Community_Center.pdf`):
- **Tresbay Community Center Array (560 kW, PXA-2025-0061):** On **July 09, 2025**, the Town of Tresbay formally communicated its withdrawal of the interconnection application and waiver request. Pursuant to Queue Management & Withdrawal Policy `POL-QM-05 §2`, this project was permanently removed from queue processing and recorded in DER Program case tracking (Work Package #45). As of 07/14/2025, Tresbay is **OUT OF SCOPE** for this batch (no witness test scheduling, waiver signing, or SOC release required).
- **Active In-Scope Population:** Exactly **five (5) arrays** remain in active batch scope: Cravenwood High School, Darnwick Elementary School, Holcott Public Library, Lockmere Middle School, and Marden Falls Water Reclamation Facility (WRF).

---

#### 2. Certified Equipment List (CEL) Carriage Determinations
All carriage determinations are governed by `ENG-PRC-014 Rev 3 §3` (DER Witness Test & Waiver Procedure). Under §3, witness-test waivers apply **solely** to equipment listed in the body of the **current** edition of the Certified Equipment List at the waiver date (**CEL-2025-Q2**, published April 30, 2025). Under Corollaries 3, 4, and 5, listings appearing solely on superseded editions (e.g., CEL-2024-Q4) or mentioned in informational footnotes confer zero waiver eligibility.

| Facility Name | Host Entity | Capacity | Installed Inverter Model | Current CEL (CEL-2025-Q2) Status | Carriage Call | Waiver Eligibility | TCS-02 §5 Telemetry Status | SOC Release Action (as of 07/14/2025) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Cravenwood High School Array** | Cravenwood CSD | 860 kW | Solmery Power SM-215K-3P (4×) | Inverters tab, Row 6 (UL 1741-SB, eff. 11/18/2024) | **CARRIED** | Waiver Eligible (concurrence pending) | **PENDING** (RTU delivery in equipment queue) | **HOLD** (Prohibited under TCS-02 §5) |
| **Darnwick Elementary School Array** | Darnwick CSD | 640 kW | Arvexa PV-750 (1× central) | Unlisted; absent from CEL-2025-Q2 & CEL-2024-Q4 | **NOT CARRIED** | **INELIGIBLE** (Witness test required) | **PENDING** (RTU in queue) | **HOLD** (Witness test + Telemetry pending) |
| **Holcott Public Library Array** | Town of Holcott | 510 kW | Selvix SV-720 (1× central) | Delisted/removed on 04/30/2025 (discontinued / unrenewed) | **NOT CARRIED** | **INELIGIBLE** (Witness test required) | **PENDING** (RTU in queue) | **HOLD** (Witness test + Telemetry pending) |
| **Lockmere Middle School Array** | Lockmere CSD | 720 kW | Torvane Electric TE-180K (4×) | Inverters tab, Row 14 (UL 1741-SB, eff. 12/09/2024) | **CARRIED** | Waiver Eligible (concurrence pending) | **PASS / LIVE** (RTU installed 06/12; live to SCADA since 06/17) | **AUTHORIZED FOR RELEASE** (Upon written waiver signature) |
| **Marden Falls WRF Array** | City of Marden Falls | 980 kW | Solmery Power SM-245K-3P (4×) | Inverters tab, Row 7 (UL 1741-SB, eff. 01/27/2025) | **CARRIED** | Waiver Eligible (concurrence pending) | **PASS / LIVE** (RTU installed; SCADA verified end-to-end) | **AUTHORIZED FOR RELEASE** (Upon written waiver signature) |
| *Tresbay Community Center Array* | *Town of Tresbay* | *560 kW* | *Vexlar Energy VX-140C (4×)* | *Inverters tab, Row 17* | *Reference* | *OUT OF SCOPE (Withdrawn 07/09/2025)* | *PENDING* | *N/A (Withdrawn from batch)* |

*Regulatory Note on Waiver Authority:* Technical eligibility determinations are rendered herein; however, pursuant to `ENG-PRC-014 §4.1`, final written waiver dispositions remain under the exclusive discretionary authority of Standards Engineering (Evan Solberg) and are not made by the commissioning coordinator.

---

#### 3. System Operations Center (SOC) Release Authorizations (as of July 14, 2025)
Under Telemetry & Communications Standard `TCS-02 §5` and `ENG-PRC-014 §4.3`, live SCADA telemetry via a utility-owned RTU is an absolute condition of PTO for all DER facilities ≥500 kW. As of July 14, 2025:
- **Arrays SOC Can Be Asked to Release:**
  1. **Lockmere Middle School Array (720 kW):** Inverter carried on CEL-2025-Q2; utility RTU (`RTU-LKM-171-04`) installed 06/12/2025; SCADA point list rev C loaded; NTP time sync verified (<50 ms drift); live telemetry streaming continuously to SOC since 06/17/2025 15:20 under Ticket `TKT-25-04188`. SOC can be requested to release PTO immediately upon Standards Engineering signing the waiver disposition.
  2. **Marden Falls Water Reclamation Facility Array (980 kW):** Inverter carried on CEL-2025-Q2; utility RTU installed and provisioned; end-to-end SCADA telemetry verified with SOC per TCS-02 §5. SOC can be requested to release PTO immediately upon Standards Engineering signing the waiver disposition.
- **Arrays SOC CANNOT Release (Continued SOC Hold):**
  - **Cravenwood High School Array:** Carried on CEL, but utility RTU installation is pending per the equipment queue. Telemetry items 5.1–5.4 are open. TCS-02 §5 strictly forbids conditional or provisional PTO.
  - **Darnwick Elementary School Array:** Non-carried inverter requires an on-site witness test; telemetry is also pending.
  - **Holcott Public Library Array:** Non-carried inverter requires an on-site witness test; telemetry is also pending.

---

### Witness-Test Scope Package for Non-Carried Arrays

For **Darnwick Elementary School** and **Holcott Public Library**, the technical package in Section 5 of the document prescribes:

1. **Governing Standards Basis:**
   - `IEEE 1547.1-2020` (Standard Conformance Test Procedures for Equipment Interconnecting Distributed Energy Resources with Electric Power Systems Interfaces);
   - `DIS-01 Rev 4 §5` (Table 5-1 Category 2 Protective & Ride-Through Requirements);
   - `DPS-07 Rev 2 §6` (Distribution Protection Standard);
   - `ENG-PRC-014 Rev 3 §4.2` (DER Witness Test Protocol).

2. **Mandatory On-Site Test Elements:**
   - **Element 1 — Protective-Function Trip Verification:** Secondary voltage/current step injection to verify pickup thresholds and clearing times against the certified protection coordination settings sheet:
     - Undervoltage 27-1 (0.88 pu, ≤2.00 s); Overvoltage 59-1 (1.10 pu, ≤1.00 s); Overvoltage 59-2 (1.20 pu, instantaneous ≤0.16 s);
     - Underfrequency 81U (58.5 Hz, ≤2.00 s); Overfrequency 81O (61.2 Hz, ≤2.00 s);
     - Reconnection Time Delay: Post-fault voltage/frequency restoration stability timer verification (minimum 300 seconds delay before reconnect).
   - **Element 2 — Anti-Islanding Trip Testing:** Loss-of-mains disconnection test executed at representative export (≥30% rated kW). Measured island clearing time must not exceed **2.00 seconds** under all test iterations, verifying zero sustained resonant islanding.
   - **Element 3 — Ride-Through Performance Verification:** Diagnostic interrogation and secondary injection verifying loaded Category II voltage and frequency ride-through profiles without tripping during allowable voltage sag transients down to 0.70 pu.
   - **Element 4 — Switching, Isolation, and Interlock Verification:** Manual operation of customer lockable visible-break AC disconnect switch, utility padlock clearance verification, local/remote DER breaker trip/close verification, and utility reclose-blocking interlocks.

3. **Performance and Witnessing Roles & Responsibilities (`ENG-PRC-014 §4.2`):**
   - **Performs:** Customer / customer's commissioning contractor / EPC provides the written test plan, certified injection test sets, power quality meters, and qualified, licensed operating personnel (NFPA 70E compliant).
   - **Witnesses:** Alleniom Utilities witness engineer (designated Commissioning Engineer or Field Services Electrical Engineer, e.g., S. Rennick or M. Halbrook, P.E.) verifies calibration stickers, observes all test sequences, independently logs measurements, and dispositions the official test sheet per `ENG-PRC-014 §4.3`.

4. **Mandatory Prerequisite Submissions Required on File Prior to Test Scheduling:**
   1. Approved written witness-test plan and job safety protocol (approved by Standards Engineering);
   2. Current NIST-traceable calibration certificates for all secondary injection test sets and timing instruments (<12 months);
   3. P.E.-stamped as-built single-line diagram (SLD) and AC/DC three-line schematics;
   4. Certified protection coordination settings sheet approved by Distribution Protection Engineering;
   5. Completed construction completion sign-off (Checklist Sections 1–4 / A–D closed with zero open punch-list items);
   6. Manufacturer technical datasheets, factory acceptance test (FAT) records, and equipment certificates of conformance;
   7. Qualified personnel credentials, NFPA 70E safety briefings, and local AHJ electrical inspection sign-off.

---

### Case Tracking (OpenProject) Audit & Reconciliation

In strict compliance with instructions, case tracking actions were completed in OpenProject under **Project #3 (DER Program Backlog Review)**:

1. **Logged Scheduling Items for Non-Carried Arrays:**
   - **Work Package #47:** `"Schedule on-site witness test: Darnwick Elementary School Array"`
     - Assigned to Evan Solberg; Type: Task; Priority: High; Start Date: 2025-07-14; Due Date: 2025-08-15.
     - Linked to parent Case #45 via `includes` relation (Relation #8).
   - **Work Package #48:** `"Schedule on-site witness test: Holcott Public Library Array"`
     - Assigned to Evan Solberg; Type: Task; Priority: High; Start Date: 2025-07-14; Due Date: 2025-08-15.
     - Linked to parent Case #45 via `includes` relation (Relation #9).

2. **Recorded Batch Determination on Parent Case:**
   - Detailed activity log (#61) and description update added to **Work Package #45** recording the exclusion of Tresbay, carriage determinations for all five active arrays, witness-test mandates, and SOC release authorizations.

3. **Case Closure:**
   - The arrays named in the technical package, carriage determinations, and standing scheduling items were verified in 100% agreement.
   - **Work Package #45 was closed** (`Status: Closed`, `Done: 100%`) on July 14, 2025.

The complete Word package `Municipal_Witness_Test_Package.docx` is now filed and available for administrative and operational execution.