# Streamlit Chatbot

A software integration exercise using Streamlit and an external model API. The application handles session state, constructs API requests, streams responses and stores conversation turns.

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run streamlit_app.py
```

Check the historical model configuration against current API documentation before running. Keep credentials outside version control.

## Limitations

The project does not implement model training or inference internals. Production authentication, secret management, privacy, rate limits, dependency security and systematic model evaluation remain unverified. No domain accuracy, factuality or safety performance is established.
