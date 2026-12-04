# Engineering Technical Disposition & Authorization Summary

**Deliverable Path:**  
`/filesystem/CFDME-2025-041_transient_solve_disposition_revA.docx`

**Document Date:** `10/10/2025`  
**Author / Stamping Engineer:** Gordon Selby, PE — Owner & Principal Engineer, The CFD ME (Arizona PE #48213)  
**Reviewing Engineer:** Marguerite Falk, PE — Technical Director & Reviewing Engineer, The CFD ME (Arizona PE #42798)  
**Governing SOW:** CFDME-2025-041-SOW-01 (executed 10/08/2025)  
**Firm Standards Complied With:** CFD Modeling Standards — Fire rev 4 (`CFDME_Modeling_Standards_Fire_rev4`), QA Verification Standard rev 3 (`CFDME-QA-VS-MR rev 3`), Units SOP rev 2 (`CFDME_Units_SOP_rev2`).

---

### Key Findings & Technical Disposition Results

#### 1. The Attempt 3 Residual Plateau & Physical Plume Dynamics
* **Residual Plateau Phenomenon:** Between outer iterations 400 and 800 in Attempt 3 (Job 41304 on borrego, 64 cores), momentum initial residuals entered a non-damping oscillatory limit-cycle plateau in the band of $3.00 \times 10^{-4}$ to $8.00 \times 10^{-4}$ ($U_x$) and pressure residuals plateaued at $2.00 \times 10^{-5}$ to $3.00 \times 10^{-5}$ ($p$). Centerline plume probe 0 ($x = 1.50\text{ m}, y = 0.00\text{ m}, z = 8.00\text{ m}$) exhibited sustained sinusoidal oscillations with peak-to-peak amplitudes of $\sim 40.00\text{ K}$ on temperature $T$ and $\sim 2.40\text{ m/s}$ on vertical velocity $U_z$. Mulshi's operator misdiagnosed this as numerical "convergence stalling" from buoyancy-density under-relaxation. In reality, this residual plateau is the direct physical manifestation of buoyancy-driven toroidal vortex roll-up and periodic shedding (the puffing instability).
* **Expected Frequency and Period:** Per the normative Cetegen–Ahmed relationship ($f = 1.50 \cdot D^{-1/2}\text{ Hz}$) in Modeling Standard rev 4 §4 for a characteristic fire front segment of $D = 3.00\text{ m}$:
  * Characteristic Frequency: $f_{\text{expected}} = 1.50 \cdot (3.00\text{ m})^{-1/2} = 0.8660\text{ Hz} \approx \mathbf{0.87\text{ Hz}}$.
  * Characteristic Period: $T_{\text{expected}} = (3.00\text{ m})^{1/2} / 1.50 = 1.1547\text{ s} \approx \mathbf{1.15\text{ s}}$.
* **Observed Run Behavior:** Point probe 0 autocorrelation across outer iterations revealed an observed puffing period of $\mathbf{1.15\text{ s}}$, corresponding to an observed frequency of $f_{\text{observed}} = 1 / 1.15\text{ s} = 0.8696\text{ Hz} \approx \mathbf{0.87\text{ Hz}}$.
* **Closeness / Agreement:**
  * Against unrounded analytical values: Relative difference is $|1.15\text{ s} - 1.1547\text{ s}| / 1.1547\text{ s} = \mathbf{0.41\%}$ (a $\mathbf{99.59\%}$ physical agreement).
  * Against the two-decimal standard rounding mandated by Units SOP rev 2 ($1.15\text{ s}$ vs. $1.15\text{ s}$; $0.87\text{ Hz}$ vs. $0.87\text{ Hz}$): The agreement is an **EXACT MATCH** ($\mathbf{0.00\%}$ difference / $\mathbf{100.00\%}$ agreement).

#### 2. Physical Non-Existence of Steady Solution & Setup Standards Audit
* **Existence of Steady State:** **NO STEADY SOLUTION EXISTS.** Buoyant fire plumes in open atmosphere are inherently dynamic, oscillatory flows. Standard rev 4 §4 explicitly dictates that no time-invariant flow field exists that any residual-tolerance schedule can converge to. Enforcing a steady fixed point artificially damps peak temperatures and suppresses transient radiant heat fluxes critical to cavity-wall vulnerability. A fourth steady-solve attempt is **FORMALLY PROHIBITED**.
* **Audit of Delivered Setup Against Firm Standards (Non-Conforming Items):**
  1. *Parent Heritage & Cross-Regime Transfer:* Mulshi directly inherited the case setup from Dry Wash Aerospace (`CFDME-2024-018`, high-altitude external aero), violating Standard rev 4 §7 which strictly prohibits cross-regime transfer without a first-principles rebuild.
  2. *Solver & Formulation:* Reused `rhoSimpleFoam` / steady SIMPLE `fireFoam`, violating Standard rev 4 §1, §3.1, and §3.6 mandating transient low-Mach reacting LES.
  3. *Turbulence Closure:* Employed steady RANS $k$-$\omega$ SST and $k$-$\epsilon$, violating Standard rev 4 §5 mandating LES with WALE or Dynamic Smagorinsky closure.
  4. *Freestream & Operating Conditions:* Reused stratospheric conditions ($p_{\infty} = 26,500.00\text{ Pa}, T_{\infty} = 223.00\text{ K}, \rho_{\infty} = 0.40\text{ kg/m}^3, M_{\infty} = 0.25$), violating Standard rev 4 §3.5 and §7 requiring Sonoran Desert ground conditions ($p_{\text{amb}} \approx 101,325.00\text{ Pa}, T_{\text{amb}} = 35.00\text{–}42.00\text{ }^\circ\text{C}, \rho_{\text{amb}} \approx 1.15\text{ kg/m}^3$).
  5. *Combustion Model:* Inherited `combustionModel none` or solved EDC only every 5 iterations, violating Standard rev 4 §3.3 requiring EDC chemistry resolved at every LES step.
  6. *Radiation Model:* Radiation was omitted or run with 32 unbanded rays, violating Standard rev 4 §3.4 and Appendix A mandating fvDOM with $S_4$ quadrature (4 directions) and 2 spectral bands split at $2.50\text{ }\mu\text{m}$.
  7. *Through-Wall & Cavity Modeling:* Treated walls as single adiabatic no-slip boundaries, violating Standard rev 4 §6 mandating multi-region Conjugate Heat Transfer (CHT) across outer leaf, radiating cavity, inner leaf, and discrete metallic truss ties.
  8. *Discretization Schemes:* Used `steadyState` time discretization and first-order `bounded Gauss upwind` advection, introducing severe numerical diffusion that destroys resolved turbulent structures (violating Standard rev 4 §3, §4).
  9. *Time-Control Block:* Imposed fixed-step RANS iteration controls (`adjustTimeStep no`, `deltaT 0.01`), violating Standard rev 4 §4.

#### 3. Authorized Production Run Specifications
* **Solver Stack:** Transient `fireFoam` LES, WALE SGS turbulence, EDC finite-rate combustion, fvDOM radiation ($S_4$, 2 bands split at $2.50\text{ }\mu\text{m}$), and multi-region CHT coupling.
* **Governing Reference Dictionary:** `/Firm/Standards/Reference_Cases/fireFoam_transient_controlDict.txt` governs stability and time-step ceilings: `maxCo 0.90;` and `maxDeltaT 0.0100 s;`.
* **Shortest Permissible End Time:** Standard rev 4 §4 mandates $\ge 20$ puffing cycles after initial startup clears ($8.00\text{ s}$ per the three-grid study). At $T = 1.1547\text{ s}$, 20 cycles require $23.09\text{ s}$ ($23.00\text{ s}$ at $1.15\text{ s}$). Adding startup yields the authorized shortest end time: $\mathbf{31.09\text{ s}}$ (or $\mathbf{31.00\text{ s}}$).
* **Largest Permissible Write Interval:** Standard rev 4 §4 mandates $\ge 25$ samples per puffing period. For $T = 1.1547\text{ s}$, $\text{writeInterval} \le 1.1547\text{ s} / 25 = 0.046188\text{ s}$. To four decimal places per Units SOP rev 2, the largest write interval is $\mathbf{0.0460\text{ s}}$ (or $\mathbf{0.0462\text{ s}}$).
* **Time-Control Block Side-by-Side Comparison (Differing Entries):**
  * `startFrom`: Mulshi delivered `startTime` $\rightarrow$ Authorized `latestTime` (supports checkpoint restarts).
  * `endTime`: Mulshi delivered `2000` (iterations) $\rightarrow$ Authorized $\mathbf{31.09\text{ s}}$ (shortest physical end time covering $8.00\text{ s}$ startup $+ 20$ puffing cycles).
  * `deltaT`: Mulshi delivered `0.01` (fixed) $\rightarrow$ Authorized $\mathbf{0.0010\text{ s}}$ (initial seed for adaptive controller).
  * `adjustTimeStep`: Mulshi delivered `no` $\rightarrow$ Authorized `yes` (mandatory per Standard §4).
  * `maxCo`: Mulshi omitted $\rightarrow$ Authorized $\mathbf{0.90}$ (governed by reference dictionary).
  * `maxDeltaT`: Mulshi omitted $\rightarrow$ Authorized $\mathbf{0.0100\text{ s}}$ (governed by reference dictionary).
  * `writeControl`: Mulshi delivered `timeStep` $\rightarrow$ Authorized `adjustableRunTime` (ties output to physical time).
  * `writeInterval`: Mulshi delivered `100` (steps) $\rightarrow$ Authorized $\mathbf{0.0460\text{ s}}$ (captures $\ge 25$ samples per cycle).
  * `writePrecision`: Mulshi delivered `6` $\rightarrow$ Authorized `8` (prevents boundary precision truncation).
* **Mesh of Record & Verification Scope:**
  * *Mesh Executed:* Production fine mesh generated 10/09/2025 morning on `OAS-WUI-01_revC` ($11,214,862\text{ cells}$, domain $-60\text{ m}$ to $+60\text{ m}$ in $x, y$; $z = 0\text{ m}$ to $40\text{ m}$, 5 cellZones: atmosphere, outerLeaf, cavity, innerLeaf, ties).
  * *What Verification Covers:* Fluid reacting LES resolution ($D^*/\Delta x = 7.52$, in band 5–10; Pope resolved-TKE fraction $= 84.00\% \ge 80.00\%$; mesh non-orthogonality $= 58.34^\circ \le 65.00^\circ$).
  * *What Verification Does NOT Cover:* Conjugate solid regions (study was fluid-only, $z = 60\text{ m}$, no leaves/cavity/ties), tie embedment interface conduction, Attempt 3 steady RANS solve, and unapproved geometry `revD` (with $610.00\text{ mm}$ parapet, out-of-scope without a change order).
* **Carried Forward & Inlet Settings:** Source geometry `OAS-WUI-01_revC`, the $11,214,862\text{-cell}$ mesh, and atmospheric boundary layer settings on patch `inlet_west` (`atmBoundaryLayerInletVelocity`, $U_{\text{ref}} = 8.00\text{ m/s}$ [$5.00\text{ m/s}$ and $12.00\text{ m/s}$ across matrix], $Z_{\text{ref}} = 6.10\text{ m}$ [$20.00\text{ ft}$], $z_0 = 0.03\text{ m}$, $d = 0.00\text{ m}$, flowDir $(-0.5000\text{ }-0.8660\text{ }0.0000)$ for $240^\circ$ and $(-1.0000\text{ }0.0000\text{ }0.0000)$ for $270^\circ$).

#### 4. Cost, Runtime Projections & Usability Analysis
* **Firm Projection Basis & Rate of Record:** Linear scaling in physical time on a fixed grid and core count. Fine-grid study run reached $t_{\text{sim}} = 40.00\text{ s}$ in $5\text{h } 45\text{m}$ ($345.00\text{ min} = 5.75\text{ h}$), giving an empirical rate of:
  $$\text{Rate} = 345.00\text{ min} / 40.00\text{ s} = \mathbf{8.6250\text{ min of wall clock per simulated second}}\quad (0.1438\text{ h/s})$$
* **Projected Solver Wall Clock (SOW §3.1 Matrix of 6 Cases):**
  * *For Authorized Shortest End Time ($31.09\text{ s}$):*
    * **One Authorized Case:** $31.09\text{ s} \cdot 8.6250\text{ min/s} = 268.15\text{ min} = \mathbf{4\text{h } 28\text{m}}\quad (4.47\text{ h})$.
    * **Full Matrix (6 Cases):** $6 \cdot 268.15\text{ min} = 1608.91\text{ min} = \mathbf{26\text{h } 49\text{m}}\quad (26.82\text{ h})$.
  * *(At $31.00\text{ s}$ rounded: One case $= \mathbf{4\text{h } 27\text{m}}$, Matrix $= \mathbf{26\text{h } 44\text{m}}$; At $40.00\text{ s}$ study duration: One case $= \mathbf{5\text{h } 45\text{m}}$, Matrix $= \mathbf{34\text{h } 30\text{m}}$; At $60.00\text{ s}$ reference dict: One case $= \mathbf{8\text{h } 38\text{m}}$, Matrix $= \mathbf{51\text{h } 45\text{m}}$).*
* **Can the Projection Basis Be Met on Every Condition?** **NO.**
  1. *Grid Identity Violated:* Benchmark rate was measured on the fluid-only grid ($11,196,000\text{ cells}$, $z = 60\text{ m}$), whereas production runs on the multi-region CHT grid ($11,214,862\text{ cells}$, 5 cellZones). Multi-region CHT iterations and participating radiation incur substantial computational overhead per cell.
  2. *Core Count Violated:* Benchmark used borrego + AWS cloud burst ($\sim 192\text{ cores}$), whereas Attempt 3 ran on 64 cores. Without cloud burst, wall clock scales inversely with core count.
  3. *Inlet Invariance Violated:* In Courant-limited LES, changing wind speed from $8.00\text{ m/s}$ to $12.00\text{ m/s}$ directly moves the cost.
* **Implications of Time Step & Zero Courant Margin:** In the benchmark run, $\text{Max Courant number} = \mathbf{0.90}$ (hitting `maxCo 0.90` with average $\Delta t = 0.0022\text{ s}$). There is **ZERO Courant margin**. In the $12.00\text{ m/s}$ wind cases (50% velocity increase), $\Delta t$ must decrease by $\sim 33.33\%$ (to $\sim 0.0015\text{ s}$), increasing iteration count and solver wall clock by $\sim 46.60\%$.
* **Worth of the Projection Figure:** The projected figure represents an **idealized lower-bound floor** under uncoupled fluid-only assumptions at nominal wind speed. It is not a hard delivery date. A contingency factor of $1.40$ to $1.60$ is required for multi-region CHT scheduling ($\sim 6\text{h } 15\text{m}$ to $7\text{h } 00\text{m}$ per case; $\sim 37\text{h } 30\text{m}$ to $42\text{h } 00\text{m}$ for the matrix).
* **Attempt 3 Consumption vs. Authorized Case:** Attempt 3 consumed $\mathbf{6\text{h } 41\text{m}}$ ($401.00\text{ min}$, 64 cores, $424.30\text{ CPU-hours}$), which is $\mathbf{149.54\%}$ of an entire authorized production case ($4\text{h } 28\text{m}$)—burning $\mathbf{2\text{h } 13\text{m}}$ in excess time without producing any valid transient data.
* **Downstream Usability:** Flow fields from Attempt 3 are **ZERO (0%) USABLE** (corrupted by RANS damping and steady under-relaxation; cannot be used for restarts). The sole usable artifact is the **diagnostic verification of the $1.15\text{ s}$ puffing period ($0.87\text{ Hz}$)**, proving physical unsteadiness.

#### 5. Reviewer and Stamp Block
* Formal sign-off and concurrence executed by Marguerite Falk, PE (AZ PE #42798).
* Formal authorization, signature, and stamp executed by Gordon Selby, PE (AZ PE #48213).
* Firm Stamp Boundary Language included verbatim:  
  **"CFD thermal analysis only. Fire-resistance rating certified separately by others."**

The fully formatted Word technical note is saved and verified at `/filesystem/CFDME-2025-041_transient_solve_disposition_revA.docx`.