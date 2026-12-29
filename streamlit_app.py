MODELS = [
    "openai/gpt-oss-20b",
    "openai/gpt-oss-120b",
    "llama-3.3-70b-versatile",
]

def generate_ai(prompt):
    if not api_key:
        st.error("Please add your Groq API Key in Settings.")
        return None

    client = Groq(api_key=api_key)
    messages = [
        {
            "role": "system",
            "content": (
                "You are NEXORA AI, a professional "
                "content creation assistant. "
                "Generate original, engaging, "
                "well-formatted content in "
                + lang_names[language]
            )
        },
        {"role": "user", "content": prompt}
    ]

    last_error = None
    for model in MODELS:
        try:
            response = client.chat.completions.create(
                model=model,
                messages=messages,
                temperature=0.8,
                max_tokens=3000
            )
            return response.choices[0].message.content
        except Exception as e:
            last_error = e

    st.error(f"Groq API Error: {last_error}")
    return None
