from holding import Holding # Import the Holding class from the holding module

def test_gain_loss():
    holding = Holding("AAPL", "2026-10-08", 100.0, 10, 110.0) # Create a sample holding for testing
    assert holding.gain_loss() == 100.0 # Check if the gain/loss calculation is correct

