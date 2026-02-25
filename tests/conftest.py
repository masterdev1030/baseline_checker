import pytest
from pathlib import Path

@pytest.fixture
def fixtures_dir() -> Path:
    return Path(__file__).parent / "fixtures"

@pytest.fixture
def etc_fixture(fixtures_dir: Path) -> Path:
    return fixtures_dir / "etc"
