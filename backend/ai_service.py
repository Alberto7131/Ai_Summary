def summarize_text(text):
    prompt = f"Summarize the following document:\n{text}"

    return {
        "prompt_used": prompt,
        "summary": "This document discusses key topics and highlights main points.",
        "issues": detect_issues(text)
    }

def detect_issues(text):
    if "error" in text.lower():
        return ["Possible error mentioned in document"]
    return []
