from numb3rs import validate

def test_format():
    assert validate('1.1.1.1') == True
    assert validate('1.1.1.1.1') == False
    assert validate('1.1.1') == False
    assert validate('1.1') == False
    assert validate('1') == False
    assert validate('') == False

def test_values():
    assert validate('256.1.2.3') == False
    assert validate('255.1.2.3') == True
    assert validate('1.256.2.3') == False
    assert validate('1.2.256.3') == False
    assert validate('1.2.3.256') == False
    assert validate('1.123.204.30') == True
    assert validate('011.1.1.1') == False
    assert validate('1.275.3.4') == False
    assert validate('cat')==False

