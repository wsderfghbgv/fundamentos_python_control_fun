# Fundamentos de Python: estructuras de control y funciones

Proyecto de evidencias para la actividad **GA1 220501093-04 AA1 EV02**.

## Estructura del proyecto

```text
fundamentos_python_control_fun/
├── README.md
└── src/
    ├── condicionales/
    │   ├── 01_if_basico.py
    │   ├── 02_if-else.py
    │   ├── 03_if-elif-else.py
    │   ├── 04_match-case.py
    │   └── 05_if_logicos_condicionales.py
    ├── iterativas/
    │   ├── 01_for_range.py
    │   ├── 02_while_break_continue.py
    │   └── 03_pass_else_bucles.py
    └── funciones/
        ├── 01_parametros_argumentos.py
        ├── 02_return.py
        └── 03_docstrings.py
```

## Requisitos

- Python 3.10 o superior (para usar `match-case`).
- Terminal (PowerShell, CMD o Bash).

## Ejecución de ejercicios

Desde la raíz del proyecto:

### Condicionales

```bash
python src/condicionales/01_if_basico.py
python src/condicionales/02_if-else.py
python src/condicionales/03_if-elif-else.py
python src/condicionales/04_match-case.py
python src/condicionales/05_if_logicos_condicionales.py
```

### Iterativas

```bash
python src/iterativas/01_for_range.py
python src/iterativas/02_while_break_continue.py
python src/iterativas/03_pass_else_bucles.py
```

### Funciones

```bash
python src/funciones/01_parametros_argumentos.py
python src/funciones/02_return.py
python src/funciones/03_docstrings.py
```

## Qué demuestra este proyecto

- Uso de estructuras condicionales: `if`, `if-else`, `if-elif-else`, `match-case`.
- Uso de operadores lógicos y evaluación de cortocircuito.
- Uso de estructuras iterativas: `for`, `range()`, `while`, `break`, `continue`, `pass` y `else` en bucles.
- Definición de funciones con parámetros, valores de retorno y docstrings.

## Versionamiento sugerido con Git

```bash
git init
git add .
git commit -m "Agregar ejercicios de condicionales, iterativas y funciones"
git branch -M main
git remote add origin <URL_DEL_REPOSITORIO>
git push -u origin main
```
