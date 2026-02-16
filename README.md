# previsao_tempo

Projeto Python pequeno para mapear `weather_code` do Open-Meteo/WMO para descricao em portugues e emitir alerta de risco de tempestade.

## Requisitos

- Python 3.10+

## Instalar (modo desenvolvimento)

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e .[dev]
```

## Uso rapido (exemplo)

O script de exemplo usa uma `row` estilo valores horarios do Open-Meteo.

```bash
python3 -m previsao_tempo.example
```

## Testes

```bash
pytest
```

## API

`describe_weather(weather_code: int, wind_gusts_10m: float | None = None, gust_threshold: float = 60.0) -> tuple[str, str | None]`

- Retorna `(descricao_em_portugues, aviso_ou_none)`.
- O aviso e emitido quando:
  - `weather_code` esta em `(95, 96, 99)`; ou
  - `weather_code == 82` e `wind_gusts_10m` foi informado e `wind_gusts_10m > gust_threshold`.
- `gust_threshold` deve usar a mesma unidade de `wind_gusts_10m` (ex.: km/h com km/h, m/s com m/s).
