import pytest
def add(a,b):
    return a+b;

class TestAdd:

    def test_addx(self):
        assert add(1,4)==5;

    @pytest.mark.run(order=5)
    def test_addy(self):
        assert add(1, 5) == 3;

    @pytest.mark.run(order=1)
    def test_addz(self):
        assert add(1, 8) == 9;

    def test_addm(self):
        assert add(1, 9) == 9;
