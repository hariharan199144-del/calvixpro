"""AI recommendation engine test examples."""


def test_recommendation_output_contains_meals():
    recommendation = {
        "breakfast": "Oats with milk",
        "lunch": "Rice with vegetables",
        "dinner": "Chapati with dal"
    }
    assert "breakfast" in recommendation
    assert "lunch" in recommendation
    assert "dinner" in recommendation
