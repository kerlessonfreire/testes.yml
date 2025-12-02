# app.py
def soma(a, b):
    return a + b

# test_app.py
def test_soma():
    assert soma(1, 2) == 3
    assert soma(-1, 1) == 0
    assert soma(0, 0) == 0