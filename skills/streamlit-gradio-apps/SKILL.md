---
name: streamlit-gradio-apps
description: Build interactive Python data and AI apps quickly with Streamlit and Gradio, covering choosing between them (Streamlit for dashboards and data apps, Gradio for model demos and ML interfaces, alternatives like Dash, Panel, Shiny for Python, NiceGUI), Streamlit's rerun execution model, widgets and layout (columns, tabs, sidebar, forms), session state, caching data and models (st.cache_data, st.cache_resource), charts, file uploads, chat interfaces for LLM apps (st.chat_message, gr.ChatInterface, streaming tokens), multipage apps, Gradio Blocks and event listeners, connecting to databases and APIs with secrets, authentication options, performance with large data, deployment (Streamlit Community Cloud, Hugging Face Spaces, Docker, cloud platforms), and common errors. Use when someone wants to turn a Python script, notebook or model into a web app, build an internal dashboard, or make a chatbot UI without frontend code.
---

# Streamlit and Gradio Apps

## 1. Context

What the app does (dashboard, data explorer, model demo, LLM chatbot, internal tool), users (just them, team, public), data sources, expected traffic, auth needs, and where it should run.

**Choosing**:
- **Streamlit**: data apps and dashboards, simple script-like code, rich widgets and layout.
- **Gradio**: ML model demos with input/output components, built-in API for each app, sharing via Hugging Face Spaces, strong chat UI.
- **Dash/Panel/Shiny for Python**: more control over callbacks and complex dashboards. **NiceGUI/Reflex**: more general web apps in Python.
Beyond a certain complexity (many users, complex state, custom UX), a proper web framework fits better.

## 2. Streamlit basics

```python
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Sales explorer", layout="wide")

@st.cache_data(ttl=600)                      # cache data results (serializable)
def load(path: str) -> pd.DataFrame:
    return pd.read_parquet(path)

df = load("sales.parquet")
region = st.sidebar.multiselect("Region", sorted(df.region.unique()))
view = df[df.region.isin(region)] if region else df

c1, c2 = st.columns(2)
c1.metric("Revenue", f"${view.revenue.sum():,.0f}")
c2.metric("Orders", f"{len(view):,}")
st.line_chart(view.groupby("date").revenue.sum())
st.dataframe(view, width="stretch")
```
Run with `streamlit run app.py`.

**Execution model**: the whole script reruns top to bottom on every interaction. Hence:
- Cache expensive work: `st.cache_data` for data (returns copies), `st.cache_resource` for shared objects (models, DB connections).
- Keep values across reruns with `st.session_state`.
- Group inputs in `st.form` to rerun only on submit; use `st.fragment` to rerun part of a page.

## 3. Streamlit chat (LLM app)

```python
import streamlit as st
from anthropic import Anthropic

client = Anthropic()  # reads ANTHROPIC_API_KEY from environment / st.secrets
if "messages" not in st.session_state:
    st.session_state.messages = []

for m in st.session_state.messages:
    st.chat_message(m["role"]).write(m["content"])

if prompt := st.chat_input("Ask something"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    st.chat_message("user").write(prompt)
    with st.chat_message("assistant"):
        with client.messages.stream(model="claude-sonnet-5-5", max_tokens=1024,
                                    messages=st.session_state.messages) as stream:
            reply = st.write_stream(stream.text_stream)
    st.session_state.messages.append({"role": "assistant", "content": reply})
```
(Use a current model ID; any provider's streaming iterator works with `st.write_stream`.)

## 4. Gradio basics

```python
import gradio as gr

def classify(text: str) -> dict:
    # replace with a real model
    return {"positive": 0.8, "negative": 0.2}

demo = gr.Interface(fn=classify, inputs=gr.Textbox(label="Review"), outputs=gr.Label(), examples=[["Great product!"]])
demo.launch()
```
- **Blocks** for custom layouts: `with gr.Blocks() as demo:` + `gr.Row()`, `gr.Column()`, `gr.Tab()`, and event listeners (`btn.click(fn, inputs, outputs)`).
- **Chat**: `gr.ChatInterface(fn)` where `fn(message, history)` returns or yields text (yield for streaming); in Gradio 6, history is always in messages format, with content as a list of content blocks.
- Each app exposes an API (Python/JS clients via `gradio_client`); `demo.queue()` manages concurrency for slow models.
- `share=True` creates a temporary public link (don't use for sensitive apps).

## 5. Data, secrets and connections

Secrets in `.streamlit/secrets.toml` (`st.secrets["db_url"]`, never commit) or environment variables; Streamlit's `st.connection` for SQL/Snowflake etc. with caching; Gradio uses environment variables / Spaces secrets. Validate uploads (type, size) and never execute uploaded code.

## 6. Multipage and structure

Streamlit: `st.navigation` with `st.Page` objects (or a `pages/` directory); move logic into modules and keep UI thin; test logic separately. Gradio: Tabs within Blocks or multiple apps mounted in FastAPI (`gr.mount_gradio_app`).

## 7. Authentication

Streamlit has built-in OIDC login (`st.login()`, `st.user`) in recent versions, configured in secrets; Community Cloud apps can be restricted to viewers; Gradio supports `auth=` for simple password protection and OAuth on Hugging Face Spaces. For sensitive internal data, put apps behind an identity-aware proxy or company SSO.

## 8. Performance

Load data once (cache), filter with Polars/DuckDB for large data (see polars-duckdb), aggregate before charting, paginate large tables, avoid recomputing on every widget change (forms/fragments), use `cache_resource` for models (loaded once per process), and for heavy ML use GPU-backed hosting and Gradio queue limits.

## 9. Deployment

- **Streamlit Community Cloud** (free, from a GitHub repo, public or limited private apps), **Hugging Face Spaces** (Gradio or Streamlit via Docker; free CPU tier; GPUs paid), **Docker** on Cloud Run, Fly.io, Render, Azure/AWS, or Snowflake (Streamlit in Snowflake).
- Pin dependencies (`requirements.txt`), set `server.headless`, and configure memory to fit data.

## 10. Common errors

- Widgets resetting / `DuplicateWidgetID`: give widgets unique `key`s; don't create widgets conditionally with changing keys.
- `StreamlitAPIException` modifying `session_state` after widget creation: set defaults before creating the widget or use callbacks (`on_change`).
- App slow on every click: missing caching or heavy work at top level.
- `UnhashableParamError` in cache: prefix the argument with `_` to skip hashing, or pass hashable inputs.
- Gradio outputs not updating: wrong component order in `outputs`, or function returns the wrong number of values.
- Out-of-memory on free hosting: smaller data/models, aggregate upstream.

## Output

A tool choice, a complete working app for their use case (layout, widgets, caching, state), chat/streaming code if it's an LLM app, secrets and data connection setup, auth approach, performance improvements, and deployment steps.
