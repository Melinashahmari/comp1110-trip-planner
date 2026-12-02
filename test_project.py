
"""Tests for Trip Planner."""

from project import calculate_cost, check_budget, find_destinations


def test_calculate_cost():
    """Test normal costs and zero costs."""
    assert calculate_cost(100, 5, 200, 100) == 800
    assert calculate_cost(150, 3, 100, 50) == 600
    assert calculate_cost(0, 0, 0, 0) == 0


def test_check_budget():
    """Test below, above and equal to the budget."""
    assert check_budget(800, 1000) == True
    assert check_budget(1200, 1000) == False
    assert check_budget(1000, 1000) == True


def test_find_destinations():
    """Test affordable and unaffordable destinations."""
    destinations = {
        "Banff": 500,
        "Toronto": 800,
        "Paris": 1500
    }

    assert find_destinations(destinations, 800) == ["Banff", "Toronto"]
    assert find_destinations(destinations, 1500) == ["Banff", "Toronto", "Paris"]
    assert find_destinations(destinations, 100) == []
