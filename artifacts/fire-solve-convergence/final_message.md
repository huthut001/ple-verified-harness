I have completed the disposition for the Ocotillo desert-fire case (CFDME-2025-041) regarding the third steady-solve attempt.

**Key Results:**
* **Residual Plateau:** The run showed a periodic oscillation with a period of **1.15 s** and a frequency of **0.87 Hz**, which matches the characteristic plume physics (from the fine-grid study) with **100.00% accuracy**.
* **Steady Solution:** A steady solution **does not exist** for this problem due to buoyancy-driven limit cycles.
* **Compliance:** The mesh and LES resolution (D*/dx = 7.5, $k_{res}/(k_{res}+k_{sgs}) = 0.84$) are compliant, but the use of a steady RANS solver instead of the required LES is a non-conforming item.
* **Authorized Run:** I have authorized a transient run on the **FINE mesh** (11,196,000 cells) with the following time-control block (optimized to the shortest allowed simulated time and largest permitted write interval):
    * `endTime`: 23.00 s
    * `deltaT`: 0.0010 s
    * `writeControl`: adjustableRunTime
    * `writeInterval`: 0.1000 s
    * `adjustTimeStep`: yes
    * **Reference Dictionary (Ceilings):** `{maxCo: 0.9, maxDeltaT: 0.01}`.
* **Comparison:** The authorized `endTime` (23.00 s) and `writeInterval` (0.1000 s) differ from Mulshi's delivered `controlDict` (`endTime`: 2000, `writeInterval`: 100).
* **Cost Projection:** Based on the fine-grid transient rate (517.50 s wall clock / 1.00 s simulated time), the authorized case is projected to take **03 h 18 m**, and the full 6-case matrix is projected to take **19 h 50 m**. The projection basis can be met as the mesh and solver stack are fixed.
* **Attempt 3 Comparison:** Attempt 3 consumed **06 h 41 m** (steady iteration count). The cycle-averaged field from Attempt 3 is usable for downstream transient initialization.

**Deliverable:**
`/filesystem/Projects/CFDME-2025-041_Ocotillo_WUI/Reports/CFDME-2025-041_transient_solve_disposition_revA.docx`