"""The client against a mocked API (responses). Nothing here touches the network."""
import base64
import json
from email.parser import BytesParser
from email.policy import HTTP

import pytest
import requests
import responses

import namu
from namu import (
    APIConnectionError, APITimeoutError, AuthenticationError, BadRequestError, InternalServerError, Namu, NamuError,
    NothingHeardError, PayloadTooLargeError, PermissionDeniedError, QuotaExceededError, RateLimitError,
    UnsupportedAudioError,
)

BASE = "https://api.namuai-lab.com"
KEY = "namu_sk_" + "a" * 43


@pytest.fixture(autouse=True)
def no_sleep(monkeypatch):
    monkeypatch.setattr(namu._client.time, "sleep", lambda s: None)


@pytest.fixture
def client():
    return Namu(api_key=KEY)


def err(status, type, message="m", request_id="rid"):
    return responses.Response("POST", "", status=status, json={"error": {"type": type, "message": message, "request_id": request_id}})


def form(request):
    """The fields of a multipart request, by name."""
    head = f"Content-Type: {request.headers['Content-Type']}\r\n\r\n".encode()
    message = BytesParser(policy=HTTP).parsebytes(head + request.body)
    return {part.get_param("name", header="content-disposition"): part.get_payload(decode=True)
            for part in message.iter_parts()}


def turn(**fields):
    wav = base64.b64encode(b"RIFF").decode()
    return {"model": "voice-agent", "voice": "female-1", "persona": "female-1", "language": "ha", "session_id": None,
            "heard": "sannu", "reply": "Lafiya lau", "audio": wav, "sample_rate": 24000, "audio_seconds": 3.0, **fields}


@responses.activate
def test_speech_sends_json_and_returns_bytes(client):
    responses.post(f"{BASE}/v1/speech", body=b"OggS...", headers={"X-Audio-Seconds": "2.4"}, content_type="audio/ogg")
    audio = client.speech("Fofo! Mate ni go?", voice="male-2", language="dje", format="opus")
    assert audio == b"OggS..."
    call = responses.calls[0].request
    assert json.loads(call.body) == {"text": "Fofo! Mate ni go?", "voice": "male-2", "format": "opus", "language": "dje"}
    assert call.headers["Authorization"] == f"Bearer {KEY}"
    assert call.headers["User-Agent"] == f"namu-python/{namu.__version__}"


@responses.activate
def test_speech_sends_no_voice_by_default(client):
    # The API then speaks with the language's default voice (Hausa when no language is given).
    responses.post(f"{BASE}/v1/speech", body=b"RIFF")
    client.speech("Sannu")
    client.speech("Fofo!", language="dje")
    assert json.loads(responses.calls[0].request.body) == {"text": "Sannu", "format": "wav"}
    assert json.loads(responses.calls[1].request.body) == {"text": "Fofo!", "format": "wav", "language": "dje"}


@responses.activate
def test_speech_sends_any_voice_string_unchanged(client):
    responses.post(f"{BASE}/v1/speech", body=b"RIFF")
    client.speech("Sannu", voice="my-voice")
    assert json.loads(responses.calls[0].request.body)["voice"] == "my-voice"


@responses.activate
@pytest.mark.parametrize("make", [lambda p: str(p), lambda p: p, lambda p: p.read_bytes(), lambda p: open(p, "rb")])
def test_transcribe_accepts_paths_bytes_and_files(client, tmp_path, make):
    note = tmp_path / "note.ogg"
    note.write_bytes(b"OggS\x00voice")
    responses.post(f"{BASE}/v1/transcribe", json={"model": "speech-recognition", "text": "sannu", "language": "ha", "audio_seconds": 2.0})
    result = client.transcribe(make(note), language="ha")
    assert result["text"] == "sannu"
    body = responses.calls[0].request.body
    assert b'name="file"' in body and b"OggS\x00voice" in body and b'name="language"' in body


