"""Основные функции библиотеки."""


def describe(data: list[float]) -> dict:
    """Возвращает базовую статистику по списку значений."""
    if not data:
        raise ValueError("Список не может быть пустым")
    n = len(data)
    mean = sum(data) / n
    sorted_data = sorted(data)
    mid = n // 2
    median = sorted_data[mid] if n % 2 != 0 else (sorted_data[mid - 1] + sorted_data[mid]) / 2
    return {
        "count": n,
        "mean": round(mean, 4),
        "median": median,
        "min": min(data),
        "max": max(data),
    }


def density(population: int, area_km2: float) -> float:
    """Вычисляет плотность населения (чел/км²)."""
    if area_km2 <= 0:
        raise ValueError("Площадь должна быть положительной")
    return round(population / area_km2, 2)


def normalize(data: list[float]) -> list[float]:
    """Нормализует список значений в диапазон [0, 1]."""
    if not data:
        raise ValueError("Список не может быть пустым")
    mn, mx = min(data), max(data)
    if mn == mx:
        return [0.0] * len(data)
    return [round((x - mn) / (mx - mn), 4) for x in data]