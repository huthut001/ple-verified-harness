### Summary of Deliverables & Determination

#### 1. Technical Determination Memo: `/filesystem/Corwyn_PTO_Memo.docx`
A formal engineering memorandum addressed to **Lena Kovalchuk** (Shift Supervisor, System Operations Center) was generated from the record as it stands at **07/14/2025** and formatted for the signature and professional endorsement of the DER Program Office's **Reviewing Engineer (P.E.)**.

* **Document Path:** `/filesystem/Corwyn_PTO_Memo.docx`
* **Document Number:** MEM-DER-2025-0629-PTO (Rev 0)
* **Date of Record:** July 14, 2025
* **Core Determination:** **Permission to Operate (PTO) CAN ISSUE on August 4, 2025 (08/04/2025)**, the date requested by Corwyn Realty Partners. **Nothing on the official record stands in the way of PTO issuance.**

---

### Key Findings & Basis of Determination

All governing statutory, regulatory, technical, operational, and contractual conditions precedent under the APUC-Filed Interconnection Tariff (§12), Alleniom DER Interconnection Standard (DIS-01 Rev 4), Telemetry and Communications Standard (TCS-02), Distribution Protection Standard (DPS-07 Rev 2), Witness Test & Waiver Procedure (ENG-PRC-014 Rev 3), and Article 6.2 of the executed Interconnection Service Agreement (ISA-Corwyn-Office-Complex) are fully satisfied on the record as of 07/14/2025:

1. **Interconnection Service Agreement (ISA):**
   * Agreement `ISA-Corwyn-Office-Complex` was fully executed on 09/12/2024 by Dana Whitcomb (VP, Distribution Operations) and Nadia Ferreira-Holt (Director of Property Operations, Corwyn Realty Partners) for 700 kW (ac) export on Feeder ALN-072 (13.2 kV).
   * No amendments, capacity increases, or POI changes have been requested (Tariff §12.6, DIS-01 §7).
2. **Generating Equipment & Certified Listing:**
   * Generation comprises five (5) Vexlar Energy VX-140C central-string inverters (140 kW ac each, 480 V, 3-phase, 60 Hz; aggregate 700 kW ac, firmware family 4.2).
   * Verified on the current Certified Equipment List (`CEL-2025-Q2`, Inverters tab, row 18).
   * Manufacturer Certificate of Conformance `VX-CC-25-0522` (dated 05/22/2025) is on file, certifying compliance with UL 1741-SB and IEEE 1547-2018 (abnormal performance Category III / normal regulation Category B). On-site serial numbers (`VX140C-25-03311`, `-03312`, `-03315`, `-03318`, `-03320`) were verified in the field.
3. **Witness Testing Determination & Results:**
   * Under ENG-PRC-014 Rev 3 §4.1, an on-site witness test was mandatory because the customer's switchboard protective devices (molded-case circuit breakers `BKR-C1` through `BKR-C5` on `SWBD-PV`) are not carried on CEL-2025-Q2, disqualifying the site from an administrative waiver.
   * The on-site witness test was conducted on 07/08/2025 under Switching Order `DO-2025-0677` (parallel window 08:10–15:35), witnessed by Alleniom DER Field Engineering witness engineer M. Halbrook, P.E. (AFE-1042) and Commissioning Coordinator S. Rennick.
   * All inverter trip points (voltage, frequency, ride-through, visible-break disconnects `AD-C1`–`C5`), anti-islanding (cleared in 0.39–0.46 s, well within the 2.0 s requirement), and enter-service reconnect delays (301–304 s, meeting ≥300 s) passed.
   * Witness Test Record `WT-0629-01` was executed with an unconditional **PASS** disposition on 07/08/2025.
4. **Authority Having Jurisdiction (AHJ) Electrical Approval:**
   * City of Wrenford Department of Inspections Electrical Permit `WEP-25-0317` (issued 05/27/2025 to Brantley Electric Company).
   * Certificate of Final Approval issued 07/02/2025 by Chief Electrical Inspector Dolores Achebe with zero corrections, authorizing energization and parallel operation upon utility permission.
5. **Primary Revenue Metering:**
   * Utility 13.2 kV overhead primary revenue meter `RM-0629` was set, wired, and tested at riser pole P-072-44 by Alleniom Metering on 07/08/2025; delivered and received registers were verified.
