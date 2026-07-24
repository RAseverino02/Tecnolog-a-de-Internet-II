from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from html import escape

from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    PageBreak,
)


OUT = "Guia_Defensa_Sistema_Empleados.pdf"
BASE = r"C:\Users\ADMINISTRADO\Documents\UCE\TECNOLOGIAS DE INTERNET II\TI II"


styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name="TitleBlue", parent=styles["Title"], fontSize=20, leading=24, alignment=TA_CENTER, textColor=colors.HexColor("#0B2545"), spaceAfter=8))
styles.add(ParagraphStyle(name="SubTitle", parent=styles["Normal"], fontSize=12, leading=15, alignment=TA_CENTER, textColor=colors.HexColor("#1F4D78"), spaceAfter=18))
styles.add(ParagraphStyle(name="H1Blue", parent=styles["Heading1"], fontSize=15, leading=18, textColor=colors.HexColor("#2E74B5"), spaceBefore=12, spaceAfter=8))
styles.add(ParagraphStyle(name="H2Blue", parent=styles["Heading2"], fontSize=12.5, leading=15, textColor=colors.HexColor("#2E74B5"), spaceBefore=9, spaceAfter=5))
styles.add(ParagraphStyle(name="BodyTight", parent=styles["BodyText"], fontSize=9.5, leading=12, spaceAfter=5))
styles.add(ParagraphStyle(name="Small", parent=styles["BodyText"], fontSize=8.5, leading=10.5, spaceAfter=4))
styles.add(ParagraphStyle(name="CodeBlock", parent=styles["Code"], fontName="Courier", fontSize=8, leading=10, leftIndent=8, spaceBefore=4, spaceAfter=6))


def p(text, style="BodyTight"):
    return Paragraph(text, styles[style])


def code(text):
    safe = escape(text.strip("\n")).replace("\n", "<br/>")
    return Paragraph(safe, styles["CodeBlock"])


def table(headers, rows, widths):
    data = [[Paragraph(f"<b>{h}</b>", styles["Small"]) for h in headers]]
    for row in rows:
        data.append([Paragraph(str(c), styles["Small"]) for c in row])
    t = Table(data, colWidths=widths, repeatRows=1)
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#E8EEF5")),
        ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#9AA7B2")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 5),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
    ]))
    return t


def bullets(items):
    flow = []
    for item in items:
        flow.append(p(f"- {item}"))
    return flow


def numbered(items):
    flow = []
    for i, item in enumerate(items, 1):
        flow.append(p(f"{i}. {item}"))
    return flow


story = []
story.append(p("Guia de defensa y explicacion del codigo", "TitleBlue"))
story.append(p("Sistema de Gestion de Empleados - ASP.NET Core", "SubTitle"))
story.append(table(["Dato", "Valor"], [
    ["Carpeta base", BASE],
    ["Solucion", "EmpleadosSolution.slnx"],
    ["Base de datos", "EmpleadosProyecto2Db en SQL Server LocalDB"],
    ["Usuarios demo", "admin@empresa.local / Admin123$ | rrhh@empresa.local / Rrhh123$"],
    ["Verificacion", "dotnet build EmpleadosSolution.slnx | dotnet test EmpleadosSolution.slnx"],
], [1.45*inch, 5.05*inch]))
story.append(Spacer(1, 0.15*inch))

story.append(p("1. Resumen para iniciar", "H1Blue"))
story.append(p("Este proyecto es un Sistema de Gestion de Empleados desarrollado con ASP.NET Core. Tiene dos aplicaciones independientes: una MVC para operadores internos y una Web API REST para clientes externos. Ambas comparten base de datos mediante Empleados.Data, pero MVC no consume la API ni la API depende de MVC."))
story.append(code('"La capa Empleados.Data contiene modelo, reglas y servicios; Empleados.Mvc ofrece la interfaz web; Empleados.Api expone endpoints REST protegidos con JWT; y Empleados.Tests valida reglas de negocio."'))

