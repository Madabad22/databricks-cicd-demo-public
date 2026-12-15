from utils import add_tax

def test_add_tax_default():
    assert add_tax(100) == 118.0

def test_add_tax_custom_rate():
    assert add_tax(200, 0.5) == 300.0