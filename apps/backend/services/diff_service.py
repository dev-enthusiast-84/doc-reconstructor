# Diff servicefrom difflib import unified_diff

def generate_diff(original: str, ai: str):
    diff = unified_diff(
        original.splitlines(),
        ai.splitlines(),
        lineterm=""
    )
    return "\n".join(diff)