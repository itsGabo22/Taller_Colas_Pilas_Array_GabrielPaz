# Amazon Hub — Simulador de Logística y Rutas de Entrega

Simulador de un centro de distribución que utiliza tres estructuras de datos:

- **Cola (FIFO):** Recepción de pedidos en orden de llegada.
- **Pila (LIFO):** Carga y descarga de paquetes en el camión.
- **Array 2-D:** Inventario de estanterías del almacén.

## Requisitos

- Python 3.8 o superior
- Streamlit
- Pandas

## Instalación

```bash
pip install streamlit pandas
```

## Cómo correrlo

```bash
cd AmazonHub
python -m streamlit run main.py
```

Se abre automáticamente en el navegador en `http://localhost:8501`.

## Estructura

```
AmazonHub/
├── main.py      # Lógica y aplicación completa
└── README.md
```