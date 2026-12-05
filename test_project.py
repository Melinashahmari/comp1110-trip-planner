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


# Mahsa's tests

def test_match_activities():
    assert match_activities("Banff", "Paris") == (
        ["hiking", "skiing"], ["shopping", "museums"]
    )
    assert match_activities("Miami", "Tokyo") == (
        ["swimming", "beach"], ["shopping", "sightseeing"]
    )
    assert match_activities("Vancouver", "Denver") == (
        ["hiking", "shopping"], ["hiking", "skiing"]
    )
    
def test_recommend_destination():
    destinations = {
        "Banff": 500,
        "Toronto": 800,
        "Paris": 1500
    }
    
    assert recommend_destination("Banff", "Toronto", destinations, 1000) == "Banff"
    assert recommend_destination("Paris", "Toronto", destinations, 1000) == "Toronto"
    assert recommend_destination("Banff", "Paris", destinations, 1000) == "Banff"
    assert recommend_destination("Banff", "Toronto", destinations, 200) is None

def test_display_trip(capsys):
    display_trip("Banff", 1050, ["hiking", "skiing"], 5)
    output = capsys.readouterr().out
    
    assert "Recommended destination: Banff" in output
    assert "Estimated cost: $ 1050" in output
    assert "Length of trip: 5 days" in output
    assert "['hiking', 'skiing']" in output
    
    display_trip(None, 0, [], 5)
    output = capsys.readouterr().out

    assert "No destination fits your budget." in output


# Isaac's Tests

from unittest.mock import patch

def test_calculate_length():
    with patch("builtins.input", side_effect=["12/1/2026", "12/5/2026"]):
        assert calculate_length() == 4
        
def test_getBudget():
    with patch("builtins.input", side_effect=["500"]):
        assert getBudget() == 500.0
        
 
       
def test_getPreferences():
    with patch("builtins.input", side_effect=["1", "2"]):
        assert getPreferences() == ("Banff", "Toronto")
        
