ENTREGA FINAL DE PROYECTO - FEDERICO FARINA

## Propósito del proyecto

Este proyecto reúne un conjunto de pruebas automatizadas sobre dos tipos de aplicaciones. Por un lado, se prueba la interfaz de SauceDemo, cubriendo el login, la carga del inventario, el agregado de productos al carrito y el flujo completo de checkout. Por el otro, se prueban los servicios de ReqRes y Restful API, con operaciones GET, POST, PUT y DELETE, casos de error y una prueba de encadenamiento de peticiones.

El objetivo es aplicar buenas prácticas de automatización: separar la lógica de las páginas de los casos de prueba mediante el patrón Page Object Model, parametrizar los datos de entrada, incluir escenarios negativos, generar reportes con capturas de pantalla y registrar los pasos principales de cada prueba.

## Tecnologías utilizadas

- Python 3.13
- Pytest 8.4.1
- Selenium WebDriver 4.49.0
- Requests
- pytest-html 4.2.0
- pytest-check 3.0.3
- pytest-rerunfailures
- Google Chrome
- GitHub Actions

## Estructura del proyecto

```text
.
├── .github/
│   └── workflows/
│       └── tests.yml
├── data/
│   ├── products.json
│   └── users.csv
├── pages/
│   ├── cart_page.py
│   ├── checkout_complete_page.py
│   ├── checkout_step_one_page.py
│   ├── checkout_step_two_page.py
│   ├── inventory_page.py
│   └── login_page.py
├── tests/
│   ├── test_api.py
│   ├── test_cart.py
│   ├── test_checkout.py
│   ├── test_inventory.py
│   └── test_login.py
├── utils/
│   ├── logger.py
│   └── reader.py
├── conftest.py
├── pytest.ini
├── requirements.txt
└── README.md
```

`pages/` contiene los page objects, con los localizadores y las acciones de cada pantalla. 
`tests/` contiene los casos de prueba. 
`utils/` reúne las funciones de lectura de datos y el logger. 
`data/` guarda los archivos CSV y JSON que alimentan las pruebas. `conftest.py` define las fixtures y el hook que genera las capturas de pantalla. 
`.github/workflows/tests.yml` configura la ejecución en GitHub Actions. 
Los directorios `reports/` `logs/` se generan al ejecutar las pruebas y no se versionan.

Para incorporar una prueba nueva alcanza con crear un archivo en `tests/` y reutilizar los page objects, las fixtures y los lectores de datos. 

## ¿Cómo instalar las dependencias?

Se necesita Python 3.13 y Google Chrome instalado. Selenium 4 descarga el driver de Chrome automáticamente, así que no es necesario bajar `chromedriver` a mano.

```bash
git clone https://github.com/FedericoFarina01/proyecto-final-automation-testing-Farina-Federico.git
cd proyecto-final-automation-testing-Farina-Federico
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## ¿Cómo ejecutar las pruebas?

Para ejecutar la suite completa:

```bash
pytest
```

Son 14 pruebas en total: 8 de interfaz y 6 de API. También se puede ejecutar un archivo o una prueba en particular:

```bash
pytest tests/test_login.py
pytest tests/test_api.py
pytest tests/test_cart.py::test_agregar_producto_al_carrito
```

Las pruebas de interfaz corren en Chrome headless. Cada prueba recibe un navegador nuevo y lo cierra al finalizar, por lo que una falla no afecta a las demás y el orden de ejecución no altera el resultado. En cada corrida se generan el reporte HTML y el archivo de log.

En GitHub Actions la misma suite se ejecuta en cada push a `main` y en cada pull request hacia `main`.

## ¿Cómo interpretar los reportes generados?

Al finalizar la ejecución se genera `reports/report.html`. El archivo se abre en cualquier navegador y es autocontenido: no necesita conexión ni archivos adicionales. El reporte muestra el resumen de la corrida, el detalle de cada prueba con su estado y duración, y los registros de log capturados.

Si una prueba falla, se genera una captura de pantalla en `reports/screenshots/` con el nombre del test y la fecha/hora (`test_<nombre>_<fecha_hora>.png`). Esa captura también queda incrustada en el reporte HTML.

El log detallado se guarda en `logs/log_<fecha_hora>.log`, con la fecha, el nivel y el mensaje de cada paso ejecutado.

En GitHub Actions, el reporte se sube como artefacto `reporte-pytest-html`. Se puede descargar desde la página del workflow, incluso si la corrida falló.
