"""Mapeamento de weather_code Open-Meteo/WMO para portugues."""

WEATHER_CODE_MAP_PT: dict[int, str] = {
    0: "Céu limpo",
    1: "Predominantemente limpo",
    2: "Parcialmente nublado",
    3: "Encoberto",
    45: "Nevoeiro",
    48: "Nevoeiro com geada",
    51: "Garoa fraca",
    53: "Garoa moderada",
    55: "Garoa intensa",
    56: "Garoa congelante fraca",
    57: "Garoa congelante intensa",
    61: "Chuva fraca",
    63: "Chuva moderada",
    65: "Chuva forte",
    66: "Chuva congelante fraca",
    67: "Chuva congelante forte",
    71: "Neve fraca",
    73: "Neve moderada",
    75: "Neve forte",
    77: "Grãos de neve",
    80: "Pancadas de chuva fracas",
    81: "Pancadas de chuva moderadas",
    82: "Pancadas de chuva violentas",
    85: "Pancadas de neve fracas",
    86: "Pancadas de neve fortes",
    95: "Trovoada",
    96: "Trovoada com granizo fraco",
    99: "Trovoada com granizo forte",
}


def describe_weather(
    weather_code: int,
    wind_gusts_10m: float | None = None,
    gust_threshold: float = 60.0,
) -> tuple[str, str | None]:
    """Retorna descricao em PT e alerta de tempestade (ou None).

    Nota: ``gust_threshold`` deve usar a mesma unidade de ``wind_gusts_10m``.
    """

    description = WEATHER_CODE_MAP_PT.get(
        weather_code, f"Código desconhecido ({weather_code})"
    )

    warning: str | None = None

    if weather_code in (95, 96, 99):
        warning = "ALERTA: risco de tempestade (trovoadas/granizo)."
    elif (
        weather_code == 82
        and wind_gusts_10m is not None
        and wind_gusts_10m > gust_threshold
    ):
        warning = (
            "ALERTA: pancadas violentas com rajadas acima do limite, "
            "há risco de tempestade."
        )

    return description, warning
