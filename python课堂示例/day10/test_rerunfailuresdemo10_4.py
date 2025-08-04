import pytest
import random
def add(a,b):
    return a+b;
#产生1-10之间的随机数
a=random.randint(1,10);
class TestAdd:

    def test_addx(self):
        assert add(1,4)==5;

    @pytest.mark.run(order=5)
    @pytest.mark.skipif(a>5,reason="未满足条件")
    def test_addy(self):
        assert add(1, 5) == 3;

    @pytest.mark.run(order=1)
    def test_addz(self):
        assert add(1, 8) == 9;

    def test_addm(self):
        assert add(1, 9) == 9;

    @pytest.mark.skip("未写完的用例")
    def test_addk(self):
        assert add(1, 12) == 9;

    def test_addp(self):
        assert add(1, 12) == 9;
