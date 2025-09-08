import json

def build_fast_prompt(user_message: str) -> str:
    return (
        'SYSTEM: assistant for scheduling; respond only with JSON matching schema: '
        '{"intent":"<intent>","date":"YYYY-MM-DD","time":"HH:MM","confirm_text":"<short message for patient>"}. '
        f'USER: {user_message}'
    )

def parse_response(text: str):
    try:
        return json.loads(text)
    except Exception:
        return {"raw": text}
