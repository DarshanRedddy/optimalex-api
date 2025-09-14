PROMPT_RULES = {
    ("Commercial Auto", "Structure", "Summary Report"): "Prompt 1",
    ("General Liability", "Summarize", "Deposition"): "Prompt 2",
    ("Commercial Auto", "Summarize", "Summons"): "Prompt 3",
    ("Workers Compensation", "Structure", "Medical Records"): "Prompt 4",
    ("Workers Compensation", "Summarize", "Summons"): "Prompt 5",
}

SITUATION_SYNONYMS = {
    "commercial auto": "Commercial Auto",
    "general liability": "General Liability",
    "workers compensation": "Workers Compensation",
    "worker’s compensation": "Workers Compensation",
    "workers’ compensation": "Workers Compensation",
    "workers comp": "Workers Compensation",
}

LEVEL_SYNONYMS = {
    "structure": "Structure",
    "summarize": "Summarize",
}

FILETYPE_SYNONYMS = {
    "medical records": "Medical Records",
    "deposition": "Deposition",
    "summons": "Summons",
    "summary report": "Summary Report",
}
