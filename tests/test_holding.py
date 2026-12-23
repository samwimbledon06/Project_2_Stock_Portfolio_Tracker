from holding import Holding # Import the Holding class from the holding module

def test_gain_loss():
    holding = Holding("AAPL", "2026-10-08", 100.0, 10, 110.0) # Create a sample holding for testing
    assert holding.gain_loss() == 100.0 # Check if the gain/loss calculation is correct

def test_market_value():
    holding = Holding("AAPL", "2026-10-08", 100.0, 10, 110.0) # Create a sample holding for testing
    assert holding.market_value() == 1100.0 # Check if the market value calculation is correct

def test_cost_basis():
    holding = Holding("AAPL", "2026-10-08", 100.0, 10, 110.0) # Create a sample holding for testing
    assert holding.cost_basis() == 1000.0 # Check if the cost basis calculation is correct

def test_zero_current_price():
    holding = Holding("AAPL", "2026-10-08", 100.0, 10, 0.0) # Create a sample holding with zero current price
    assert holding.gain_loss() == -1000.0 # Check if the gain/loss calculation handles zero current price correctly
    assert holding.market_value() == 0.0 # Check if the market value calculation handles zero current price correctly
    assert holding.cost_basis() == 1000.0 # Check if the cost basis calculation handles zero current price correctly
