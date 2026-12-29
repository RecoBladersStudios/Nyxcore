from crystal.reasoning.engine import CrystalEngine

def test_demo_greeting():
    assert 'NYXCORE' in CrystalEngine().respond('hello', [])

def test_calculation():
    assert '144' in CrystalEngine().respond('calculate 12 * 12', [])
