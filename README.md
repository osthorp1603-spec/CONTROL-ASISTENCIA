# Worker Attendance Control
## Description

This project allows workers to check in when they arrive and check out when they leave.
Each worker selects their name and records their entry and exit times.
The administrator window allows viewing worked hours, configuring holidays, and applying special rates.

## Technologies used

- Python
- Tkinter (graphical interface)
- SQLite (local database)
- Modular architecture (DAO, Models, and UI)


## Project structure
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
The system was developed using Python with a graphical interface in Tkinter and a local SQLite database.

The project follows a modular architecture that separates responsibilities:

- **UI:** contains the system windows for worker, administrator, and reports.
- **Models:** represent the system entities such as worker, attendance, rates, and holidays.
- **DAO:** handles data access and communication with the database.
- **Database:** manages the connection and initialization of the database.

The system flow is:

1. The worker selects their name and records check-in or check-out.
2. The information is saved in the SQLite database.
3. The administrator can review worked hours and configure holidays or special rates.
4. The system generates payment reports based on the recorded information.


## Evidence

![ventana_principal](evidencias/principal.png)
![checkbos_nombres](evidencias/buscar_trabajador.png)
![la_entrada](evidencias/check_in.png)
![la_salida](evidencias/check_out.png)
![ventana_administrador](evidencias/administrador.png)
![informe_pago](evidencias/informe.png)
