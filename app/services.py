from typing import Dict, Tuple
from .exceptions import InvalidPromptError
from .prompts import PROMPT_RULES, SITUATION_SYNONYMS, LEVEL_SYNONYMS, FILETYPE_SYNONYMS

def _canonicalize(situation: str, level: str, file_type: str) -> Tuple[str, str, str]:
    s = SITUATION_SYNONYMS.get(situation, situation.title())
    l = LEVEL_SYNONYMS.get(level, level.title())
    f = FILETYPE_SYNONYMS.get(file_type, file_type.title())
    return s, l, f

def match_prompt(data: Dict[str, str]) -> str:
    s, l, f = _canonicalize(data["situation"], data["level"], data["file_type"])
    prompt = PROMPT_RULES.get((s, l, f))
    if not prompt:
        raise InvalidPromptError("No prompt found for provided filters.")
    return prompt
