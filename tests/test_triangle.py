from mygeopy.triangle import hypot

def test_hypot():
    assert hypot(3, 4) == 5
    assert hypot(5, 0) == 5
    assert hypot(2, 1) != 2
