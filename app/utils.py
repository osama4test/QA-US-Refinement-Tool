def clean_ai_output(raw_output: str) -> str:
    raw_output = raw_output.strip()

    if raw_output.startswith("```"):
        raw_output = raw_output.strip("`")
        if raw_output.lower().startswith("json"):
            raw_output = raw_output[4:].strip()

    if raw_output.endswith("```"):
        raw_output = raw_output[:-3].strip()

    return raw_output
