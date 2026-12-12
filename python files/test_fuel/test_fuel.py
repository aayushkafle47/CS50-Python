import pytest
from fuel import convert
from fuel import gauge

def test1():
    assert convert('4/5')==80
    assert convert("1/1")==100
    assert convert('0/1')==0
    assert convert('1/3')==33
    assert convert('2/3')==67
    with pytest.raises(ValueError):
        convert('cat/cat')
    with pytest.raises(ZeroDivisionError):
        convert('3/0')
    with pytest.raises(ValueError):
        convert('3:0')
    with pytest.raises(ValueError):
        convert('4/3')
    with pytest.raises(ValueError):
        convert('-1/2')
    with pytest.raises(ValueError):
        convert('1/-2')

def testgauge():
    assert gauge(100)=='F'
    assert gauge(99)=='F'
    assert gauge(0)=='E'
    assert gauge(1)=='E'
    assert gauge(25)=='25%'



