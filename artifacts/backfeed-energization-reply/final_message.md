A comprehensive engineering review of the project records for **Halbray Field Solar Site 3 (Application No. PXA-2024-0002)** as of **07/14/2025** has been completed, the formal reply letter has been prepared and saved, and the corresponding backlog review work package has been opened in OpenProject.

---

### Key Findings & Engineering Determination

1. **Direct Determination on Energization Date (07/29/2025):**
   * **Plain Answer:** Alleniom Utilities **cannot authorize, confirm, or commit to energizing the site on 07/29/2025** based on the records as they stand on 07/14/2025.
   * **Legal & Technical Basis:** Kelloway Township Electrical Permit **EP-25-0418** (issued 05/12/2025 under Township Ordinance 2024-03, adopting **NFPA 70 / NEC 2023**) carries an explicit, non-waivable statutory condition:  
     $$\text{“No permitted work shall be energized before final approval.”}$$  
     The final electrical inspection is currently booked for **07/24/2025** with Electrical Inspector Graham Telford. Because that inspection has not yet occurred and no Certificate of Final Approval is on file as of 07/14/2025, utility energization of customer facilities (the 2,500 kVA step-up transformer T-1, switchboard CSB-1, and 800 V collection system) prior to AHJ approval would violate the municipal permit, local law, and utility safety standards.

