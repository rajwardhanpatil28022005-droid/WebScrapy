import ollama


def extract_relevant_data(raw_text, user_query, model_name='llama3'):
    """Sends raw text chunks and user filter prompt to local Ollama instance."""
    truncated_text = raw_text[:8000]

    system_prompt = (
        "You are an advanced, precise web data extraction entity. Your objective is to extract "
        "only the details, figures, text segments, or semantic entities from the raw web text "
        "that explicitly relate to the user's search intent. Avoid conversational explanations; "
        "provide clean data points directly."
    )

    user_prompt = f"Target Query Goal: {user_query}\n\nRaw Extracted Web Content:\n{truncated_text}"

    try:
        response = ollama.chat(model=model_name, messages=[
            {'role': 'system', 'content': system_prompt},
            {'role': 'user', 'content': user_prompt}
        ])
        return response['message']['content']
    except Exception as e:
        return f"AI Engine processing failure: {str(e)}"