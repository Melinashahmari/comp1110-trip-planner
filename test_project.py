from project import (
    calculate_cost,
    check_budget,
    find_destinations,
    calculate_length,
    getBudget,
    getPreferences,
    match_activities,
    recommend_destination,
    display_trip
)

# Melina's tests

def test_calculate_cost():
    assert calculate_cost(100, 5, 200, 100) == 800
    assert calculate_cost(150, 3, 100, 50) == 600
    assert calculate_cost(0, 0, 0, 0) == 0


def test_check_budget():
    assert check_budget(800, 1000) == True
    assert check_budget(1200, 1000) == False
    assert check_budget(1000, 1000) == True


def test_find_destinations():
    destinations = {
        "Banff": 500,
        "Toronto": 800,
        "Paris": 1500
    }

    assert find_destinations(destinations, 800) == ["Banff", "Toronto"]
    assert find_destinations(destinations, 1500) == ["Banff", "Toronto", "Paris"]
    assert find_destinations(destinations, 100) == []
