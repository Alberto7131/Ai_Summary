def summarize_text(text):
    prompt = f"Summarize the following document:\n{text}"

    word_count = len(text.split())
    char_count = len(text)

    return {
        "prompt_used": prompt,
        "summary": "This document discusses key topics and highlights main points.",
        "issues": detect_issues(text),
        "stats": {
            "word_count": word_count,
            "char_count": char_count
        }
    }


def detect_issues(text):
    if "error" in text.lower():
        return ["Possible error mentioned in document"]
    return []
