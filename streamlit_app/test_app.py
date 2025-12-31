import pytest
from streamlit.testing.v1 import AppTest


@pytest.mark.filterwarnings("ignore:coroutine")
def test_app():
    at = AppTest.from_file("Home.py", default_timeout=10)
    at.run()
    assert not at.exception
