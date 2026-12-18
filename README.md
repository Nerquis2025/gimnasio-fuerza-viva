# Gimnasio Fuerza Viva — IFT301, corte 2

## Integrantes
- Nerquis Alexander Carrera Gaibor
- Gonzalo Alexander Tierra Núñez

## Dominio
Gimnasio de barrio ficticio. Se mantienen las seis páginas y requisitos R1–R6 del primer corte: planes, horarios, solicitud de prueba, socios, pagos y reporte por plan.

## Avance 1
- Plantillas que heredan de base.html y enlaces con nombres de rutas.
- Plan, Socio, Pago, Clase y SolicitudPrueba, con claves foráneas, migración inicial, __str__ y registro en admin con list_display.
- Listado real con for, detalle por ID con 404 y reporte dinámico.
- Datos ficticios reproducibles con una fixture (3 socios de ejemplo, no los 200 del escenario).

## Avance 2
- CRUD de socios y pagos con ModelForm, instance para editar, CSRF y redirección tras guardar.
- Confirmación por GET y eliminación por POST. Se avisa al usuario de la eliminación en cascada de pagos al eliminar un socio.
- Cédula única de 10 dígitos, errores de validación visibles y monto positivo.
- Solicitud de clase de prueba guardada en la base.
- Planes y clases se administran desde Django admin; su CRUD web individual no se incluye.

## Instalación (Windows PowerShell)
Desde la carpeta que tiene manage.py:

    py -m venv .venv
    .venv\Scripts\python.exe -m pip install -r requirements.txt
    .venv\Scripts\python.exe manage.py migrate
    .venv\Scripts\python.exe manage.py loaddata datos_prueba
    .venv\Scripts\python.exe manage.py createsuperuser
    .venv\Scripts\python.exe manage.py runserver

Abrir http://127.0.0.1:8000/ y http://127.0.0.1:8000/admin/. Cargar la fixture una sola vez en una base de prueba, antes de crear registros propios. Para probar:

    .venv\Scripts\python.exe manage.py test

En Linux/macOS, usar python3 -m venv .venv y .venv/bin/python en lugar de .venv\Scripts\python.exe.

## Uso de IA
ChatGPT ayudó a adaptar el HTML del primer corte, proponer modelos, programar vistas, rutas y plantillas, preparar datos ficticios y pruebas. Ambos integrantes deben revisar, ejecutar, comprender y realizar aportaciones propias antes de entregar. Se conserva el material previo del equipo, incluido el logotipo SVG original.

## Alcance
Solo desarrollo académico local con datos ficticios. No publicar la aplicación con DEBUG=True ni usar datos reales. Inicio y páginas internas están abiertas para la revisión del avance; autenticación y protección de vistas son requisitos del avance 3. No se han incorporado observaciones del docente que no fueron proporcionadas.
