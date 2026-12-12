from seasons import read_date
from seasons import date_func
import pytest
import sys
def test_inputformat():
    assert read_date('2002-06-25')== ('2002','06','25')
    assert read_date('1234-06-30')== ('1234','06','30')
    assert read_date('January 1, 1990')==None
    assert read_date('no date')==None
def test_date():
     with pytest.raises(SystemExit):
        date_func('2002-14-29')
     with pytest.raises(SystemExit):
        date_func('2002-1-32')
     with pytest.raises(SystemExit):
        date_func('January 1, 1990')
     with pytest.raises(SystemExit):
        date_func('hadjkahdkja')

