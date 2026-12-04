# 4-Stage Verified Engineering Harness (`v3.2`) — `Gemma 4 26B` (`gemma`)

Cross-model branch (`Apache-2.0`) of **4-Stage Verified Engineering Harness** evaluated on **`google-cloud/gemma-4-26b`** across all **29/29 PLE dev tasks** (`0.0533` single-run mean).

## Differences vs `main` (`exp-v3-flash`)

- `model_api`: `google-cloud/gemma-4-26b` with `COMPACT_AT_TOKENS: "90000"` in `submission.yaml`
- **1-Pixel RGB Nudge (`_queue_pil_image`):** Disables PNG `optimize=True` and nudges pixel `(0, 0)` by 1 channel value when `R == G == B` everywhere so Vertex AI Gemma does not reject monochrome CAD/PDF images as `HTTP 400 Grayscale`
- **Consecutive `bash` Loop Breaker & Vision Tip:** Warns at 20 consecutive `bash` calls without file writes and stops at 35; reminds once to use `view_image`/`render_pdf_page` when `.png`/`.pdf` files are present
- **Empty-Verdict Guard:** Skips fix rounds when the Verifier returns an empty verdict

## Verification

```bash
uv run python -m kit check --env-file local.env /path/to/exp-v3-gemma
```
