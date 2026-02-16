"""Exemplo de uso com uma linha de dados estilo Open-Meteo."""

from .weathercode import describe_weather


def main() -> None:
    row = {
        "weather_code": 82,
        "wind_gusts_10m": 72.5,
    }

    description, warning = describe_weather(
        weather_code=int(row["weather_code"]),
        wind_gusts_10m=row.get("wind_gusts_10m"),
        gust_threshold=60.0,
    )

    print(f"Descricao: {description}")
    print(f"Aviso: {warning or 'nenhum'}")


if __name__ == "__main__":
    main()
