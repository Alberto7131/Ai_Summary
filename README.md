<p align="center"><img src=".github/banner.svg" width="100%" alt="AI Document Summary: a document shrinking beside an empty box marked "AI model goes here""></p>

# AI Document Summary

**Paste a document, get a summary and a list of problems.** That's the plan. The page, the API and the Docker setup are here, and the AI is the missing piece.

> [!IMPORTANT]
> **You're welcome to read this code. To run, copy, change or share it, [ask me first](https://github.com/Shreyas3435/Ai_Summary/issues/new?title=Permission%20request&body=Who%20I%20am%3A%0A%0AWhat%20I%20want%20to%20use%3A%0A%0AWhat%20for%3A%0A).** It is not open source.
>
> **Want to help?** You can fork, run and change it to send a pull request. Start with [CONTRIBUTING.md](CONTRIBUTING.md).

## What's real today

| Part | State |
|---|---|
| Flask API with checks on the input | Works |
| Docker setup for both parts | Written, not tested lately |
| Summary | Placeholder: the same sentence for every document |
| Problem finder | Only looks for the word "error" |
| Page talking to the API | Doesn't connect yet, see the to-do list |

## How it fits together

```mermaid
flowchart LR
    U["Web page<br/>port 8080"] -.->|"not connected yet"| A["Flask API<br/>port 5000"]
    A --> V["Check the text"] --> S["Build the prompt"] --> M["AI model<br/>to be added"]
    style M stroke-dasharray: 6 5
```

## Run the API, once you have permission

```sh
cd backend
pip install -r requirements.txt
python app.py
```

<details>
<summary><b>Send it a document</b></summary>

```sh
curl -X POST http://localhost:5000/api/review \
  -H "Content-Type: application/json" \
  -d '{"text": "The report lists one error in section two."}'
```

```json
{
  "prompt_used": "Summarize the following document:\nThe report lists one error in section two.",
  "summary": "This document discusses key topics and highlights main points.",
  "issues": ["Possible error mentioned in document"]
}
```

Text shorter than 10 characters is refused.
</details>

<details>
<summary><b>Where is everything?</b></summary>

| Path | What it does |
|---|---|
| `backend/routes/review_routes.py` | The `POST /api/review` endpoint |
| `backend/ai_service.py` | Builds the prompt and returns the summary. A real model goes here |
| `backend/doc_service.py` | Checks the text before it is used |
| `frontend/` | The page, served by nginx |
</details>

## To do

- [ ] Connect the page. It calls `http://backend:5000`, a name that only exists inside Docker, so the browser can't reach it.
- [ ] Call a real model in `summarize_text()`.
- [ ] Replace `detect_issues()` with something smarter than a word search.

## Want to use it?

Ask, and tell me what you have in mind.

- [Open a permission request](https://github.com/Shreyas3435/Ai_Summary/issues/new?title=Permission%20request&body=Who%20I%20am%3A%0A%0AWhat%20I%20want%20to%20use%3A%0A%0AWhat%20for%3A%0A) (public, with the questions filled in)
- Email [shreyass3435@gmail.com](mailto:shreyass3435@gmail.com) if you'd rather keep it private

Please wait for a yes before you use anything. The full terms are in [LICENSE](LICENSE).
