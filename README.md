# Control de Asistencia de Trabajadores
## Descripción
Este proyecto permite a los trabajadores hacer check-in al entrar y check-out al salir. 
Cada trabajador elige su nombre y registra sus horas de entrada y salida. 
La ventana de administrador permite ver las horas trabajadas, configurar días festivos y aplicar tarifas especiales.

## Tecnologías utilizadas

- Python
- Tkinter (interfaz gráfica)
- SQLite (base de datos local)
- Arquitectura modular (DAO, Modelos y UI)

## Estructura del proyecto
```
control_asistencia/
│
├── main.py
├── asistencia.spec
├── icono.ico
│
├── dao/
│   ├── asistencia_dao.py
│   ├── festivo_dao.py
│   ├── tarifa_dao.py
│   └── trabajador_dao.py
│
├── database/
│   ├── conexion.py
│   └── init_db.py
│
├── db/
│   └── asistencia.db
│
├── modelos/
│   ├── asistencia_model.py
│   ├── festivo_model.py
│   ├── tarifa_model.py
│   └── trabajador_model.py
│
├── ui/
│   ├── ventana_trabajador.py
│   ├── ventana_admin.py
│   └── ventana_reportes.py
│
├── imagenes/
│   └── logo e imágenes del sistema
│
└── evidencias/
```
## Explicación técnica

El sistema fue desarrollado utilizando Python con interfaz gráfica en Tkinter y una base de datos SQLite local.

El proyecto sigue una arquitectura modular separando responsabilidades:

- **UI:** contiene las ventanas del sistema para trabajador, administrador y reportes.
- **Modelos:** representan las entidades del sistema como trabajador, asistencia, tarifas y festivos.
- **DAO:** se encarga del acceso a datos y comunicación con la base de datos.
- **Database:** maneja la conexión y la inicialización de la base de datos.

El flujo general del sistema es:

1. El trabajador selecciona su nombre y registra entrada o salida.
2. La información se guarda en la base de datos SQLite.
3. El administrador puede consultar horas trabajadas y configurar días festivos o tarifas especiales.
4. El sistema genera informes de pago basados en la información registrada.

## Evidencias

![ventana_principal](evidencias/principal.png)
![checkbos_nombres](evidencias/buscar_trabajador.png)
![la_entrada](evidencias/check_in.png)
![la_salida](evidencias/check_out.png)
![ventana_administrador](evidencias/administrador.png)
![informe_pago](evidencias/informe.png)