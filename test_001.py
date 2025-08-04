import pytest
def add(a, b):
    return a + b
class TestA:
    def test_add(self):
        assert add(1, 2) == 3
    def test_sub(self):
        assert add(2, 3) == 4


