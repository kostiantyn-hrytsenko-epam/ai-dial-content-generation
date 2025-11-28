from enum import StrEnum


class Model(StrEnum):
    gpt = "gpt-4o"
    gemini = "gemini-2.5-pro"
    claude = "claude-sonnet-4@20250514"
    dalle3 = "dall-e-3"
    gigm = "imagegeneration@005"
