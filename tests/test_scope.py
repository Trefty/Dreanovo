import pytest
from sentinel.scope import validate_target

@pytest.mark.parametrize("target", ["http://127.0.0.1:8000","http://lab:8000"])
def test_allowed(target):
    assert validate_target(target) == target

@pytest.mark.parametrize("target", ["https://example.invalid","http://localhost:8000","http://127.0.0.1:8001","http://lab:8000/path","http://user@lab:8000","http://lab:8000?x=1","http://lab:8000#fragment"])
def test_denied(target):
    with pytest.raises(ValueError):
        validate_target(target)
