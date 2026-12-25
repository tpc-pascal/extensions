# `devkit-ai-strata`

Runs Strata on Kaggle with Qwen4 or Inkling models.

<p align="center">
  <a href="https://tpc-pascal.github.io/extensions/catalog/notebooks/devkit-ai-strata/"><img src="https://img.shields.io/badge/Open-%E2%86%92-7878FF?style=for-the-badge&labelColor=05052B" alt="Open →"></a>
</p>

## Requirements

- Kaggle account and API token.
- GPU `T4 x2` or `P100`.
- Internet enabled.

## Usage

Open the launcher, choose the notebook settings, paste `kaggle.json` or a `KGAT_` token, check Kaggle status, then push.

After pushing, run all cells in Kaggle:

- Web UI: `PUBLIC_URL`
- API: `PUBLIC_URL/v1`
- Monitor: `PUBLIC_URL/monitor.html`
- API key: `API_KEY`

## Files

- [Notebook](notebook.ipynb)
- [Launch page](index.html)
- [Proxy Worker](worker/worker.js)
- [Upstream notebook](https://github.com/mrbit-dev/document-repo-AI/blob/main/DEVKIT_AI_Strata_Kaggle_T4x2_P100_Cloudflare.ipynb)
