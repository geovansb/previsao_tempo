from previsao_tempo.weathercode import describe_weather


def test_mapping_known_code_returns_portuguese_description() -> None:
    description, warning = describe_weather(0)
    assert description == "Céu limpo"
    assert warning is None


def test_warning_for_thunderstorm_codes() -> None:
    for code in (95, 96, 99):
        description, warning = describe_weather(code)
        assert description
        assert warning is not None


def test_warning_for_code_82_when_gust_above_threshold() -> None:
    _, warning = describe_weather(82, wind_gusts_10m=61.0, gust_threshold=60.0)
    assert warning is not None


def test_no_warning_for_code_82_when_gust_not_provided() -> None:
    _, warning = describe_weather(82, wind_gusts_10m=None, gust_threshold=60.0)
    assert warning is None


def test_no_warning_for_code_82_when_gust_below_or_equal_threshold() -> None:
    _, warning_equal = describe_weather(82, wind_gusts_10m=60.0, gust_threshold=60.0)
    _, warning_below = describe_weather(82, wind_gusts_10m=59.9, gust_threshold=60.0)
    assert warning_equal is None
    assert warning_below is None


def test_unknown_code_fallback() -> None:
    description, warning = describe_weather(999)
    assert description == "Código desconhecido (999)"
    assert warning is None