@responses.activate
def test_translate_text_and_audio(client, tmp_path):
    responses.post(f"{BASE}/v1/translate", json={"model": "translation", "source": "ha", "target": "fr", "source_text": "x", "text": "y", "characters": 1})
    out = client.translate("Ina kwana?", source="ha", target="fr")
    assert out["text"] == "y"
    assert json.loads(responses.calls[0].request.body) == {"text": "Ina kwana?", "include_audio": False, "target": "fr", "source": "ha"}

    clip = tmp_path / "q.wav"
    clip.write_bytes(b"RIFF")
    client.translate(audio=clip, target="ha", include_audio=True)
    body = responses.calls[1].request.body
    assert b'name="include_audio"' in body and b"true" in body and b'name="target"' in body


def test_translate_needs_text_or_audio(client):
    with pytest.raises(ValueError):
        client.translate()
    with pytest.raises(ValueError):
        client.translate("x", audio=b"y")


@responses.activate
def test_converse_sends_no_voice_by_default(client):
    # The API then answers with the language's female-1.
    responses.post(f"{BASE}/v1/converse", json=turn(session_id="s1"))
    out = client.converse(b"RIFF", session_id="s1")
    assert out["reply"] == "Lafiya lau" and base64.b64decode(out["audio"]) == b"RIFF" and out["voice"] == "female-1"
    assert form(responses.calls[0].request) == {"file": b"RIFF", "session_id": b"s1"}


@responses.activate
@pytest.mark.parametrize("kwargs, sent", [
    ({"voice": "male-1", "language": "dje"}, {"voice": b"male-1", "language": b"dje"}),
    ({"persona": "female-2"}, {"persona": b"female-2"}),                     # deprecated, still sent alone
    ({"voice": "male-3", "persona": "female-2"}, {"voice": b"male-3"}),      # voice wins: persona is not sent
    ({"voice": "my-voice"}, {"voice": b"my-voice"}),                         # any string, unchanged
])
def test_converse_sends_voice_or_the_deprecated_persona(client, kwargs, sent):
    responses.post(f"{BASE}/v1/converse", json=turn())
    client.converse(b"RIFF", **kwargs)
    assert form(responses.calls[0].request) == {"file": b"RIFF", **sent}


@responses.activate
def test_catalogue_needs_no_key():
    responses.get(f"{BASE}/v1/voices", json={"data": [
        {"id": "female-1", "language": "ha", "languages": ["ha"], "gender": "female", "default": True,
         "description": "Female voice 1 in Hausa", "emotions": ["neutral"]}]})
    responses.get(f"{BASE}/v1/models", json={"data": [{"id": "speech-synthesis", "task": "speech", "endpoint": "/v1/speech", "scope": "speech", "languages": ["ha"], "status": "beta"}]})
    keyless = Namu(api_key="")
    voices = keyless.voices()
    assert [(v["language"], v["id"], v["default"]) for v in voices] == [("ha", "female-1", True)]
    assert keyless.models()[0]["status"] == "beta"
    assert "Authorization" not in responses.calls[0].request.headers
    assert responses.calls[0].request.url == f"{BASE}/v1/voices"


@responses.activate
def test_voices_of_one_language():
    responses.get(f"{BASE}/v1/voices", json={"data": []})
    Namu(api_key="").voices("dje")
    Namu(api_key="").voices(language="kr")
    assert [c.request.url for c in responses.calls] == [f"{BASE}/v1/voices?language=dje", f"{BASE}/v1/voices?language=kr"]


@responses.activate
def test_usage(client):
    responses.get(f"{BASE}/v1/usage", json={"month_audio_seconds_used": 312.4, "month_audio_seconds_limit": 1800.0})
    assert client.usage()["month_audio_seconds_limit"] == 1800.0


def test_missing_key_raises_before_any_request(monkeypatch):
    monkeypatch.delenv("NAMU_API_KEY", raising=False)
    with pytest.raises(AuthenticationError) as e:
        Namu().speech("x")
    assert e.value.type == "missing_api_key" and e.value.status == 401


def test_environment(monkeypatch):
    monkeypatch.setenv("NAMU_API_KEY", KEY)
    monkeypatch.setenv("NAMU_BASE_URL", "https://example.test/")
    c = Namu()
    assert c.api_key == KEY and c.base_url == "https://example.test"


