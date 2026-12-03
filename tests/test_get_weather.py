from python_basics.pytest_basics import get_weather




def test_get_weather():
    assert get_weather(-5) == "Freezing"


def test_get_weather_conditions():
    assert get_weather(-5) == "Freezing"
    assert get_weather(10) == "Cold"
    assert get_weather(25) == "Warm"
    assert get_weather(35) == "Hot"


def test_get_weather_edge_cases():
    assert get_weather(0) == "Cold"