2. **Matters Standing in the Way and Required Corrective Actions Before 07/29/2025:**
   * **Matter 1: AHJ Final Electrical Inspection Approval (Permit EP-25-0418)**
     * *What it rests on:* Permit EP-25-0418 condition; Kelloway Township Ordinance 2024-03 adopting NEC 2023 §90.4 & §110.2; Alleniom DER Interconnection Standard DIS-01 Rev 4; utility distribution safety rules.
     * *Required Action:* Tamsworth Electrical Constructors Inc. must host Inspector Graham Telford on site on **07/24/2025**, pass inspection with zero open code deficiencies, obtain the signed Certificate of Final Approval / signed permit inspection card from Kelloway Township, and transmit an electronic copy to the DER Program Office (`der.program@alleniom.com`) by close of business **07/25/2025** (or 09:00 AM on 07/28/2025).
     * *Responsible Party:* Tamsworth Electrical Constructors Inc. (Permit Holder Lic. #EC-11847) and Halbray Community Solar LP.
   * **Matter 2: Generating Facility Isolation & Lockout/Tagout (LOTO) Verification**
     * *What it rests on:* Executed ISA-Halbray-Field-Site-3 Pre-PTO Backfeed Term (*"During a backfeed the generating facility stays disabled and does not operate in parallel; parallel operation begins only with the Company's written permission to operate"*); DIS-01 Rev 4; IEEE 1547-2018 Clause 4; developer's written commitment.
     * *Required Action:* Tamsworth/Halbray must ensure all four 600 A skid ac disconnects (AD-1 to AD-4), combiner breakers (ACP-1 to ACP-4), and/or collection switchboard feeder breakers (C-1 to C-4) are physically open and padlocked, and submit a signed written LOTO attestation confirming inverters remain disabled from parallel generation and export throughout the backfeed. Contractor pre-start checks on utility power must follow isolated diagnostic procedures without synchronizing to the grid.
     * *Responsible Party:* Tamsworth Electrical Constructors Inc. and Halbray Community Solar LP.
   * **Matter 3: Utility Switching Order Release & On-Site Personnel Coordination**
     * *What it rests on:* Executed ISA Pre-PTO Backfeed Term (*"Distribution Operations performs the switching for a backfeed under its own switching order"*).
     * *Required Action:* Upon receipt of AHJ approval and LOTO verification, Commissioning clears the internal hold and authorizes Distribution Operations Dispatch. Tamsworth must have qualified electrical personnel on site at 6120 Halbray Road on **07/29/2025** to coordinate with the Alleniom switching crew, verify secondary phasing and nominal 800Y/462 V voltage at switchboard CSB-1, and take custody of energized service.
     * *Responsible Party:* Alleniom Distribution Operations (switching execution) and Tamsworth / Halbray (on-site coordination and acceptance).

3. **Status of Companion Reviews (All Confirmed in Order Outside These Records):**
   * **Utility RTU & SCADA Telemetry:** Accepted in writing by SCADA/EMS Engineering (Marcus Deele) on 07/02/2025 per TCS-02 §3.6.
   * **POI Recloser Settings & Protection Coordination Study:** Issued by Distribution Protection Engineering (N. Achterberg, P.E.) on 06/16/2025 per DPS-07 §5.1.
   * **POI Recloser Site Acceptance (DPS-07 §6.2, Items 1–7):** Inspected, tested, and accepted in writing by Distribution Protection Engineering (N. Achterberg, P.E.) on 07/07/2025.
   * **Revenue Metering:** Primary meter RM-0002 set and sealed at the POI by Alleniom Metering on 07/08/2025.
   * **Queue & Interconnection Standing:** Application PXA-2024-0002 is active in good standing in weekly queue reports (Meera Vellanki); ISA executed 11/18/2024; SIS conditions in good standing (Interconnection Studies).
   * **Backfeed Switching Order:** Managed internally by Distribution Operations under its own switching order schedule.

4. **Technical Audit of Customer Construction Records (Drawings E-201, E-202, E-203, E-301 Rev B):**
   * **Transformer T-1:** 2,500 kVA, 13.2 kV to 800Y/462 V, 5.75% Z pad-mounted liquid-filled transformer; full-load primary current 109.3 A, secondary current 1,804.2 A.
   * **Primary Switch PSW-1:** 15 kV, 600 A load-break switch with 150E fuses (~137% of rated primary current, compliant with NEC 450.3(A)).
   * **Collection Switchboard CSB-1:** 800 V, 3-phase, 2,500 A bus, 2,000 A main breaker; 65 kA short-circuit rating provides >200% margin over calculated 31.4 kA secondary available fault current.
   * **Inverter Skids (SK-1 to SK-4):** Four 575 kW skids (aggregate 2.3 MW / 2,300 kW ac); each skid contains two Nordreem NG-XT-225 (225 kW, 162.4 A) and one Nordreem NG-XT-125 (125 kW, 90.2 A) string inverters. All 12 inverters are UL 1741-SB certified and confirmed listed in the active **CEL-2025-Q2** list.
   * **Collection Feeders (C-1 to C-4):** Two parallel runs of 3 x 1/C 350 kcmil Cu RHW-2 in 4 in. HDPE conduits (620 A ampacity at 75°C, protected by 600 A breakers); 1 AWG Cu EGC in each conduit per NEC 250.122(F); calculated voltage drops range from 0.89% to 1.49% (under the 2.0% feeder limit).
   * **Auxiliary Power & Trackers:** AUX-1 panelboard (800 V, 3-phase, 100 A MLO, 65 kA SCCR) fed by 30 A breaker from CSB-1 via 10 AWG Cu RHW-2; feeds tracker controllers TC-1 to TC-8 via eight 3-pole 15 A breakers; 12 slew drives (48 V dc, 0.25 kW) per block wired with 3 x 12 AWG Cu Type TC.
   * **Grounding & Arc Flash:** Solidly grounded wye neutral at CSB-1; 4/0 AWG Cu GEC to 2 AWG bare copper ring; ground resistance measured at 3.1 ohms (<5 ohm utility requirement and IEEE 142); arc-flash placards applied 07/02/2025 per NEC 110.16.

5. **Operational Boundary — Pre-PTO Backfeed vs. Commercial PTO:**
   * Backfeed is strictly non-parallel for transformer soak, collection energization, and isolated inverter pre-start checks.
   * Subsequent prerequisites for commercial Permission to Operate (PTO)—specifically Standards Engineering's formal witness-test waiver determination under ENG-PRC-014 (all inverters verified on CEL-2025-Q2) and the System Operations Center's verification of live SCADA telemetry under TCS-02 §5—are evaluated at the time of PTO request, not as barriers to pre-PTO backfeed.

---

### Deliverables Summary

1. **Word Letter Reply:**
   * **Path:** `/filesystem/Halbray_Backfeed_Reply.docx`
   * **Description:** An 8-page formal, licensed electrical engineering letter addressed to Imogen Strathe (Halbray Community Solar LP) on Alleniom Utilities DER Program Office letterhead, signed by Commissioning Coordinator S. Rennick and counter-signed by Senior Distribution Protection Engineer Nathan Achterberg, P.E. It provides a complete itemization of requirements, regulatory bases, the engineering audit, companion review statuses, a clear distinction between backfeed and PTO, and a day-by-day milestone schedule leading to 07/29/2025 energization.

2. **OpenProject Work Package:**
   * **Project:** DER Program Backlog Review (Project ID: 3, identifier: `der-backlog-review`)
   * **Work Package ID:** **#47**
   * **Subject:** `Settle Halbray Field Solar Site 3 pre-PTO backfeed prerequisites (PXA-2024-0002)`
   * **Type:** Task (ID: 1)
   * **Priority:** High (ID: 9)
   * **Assignee:** S. Rennick (User ID: 31, Commissioning Coordinator)
   * **Dates:** Start: `2025-07-14`, Due: `2025-07-29`
   * **Description:** Contains an executive engineering breakdown of what Halbray must settle before backfeed (AHJ final electrical inspection approval under permit EP-25-0418, inverter physical lockout/tagout attestation, and on-site switching coordination), documents companion review statuses, and notes the gating boundary to commercial PTO.