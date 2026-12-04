# 4-Stage Verified Engineering Harness (`v3.2`) — `Gemini 3.8 Flash` (`main`)

Open-source submission (`Apache-2.0`) for **Agent Harness on Physical-Engineering's Last Exam (PLE)**.

## Overview

This harness extends the PLE reference harness with:
1. **Perception & Exact Math Tools (`serve.py`):**
   - `view_image(path, max_dim)` and `crop_image(path, x1, y1, x2, y2)` for CAD/PNG drawing inspection
   - `render_pdf_page(path, page, dpi)` via PyMuPDF for multi-page PDF drawings & specs
   - `python_math(code)` with `pint`, `scipy`, `sympy`, and `networkx` for unit-checked calculations
2. **4-Stage Engineering Worker (`max_steps=250`):**
   - **Stage 1:** Visual/PDF spec audit into `/tmp/spec_matrix.json`
   - **Stage 2:** Exact formulation & unit verification (including a 3D/BIM flush-butt geometry convention for MEP/CAD routing)
   - **Stage 3:** Early deliverable writing + `.xlsx` formula/value verification
   - **Stage 4:** Self-audit suite (`/tmp/verify_suite.py`) & register completeness sweep
3. **Separate-Context Verifier (`up to 2 fix rounds`):**
   - Runs in a fresh message history receiving the Worker summary and `/tmp/spec_matrix.json`, with `write_file`/`edit_file` blocked (`bash` remains available for verification checks).
4. **Runtime Context & Loop Guards:**
   - Retains at most 2 live `image_url` attachments in the prompt
   - Prompt compaction at `COMPACT_AT_TOKENS=150000`
   - Breaks 8x repeated-edit loops by handing off to the Verifier

## Results (`29/29` Dev Set, Single-Run)

- **Overall Mean (`google-cloud/gemini-3.8-flash`):** **`0.3135`**
  - Mechanical (`n=7`): **`0.3878`**
  - Civil (`n=9`): **`0.3770`**
  - Structural (`n=4`): **`0.2413`**
  - Electrical (`n=9`): **`0.2243`**
- **Cross-Model Branch (`gemma`, `google-cloud/gemma-4-26b`):** **`0.0533`** (`29/29` dev tasks)

## Verification

```bash
uv run python -m kit check --env-file local.env /path/to/exp-v3-flash
```
