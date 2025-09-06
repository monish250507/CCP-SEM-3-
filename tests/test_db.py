# Unit tests for db functions
from backend import db

def test_load_careers():
    careers = db.load_careers()
    assert isinstance(careers, list)
    assert "name" in careers[0]