story.append(p("2. Donde esta cada punto", "H1Blue"))
story.append(table(["Punto", "Archivo exacto", "Explicacion"], [
    ["Entidades", "Empleados.Data/Entidades/Empleado.cs:5, Departamento.cs:5, EstadoEmpleado.cs:3", "Clases que EF Core convierte en tablas y enum de estado."],
    ["DbContext", "Empleados.Data/EmpleadosDbContext.cs:8", "Hereda de IdentityDbContext para unir empleados, departamentos, usuarios y roles."],
    ["Relacion 1:N", "Empleados.Data/EmpleadosDbContext.cs:40", "Departamento tiene muchos empleados; Restrict evita borrar si hay empleados."],
    ["Seed catalogos", "Empleados.Data/EmpleadosDbContext.cs:52", "Inserta 3 departamentos y 10 empleados."],
    ["Seed usuarios", "Empleados.Data/Semillas/InicializadorIdentidad.cs:7", "Crea Admin/RRHH y usuarios demo."],
    ["Servicios", "Empleados.Data/Servicios/Empleados/ServicioEmpleado.cs:7", "Reglas: paginar, desactivar, reactivar, despedir y fotos."],
    ["API empleados", "Empleados.Api/Controllers/EmpleadosController.cs:14", "Endpoints REST de empleados."],
    ["Login JWT", "Empleados.Api/Controllers/AutenticacionController.cs:16", "Valida credenciales y genera token."],
    ["MVC empleados", "Empleados.Mvc/Controllers/EmpleadosController.cs:12", "Pantallas de empleados."],
    ["Vistas Razor", "Empleados.Mvc/Views/Empleados/*.cshtml", "HTML con Tag Helpers y validacion."],
    ["Prueba", "Empleados.Tests/ServicioEmpleadoTests.cs:11", "Empleado despedido no se modifica."],
], [1.35*inch, 2.45*inch, 2.7*inch]))

story.append(PageBreak())
story.append(p("3. Arquitectura", "H1Blue"))
story += bullets([
    "Empleados.Data: entidades, DbContext, migraciones, servicios, Identity y seed.",
    "Empleados.Mvc: interfaz web Razor/Bootstrap para RRHH y Admin; autenticacion por cookies.",
    "Empleados.Api: API REST para clientes externos; autenticacion JWT Bearer y Swagger.",
    "Empleados.Tests: pruebas unitarias con xUnit y EF InMemory.",
])
story.append(code("""Navegador interno -> Empleados.Mvc -> Empleados.Data -> SQL Server
Cliente externo   -> Empleados.Api -> Empleados.Data -> SQL Server
MVC y API no se llaman entre si; solo comparten Data y la base."""))

story.append(p("4. Capa Data", "H1Blue"))
story.append(p("Empleado.cs contiene foto, nombre, apellido, departamento, puesto, salario, fechas, direccion, telefono, correo y estado. Departamento.cs separa el catalogo para normalizacion. EstadoEmpleado.cs evita strings sueltos para Activo, Inactivo y Despedido."))
story.append(p("EmpleadosDbContext.cs configura el modelo con Fluent API: longitudes, required, indices unicos, decimal(18,2), conversion del enum a string y relacion uno a muchos. Tambien usa HasData para datos semilla."))
story.append(table(["Metodo de ServicioEmpleado", "Que hace"], [
    ["ObtenerPaginadoAsync", "Filtra por nombre/apellido/fecha, cuenta total y aplica Skip/Take."],
    ["CrearAsync", "Crea empleado activo y guarda CreadoEn."],
    ["ActualizarAsync", "Actualiza, excepto si esta Despedido."],
    ["DesactivarAsync", "Cambia a Inactivo, reversible."],
    ["ReactivarAsync", "Cambia a Activo."],
    ["DespedirAsync", "Cambia a Despedido y registra FechaTerminacion."],
    ["ActualizarFotoAsync", "Guarda la ruta relativa de la foto."],
], [2.0*inch, 4.5*inch]))

