"""The shapes of the API's JSON answers, as typed dictionaries. Responses are plain dicts: index them as usual."""
from __future__ import annotations

import sys
from typing import List, Optional

if sys.version_info >= (3, 11):
    from typing import Literal, NotRequired, TypedDict
else:  # pragma: no cover
    from typing_extensions import Literal, NotRequired, TypedDict

__all__ = ["Language", "Voice", "SpeechFormat", "Transcription", "Translation", "ConverseTurn", "Usage", "Model",
           "VoiceInfo"]

Language = Literal["ha", "dje", "fr", "ff", "kr", "tmh"]
"""`ha` Hausa, `dje` Zarma, `ff` Fulfulde, `kr` Kanuri, `tmh` Tamasheq, `fr` French."""

Voice = Literal["female-1", "female-2", "female-3", "male-1", "male-2", "male-3", "male-4", "male-5"]
"""A voice is a language plus a number: `female-1` in Hausa and `female-1` in Zarma are two different voices.
`voices()` lists the numbers of each language. Methods take any string too, so a voice added later works without an
update."""

SpeechFormat = Literal["wav", "mp3", "opus"]


class Transcription(TypedDict):
    model: str
    text: str
    """What was said, in lower case, without punctuation."""
    language: str
    audio_seconds: float
    """The length of the audio sent: what was counted."""


class Translation(TypedDict):
    model: str
    source: str
    target: str
    source_text: str
    """The text sent, or what was heard in the audio."""
    text: str
    """The translation."""
    characters: NotRequired[int]
    """Text requests: the characters translated."""
    audio_seconds: NotRequired[float]
    """Audio requests: the length of the audio sent."""
    audio: NotRequired[Optional[str]]
    """With include_audio: the translation spoken, base64 WAV."""


class ConverseTurn(TypedDict):
    model: str
    voice: str
    """The voice that answered: the one you asked for, or the language's default number."""
    persona: str
    """Deprecated: the same value as `voice`, kept for older code."""
    language: str
    """The language of the turn: what the person spoke and the agent answered in."""
    session_id: Optional[str]
    heard: str
    """What the person said, as text."""
    reply: str
    """The answer, as text."""
    audio: str
    """The answer spoken, base64 WAV."""
    sample_rate: int
    audio_seconds: float
    """Audio sent plus the reply: what was counted."""


class Usage(TypedDict):
    month_audio_seconds_used: float
    month_audio_seconds_limit: float


class Model(TypedDict):
    id: str
    task: str
    endpoint: str
    scope: str
    languages: List[str]
    status: str
    """`beta` or `research`."""


class VoiceInfo(TypedDict):
    id: str
    """The voice's number in its language, such as `female-1`."""
    language: str
    """The voice's language. A number means something only with its language."""
    languages: List[str]
    """The same language, as a list, kept for older code."""
    gender: Literal["female", "male"]
    default: bool
    """True for the voice that speaks when a request in this language names none."""
    description: str
    """Such as "Female voice 1 in Hausa"."""
    emotions: List[str]
    """The emotions the voice has in this language, such as `neutral`."""
