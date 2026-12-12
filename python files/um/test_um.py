from um import count

def test_casesensitive():
    assert count('UM Hello ji')==1
    assert count('um Hello ji')==1

def test_um_in_word():
    assert count('yummy man')==0
    assert count('yummy momo, um')==1
    assert count('umesh')==0
    assert count('yum')==0

def test_misspelled_um():
    assert count('umm hello')==0
    assert count('UM Hello ji, hi um')==2