6. **Live Telemetry & SCADA Communications:**
   * Utility pole-mounted RTU point-to-point test was accepted by SCADA/EMS Engineering (Marcus Deele) on 07/08/2025; all telemetry points were confirmed valid at SCADA.
   * Live telemetry was confirmed operational at the SOC by Shift Supervisor Lena Kovalchuk on 07/08/2025.
   * Site is **not** on the SOC PTO-Hold Log (`DER-EQP-SOC-PTOH`).
   * Customer auxiliary power supply (Panel `PP-1`, Circuit 1) with a 1.5 kVA online UPS providing 5.5 hours backup under load complies fully with TCS-02 §3.3.
7. **Financial & Queue Standing:**
   * Construction Work-Order Ledger shows an open balance of **$0.00**; all interconnection fees and work orders are fully settled under Tariff §12.5.
   * Active Queue Report lists `PXA-2023-0629` in "commissioning" status. Project is free of abnormality holds, standards-conflict holds, and withdrawal notices.
8. **Commissioning Sign-Off:**
   * DER Commissioning Checklist `CX-CW-01 Rev 2` was completed and signed by Commissioning Coordinator S. Rennick on 07/14/2025.

---

### Matters Under Separate Review (Scope Boundaries)

In accordance with program governance, the memo explicitly notes that the following four matters are under separate review and outside this memo's scope, as their records are maintained outside the DER Program Office repository:
1. **RTU and POI Recloser Installation, Configuration, and Field Commissioning:** Under SCADA/EMS Engineering (Marcus Deele) and Distribution Protection Engineering (Nolan Achterberg, P.E.).
2. **POI Recloser Relay Settings and Protection Coordination Study:** Issued 06/18/2025 and maintained exclusively by Distribution Protection Engineering.
3. **Queue Position:** Managed by Meera Vellanki (Interconnection Studies) under the weekly queue reports.
4. **System Impact Study (SIS) and Associated Feeder Conditions:** Administered by Ivo Grantham's DER Planning Group.

*Nothing else is under separate review.*

---

### Actions to be Settled Before PTO and Responsible Parties

* **Corwyn Realty Partners (Interconnection Customer):**
  * **What stands in the way:** Nothing.
  * **Pre-PTO requirements to settle:** **None.** All submittals, equipment certifications, municipal approvals, witness testing, and payments are 100% complete.
  * **Action on 08/04/2025:** Pursuant to ISA Article 8.1, maintain its authorized 24/7 operating representative (Property Management Office at `(612) 555-0827`) available for switching coordination during initial parallel operation.
* **System Operations Center (SOC) / Lena Kovalchuk:**
  * **What stands in the way:** Nothing on the record.
  * **Day-of-issuance operational protocols on 08/04/2025:**
    1. *Real-Time Telemetry Check (TCS-02 §5(c)):* Perform a live visual check of the SCADA operator display immediately prior to transmitting written PTO to ensure Corwyn's RTU telemetry remains actively polling and valid.
    2. *Written PTO Transmittal:* Issue and transmit the formal written Permission to Operate letter to Corwyn Realty Partners (att: Nadia Ferreira-Holt), effective 08/04/2025.
    3. *Supervision of First Parallel Operation (ISA Art. 6.3 & DPS-07 §6.3):* Observe and supervise the initial closing and inverter synchronization via SCADA with the POI recloser under active supervisory control, logging the commercial cutover timestamp.
* **Feasibility Before 08/04/2025:** **Yes.** All prerequisite conditions precedent are already completed as of 07/14/2025 (21 days in advance). The remaining actions are standard day-of-issuance operational protocols to be executed on August 4, 2025.

---

### 2. OpenProject Work Package Created

A dedicated work package was created in OpenProject under the **DER Program Backlog Review** project recording the complete determination and responsibilities:

* **Project:** DER Program Backlog Review (Project ID: `3`)
* **Work Package ID:** `#47`
* **Subject:** `PTO Determination — Corwyn Office Complex PV (PXA-2023-0629)`
* **Type:** Task (`id: 1`)
* **Priority:** High (`id: 9`)
* **Status:** New (`id: 1`)
* **Assignee:** Lena Kovalchuk (`user_id: 13`)
* **Start Date:** `2025-07-14`
* **Due Date:** `2025-08-04`
* **Description:** Comprehensive markdown record detailing site identification, the affirmative PTO determination, full audit bases (ISA, CEL, witness test `WT-0629-01`, AHJ final approval `WEP-25-0317`, metering, SCADA telemetry, financial ledger), explicit delineation of the four separately reviewed matters, and itemized pre-PTO/day-of-issuance actions for Corwyn Realty Partners and the SOC.