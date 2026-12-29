import pytest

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

def test_additional_purchase_updates_quantity_and_purchase_price():
    holding = Holding("AAPL", "2024-01-01", 100.00, 10) # Create a sample holding for testing
    
    holding.additional_purchase(120, 5) # This makes a second purchase of the APPL holding, 5 shares at £120 per share
    assert holding.quantity == 15 # Has quantity of aapl holding updated to 15 shares
    assert holding.purchase_price == pytest.approx(1600/15)
    # Check if the additional purchase of 5 shares at £120 is correctly reflected in the holding's quantity and purchase price