story.append(p("5. API", "H1Blue"))
story.append(p("Empleados.Api/Program.cs configura DbContext, Identity, JWT Bearer, CORS, AutoMapper, Swagger, middleware de errores y MapControllers. Los controladores usan atributos REST y no devuelven entidades directamente, sino DTOs."))
story.append(table(["Endpoint", "Uso"], [
    ["POST /api/Autenticacion/login", "Genera token JWT. Luego se usa en Swagger como Bearer TOKEN."],
    ["GET /api/Empleados", "Listado paginado con filtros page, pageSize, nombre, apellido, fechaContratacion."],
    ["GET /api/Empleados/{id}", "Detalle por id."],
    ["POST /api/Empleados", "Crear empleado con JSON."],
    ["PUT /api/Empleados/{id}", "Actualizar empleado no despedido."],
    ["PATCH /api/Empleados/{id}/desactivar", "Soft delete reversible."],
    ["PATCH /api/Empleados/{id}/reactivar", "Reactivar."],
    ["PATCH /api/Empleados/{id}/despedir", "Despido irreversible desde interfaz."],
    ["POST /api/Empleados/{id}/foto", "Subir JPG/PNG/WEBP menor de 2 MB."],
], [2.2*inch, 4.3*inch]))
story.append(p("Ejemplo login:", "H2Blue"))
story.append(code('{\n  "email": "admin@empresa.local",\n  "password": "Admin123$"\n}'))
story.append(p("Ejemplo crear empleado:", "H2Blue"))
story.append(code('{\n  "nombre": "Luis",\n  "apellido": "Mendez",\n  "departamentoId": 1,\n  "puesto": "Asistente RRHH",\n  "salario": 45000,\n  "fechaNacimiento": "1998-05-10",\n  "fechaContratacion": "2026-07-16",\n  "direccion": "Santo Domingo",\n  "telefono": "809-555-2222",\n  "correoElectronico": "luis.mendez@empresa.local"\n}'))

story.append(PageBreak())
story.append(p("6. MVC", "H1Blue"))
story.append(p("Empleados.Mvc/Program.cs configura Identity con cookies, rutas, servicios compartidos y la pagina inicial Empleados/Index. AccountController maneja login/logout. EmpleadosController maneja listado, detalle, crear, editar, desactivar, reactivar, despedir y fotos. DepartamentosController maneja catalogos con permisos Admin."))
story.append(table(["Pieza MVC", "Ubicacion", "Funcion"], [
    ["ModeloVistaInicioSesion", "ModelosVista/Auth/ModeloVistaInicioSesion.cs", "Correo, Contrasena, Recordarme."],
    ["ModeloFormularioEmpleado", "ModelosVista/Empleados/ModeloFormularioEmpleado.cs", "Formulario con campos e IFormFile Foto."],
    ["Index.cshtml", "Views/Empleados/Index.cshtml", "Tabla, filtros, acciones y paginacion."],
    ["_Form.cshtml", "Views/Empleados/_Form.cshtml", "Formulario reusable con asp-for y validation helpers."],
    ["_Layout.cshtml", "Views/Shared/_Layout.cshtml", "Menu, navegacion y logout."],
], [1.6*inch, 2.35*inch, 2.55*inch]))

story.append(p("7. Seguridad", "H1Blue"))
story += bullets([
    "MVC usa cookies con ASP.NET Core Identity.",
    "API usa JWT Bearer.",
    "Identity guarda PasswordHash; no se programa hashing manual.",
    "Admin puede todo; RRHH gestiona empleados pero no elimina departamentos.",
    "Authorize y Authorize(Roles=...) protegen controladores y acciones.",
])

story.append(p("8. Migraciones y base de datos", "H1Blue"))
story.append(code("""dotnet ef migrations add CreacionInicial --project Empleados.Data\\Empleados.Data.csproj --startup-project Empleados.Api\\Empleados.Api.csproj --context EmpleadosDbContext

dotnet ef database update --project Empleados.Data\\Empleados.Data.csproj --startup-project Empleados.Api\\Empleados.Api.csproj --context EmpleadosDbContext"""))