@responses.activate
@pytest.mark.parametrize("status,type,cls", [
    (400, "unknown_voice", BadRequestError), (401, "invalid_api_key", AuthenticationError),
    (403, "insufficient_scope", PermissionDeniedError), (413, "text_too_long", PayloadTooLargeError),
    (415, "unsupported_audio", UnsupportedAudioError), (422, "nothing_heard", NothingHeardError),
    (429, "quota_exceeded", QuotaExceededError), (500, "internal_error", InternalServerError),
])
def test_errors_map_to_classes_and_are_not_retried(client, status, type, cls):
    responses.post(f"{BASE}/v1/speech", status=status, json={"error": {"type": type, "message": "why", "request_id": "r1"}})
    with pytest.raises(cls) as e:
        client.speech("x")
    assert isinstance(e.value, NamuError)
    assert (e.value.status, e.value.type, e.value.message, e.value.request_id) == (status, type, "why", "r1")
    assert len(responses.calls) == 1  # 4xx and 500 are not retried; quota_exceeded never


@responses.activate
def test_rate_limited_is_retried_after_retry_after(client, monkeypatch):
    slept = []
    monkeypatch.setattr(namu._client.time, "sleep", slept.append)
    responses.post(f"{BASE}/v1/speech", status=429, headers={"Retry-After": "3"}, json={"error": {"type": "rate_limited", "message": "m", "request_id": "r"}})
    responses.post(f"{BASE}/v1/speech", body=b"RIFF")
    assert client.speech("x") == b"RIFF"
    assert slept == [3.0] and len(responses.calls) == 2


@responses.activate
def test_upstream_errors_retry_then_give_up(client):
    for _ in range(4):
        responses.post(f"{BASE}/v1/speech", status=502, json={"error": {"type": "upstream_error", "message": "m", "request_id": "r"}})
    with pytest.raises(InternalServerError):
        client.speech("x")
    assert len(responses.calls) == 4  # first try + 3 retries


@responses.activate
def test_rate_limit_class_hierarchy(client):
    responses.post(f"{BASE}/v1/speech", status=429, json={"error": {"type": "rate_limited", "message": "m", "request_id": "r"}})
    with pytest.raises(RateLimitError) as e:
        Namu(api_key=KEY, max_retries=0).speech("x")
    assert not isinstance(e.value, QuotaExceededError)


@responses.activate
def test_non_json_error_still_has_request_id(client):
    responses.post(f"{BASE}/v1/speech", status=503, body="Service Unavailable", headers={"X-Request-Id": "gw-1"})
    with pytest.raises(InternalServerError) as e:
        Namu(api_key=KEY, max_retries=0).speech("x")
    assert e.value.type == "http_error" and e.value.request_id == "gw-1"


@responses.activate
def test_network_errors(client):
    responses.post(f"{BASE}/v1/speech", body=requests.ConnectionError("down"))
    with pytest.raises(APIConnectionError):
        Namu(api_key=KEY, max_retries=1).speech("x")
    assert len(responses.calls) == 2
    responses.reset()
    responses.post(f"{BASE}/v1/speech", body=requests.Timeout("slow"))
    with pytest.raises(APITimeoutError):
        Namu(api_key=KEY, max_retries=0).speech("x")


def test_context_manager_closes_its_session():
    with Namu(api_key=KEY) as c:
        assert repr(c) == "Namu(base_url='https://api.namuai-lab.com')"


@responses.activate
def test_converse_sends_the_language_only_when_given(client):
    responses.post(f"{BASE}/v1/converse", json=turn(voice="male-1", persona="male-1", language="ff"))
    responses.post(f"{BASE}/v1/converse", json=turn())
    out = client.converse(b"RIFF", voice="male-1", language="ff")
    assert out["language"] == "ff" and out["voice"] == "male-1"
    assert form(responses.calls[0].request)["language"] == b"ff"
    client.converse(b"RIFF")
    assert "language" not in form(responses.calls[1].request)
