# QA Automation Suite — FakeStore API

Suite de pruebas automatizadas desarrollada con **Python + Pytest** para validar endpoints de una API REST pública.

## Tecnologías
- Python 3.x
- Pytest
- Requests
- pytest-html

## Estructura
```
qa-automation-suite/
├── api/
│   └── fake_store.py       # Cliente HTTP para FakeStore API
├── tests/
│   ├── test_products.py    # 7 casos de prueba
│   ├── test_users.py       # 3 casos de prueba
│   └── test_carts.py       # 3 casos de prueba
├── reports/                # Reportes HTML automáticos
├── conftest.py
└── pytest.ini
```

## Cómo ejecutar
```bash
pip install -r requirements.txt
pytest
```

## Resultados
 13 pruebas ejecutadas — 13 passed

## Tipos de pruebas incluidas
-  Status code (200, 201)
-  Validación de campos obligatorios
-  Lógica de negocio (precios positivos, emails válidos)
-  Tiempo de respuesta (< 3 segundos)
-  Creación de recursos (POST)
-  Integridad de datos en carritos