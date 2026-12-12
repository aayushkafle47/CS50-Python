from bank import value

def test_b():
    assert value('HELLO')==0
    assert value('hello')==0
    assert value('hi')==20
    assert value('HI')==20
    assert value("What's up")==100

