import json


def test_example_env_documents_local_only_defaults():
    from pathlib import Path
    content = Path(".env.example").read_text(encoding="utf-8")
    assert "HOST=127.0.0.1" in content
    assert "COMPOSIO_MCP_URL=" in content


def test_arguments_must_be_json_object():
    assert isinstance(json.loads('{"repo":"demo"}'), dict)
    assert not isinstance(json.loads('[1,2]'), dict)