story.append(p("9. Demo recomendada", "H1Blue"))
story.append(p("MVC:", "H2Blue"))
story += numbered([
    "Ejecutar dotnet run --project Empleados.Mvc\\Empleados.Mvc.csproj.",
    "Iniciar sesion con admin@empresa.local / Admin123$.",
    "Mostrar listado, filtros, detalle, crear, editar y subir foto.",
    "Desactivar, reactivar y despedir.",
    "Explicar que despedido no se modifica.",
    "Mostrar Departamentos y restriccion de eliminacion.",
])
story.append(p("API:", "H2Blue"))
story += numbered([
    "Ejecutar dotnet run --project Empleados.Api\\Empleados.Api.csproj.",
    "Abrir /swagger.",
    "Login, copiar token, Authorize con Bearer TOKEN.",
    "Probar GET, POST, PUT, PATCH y foto.",
])

story.append(p("10. Cambios en vivo", "H1Blue"))
story.append(p("Agregar campo a empleado:", "H2Blue"))
story += numbered([
    "Agregar propiedad en Empleados.Data/Entidades/Empleado.cs.",
    "Configurar en EmpleadosDbContext si necesita longitud/tipo/indice.",
    "Agregar en DTOs de API y ViewModel de MVC.",
    "Agregar input en Views/Empleados/_Form.cshtml.",
    "Actualizar AEntidad/AModeloVista y ServicioEmpleado.ActualizarAsync.",
    "Crear migracion y ejecutar database update.",
])
story.append(p("Agregar filtro por departamento:", "H2Blue"))
story += numbered([
    "Agregar DepartamentoId en ConsultaEmpleado.",
    "Aplicar Where en ServicioEmpleado.ObtenerPaginadoAsync.",
    "Agregar campo al ViewModel/listado o query de API.",
    "Actualizar la vista Index.cshtml.",
])
story.append(p("Cambiar permisos:", "H2Blue"))
story.append(code('[Authorize(Roles = "Admin")]\npublic async Task<IActionResult> Despedir(int id) { ... }'))

story.append(p("11. Preguntas frecuentes", "H1Blue"))
story.append(table(["Pregunta", "Respuesta corta"], [
    ["Por que MVC no consume la API?", "Porque el requisito pide apps independientes que compartan base, no dependencia entre ellas."],
    ["Por que DTOs?", "Para no exponer entidades EF y controlar el contrato publico."],
    ["Por que ModelosVista?", "Porque formularios y pantallas tienen necesidades distintas a la entidad."],
    ["Donde esta no editar despedido?", "ServicioEmpleado.ActualizarAsync y EmpleadosController.Edit."],
    ["Como se guarda la foto?", "Archivo en wwwroot/uploads/empleados; BD guarda FotoRuta."],
    ["Que es soft delete?", "Desactivar cambia estado a Inactivo, no borra fisicamente."],
    ["Que es DI?", "Program.cs registra servicios y controladores los reciben por constructor."],
    ["Como se prueba?", "xUnit + EF InMemory en Empleados.Tests."],
], [2.25*inch, 4.25*inch]))

story.append(p("12. Cierre", "H1Blue"))
story.append(code('"El proyecto cumple con MVC, Web API, EF Core Code First, migraciones, Identity, JWT, roles, validaciones, subida de archivos, paginacion, filtros, Swagger, manejo de errores y pruebas. La separacion en capas facilita mantenimiento y cambios futuros."'))


def footer(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(colors.HexColor("#555555"))
    canvas.drawCentredString(letter[0] / 2, 0.45 * inch, f"Guia de defensa - Sistema de Gestion de Empleados | Pagina {doc.page}")
    canvas.restoreState()


pdf = SimpleDocTemplate(OUT, pagesize=letter, rightMargin=0.75*inch, leftMargin=0.75*inch, topMargin=0.65*inch, bottomMargin=0.7*inch)
pdf.build(story, onFirstPage=footer, onLaterPages=footer)
print(OUT)
