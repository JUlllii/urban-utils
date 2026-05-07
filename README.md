# urban-utils

Утилиты для анализа городских пространственных данных.

## Установка

```bash
pip install urban-utils
```

## Пример использования

```python
from urban_utils import describe, density, normalize

print(describe([10, 20, 30, 40, 50]))
# {'count': 5, 'mean': 30.0, 'median': 30, 'min': 10, 'max': 50}

print(density(1_000_000, 1500.0))
# 666.67

print(normalize([0, 5, 10]))
# [0.0, 0.5, 1.0]
```

## Ссылка на пакет

https://pypi.org/project/urban-utils/

## Версия
0.1.1