"""Against the real API, only the endpoints and errors that cost nothing: run with NAMU_LIVE=1 pytest -m live."""
import os

import pytest

from namu import AuthenticationError, Namu

pytestmark = [pytest.mark.live, pytest.mark.skipif(os.environ.get("NAMU_LIVE") != "1", reason="set NAMU_LIVE=1")]


def test_voices_and_models():
    c = Namu(api_key="")
    voices = c.voices()
    assert {("ha", "female-1"), ("dje", "female-1"), ("fr", "male-1")} <= {(v["language"], v["id"]) for v in voices}
    assert {v["id"] for v in voices if v["language"] == "ha" and v["default"]} == {"female-1"}
    assert {v["language"] for v in c.voices("dje")} == {"dje"}
    models = {m["id"]: m for m in c.models()}
    assert set(models) == {"speech-recognition", "speech-synthesis", "translation", "voice-agent"}
    assert {"ha", "dje", "fr"} <= set(models["speech-recognition"]["languages"])   # more languages may open


def test_unknown_key_is_refused_with_a_request_id():
    with pytest.raises(AuthenticationError) as e:
        Namu(api_key="namu_sk_" + "0" * 43, max_retries=0).speech("Sannu")
    assert e.value.type == "invalid_api_key" and e.value.request_id
