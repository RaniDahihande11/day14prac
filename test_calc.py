import pytest
from calc import add,sub,mul,div

def add_test():
    assert add(2,3) == 5

def sub_test():
    assert sub(3,2) == 1

def mul_test():
    assert mul(2,3) == 6

def div_test():
    assert div(10,2) == 5


def test_div_by_zero():
    with pytest.raises(ValueError):
        div(5, 0)



    