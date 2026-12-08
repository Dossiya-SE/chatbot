# Streamlit Chatbot — API Integration Learning Artifact

## Scientific abstract

**Scope and maturity:** Software integration · learning artifact.

Demonstrates a Streamlit interface for external model APIs, session-state management, request construction, and streamed responses. It documents the autoregressive probability concept without implementing model training or inference internals. Production security, domain accuracy, and model evaluation are not established.

## Mathematics shown in the visual

A generic autoregressive factorization is

```math
p(y_{1:T}\mid x)=\prod_{t=1}^{T}p(y_t\mid x,y_{1:t-1}).
```

That equation explains the probability structure conceptually. **The repository does not implement model weights, training, attention kernels or inference internals.**

## Implemented path

`user input → Streamlit session state → API client → external model service → streamed response → stored assistant turn`

The committed code uses a historical hard-coded model configuration and should be checked against current API documentation before execution.

Completed text turns are saved together. API failures and incomplete or empty responses are not committed to session history. Mocked regression tests run without credentials or network access; they do not verify live API compatibility or model quality.

## Security / evaluation boundary

No API key should be committed. A production system would require secret management, authentication, rate/cost controls, logging/privacy rules, dependency security and systematic model evaluation.

This repository does **not** establish model training, RAG, agents, production security, factuality, domain accuracy or safety performance.

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run streamlit_app.py
```
