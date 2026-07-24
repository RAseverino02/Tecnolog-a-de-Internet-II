from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor


OUT = "Guia_Defensa_Sistema_Empleados.docx"
BASE = r"C:\Users\ADMINISTRADO\Documents\UCE\TECNOLOGIAS DE INTERNET II\TI II"


def set_cell_shading(cell, fill):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = tc_pr.find(qn("w:shd"))
    if shd is None:
        shd = OxmlElement("w:shd")
        tc_pr.append(shd)
    shd.set(qn("w:fill"), fill)


def set_cell_text(cell, text, bold=False):
    cell.text = ""
    p = cell.paragraphs[0]
    r = p.add_run(text)
    r.bold = bold
    r.font.size = Pt(9)
    cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER


def set_table_widths(table, widths):
    for row in table.rows:
        for idx, width in enumerate(widths):
            row.cells[idx].width = Inches(width)


def add_table(doc, headers, rows, widths=None):
    table = doc.add_table(rows=1, cols=len(headers))
    table.style = "Table Grid"
    hdr = table.rows[0].cells
    for i, h in enumerate(headers):
        set_cell_text(hdr[i], h, True)
        set_cell_shading(hdr[i], "E8EEF5")
    for row in rows:
        cells = table.add_row().cells
        for i, value in enumerate(row):
            set_cell_text(cells[i], str(value))
    if widths:
        set_table_widths(table, widths)
    doc.add_paragraph()
    return table


def add_code(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(4)
    for line in text.strip("\n").splitlines():
        run = p.add_run(line + "\n")
        run.font.name = "Consolas"
        run._element.rPr.rFonts.set(qn("w:ascii"), "Consolas")
        run._element.rPr.rFonts.set(qn("w:hAnsi"), "Consolas")
        run.font.size = Pt(9)
    return p


def add_bullets(doc, items):
    for item in items:
        p = doc.add_paragraph(style="List Bullet")
        p.add_run(item)


def add_numbered(doc, items):
    for item in items:
        p = doc.add_paragraph(style="List Number")
        p.add_run(item)


doc = Document()
section = doc.sections[0]
section.top_margin = Inches(0.8)
section.bottom_margin = Inches(0.8)
section.left_margin = Inches(0.8)
section.right_margin = Inches(0.8)

styles = doc.styles
styles["Normal"].font.name = "Calibri"
styles["Normal"].font.size = Pt(10.5)
styles["Normal"].paragraph_format.space_after = Pt(6)
styles["Heading 1"].font.color.rgb = RGBColor(46, 116, 181)
styles["Heading 1"].font.size = Pt(16)
styles["Heading 1"].paragraph_format.space_before = Pt(18)
styles["Heading 1"].paragraph_format.space_after = Pt(10)
styles["Heading 2"].font.color.rgb = RGBColor(46, 116, 181)
styles["Heading 2"].font.size = Pt(13)
styles["Heading 2"].paragraph_format.space_before = Pt(14)
styles["Heading 2"].paragraph_format.space_after = Pt(7)
styles["Heading 3"].font.color.rgb = RGBColor(31, 77, 120)
styles["Heading 3"].font.size = Pt(12)

title = doc.add_paragraph()
title.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = title.add_run("Guia de defensa y explicacion del codigo\n")
r.bold = True
r.font.size = Pt(22)
r.font.color.rgb = RGBColor(11, 37, 69)
r = title.add_run("Sistema de Gestion de Empleados - ASP.NET Core")
r.font.size = Pt(15)
r.font.color.rgb = RGBColor(31, 77, 120)

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.add_run("Proyecto con MVC, Web API, Entity Framework Core, Identity, JWT, roles, subida de fotos y pruebas.").italic = True

add_table(
    doc,
    ["Dato", "Valor"],
    [
        ["Carpeta base", BASE],
        ["Solucion", "EmpleadosSolution.slnx"],
        ["Base de datos", "EmpleadosProyecto2Db en SQL Server LocalDB"],
        ["Usuarios demo", "admin@empresa.local / Admin123$ | rrhh@empresa.local / Rrhh123$"],
        ["Comandos probados", "dotnet build EmpleadosSolution.slnx | dotnet test EmpleadosSolution.slnx"],
    ],
    [1.7, 4.8],
)

doc.add_heading("1. Resumen para iniciar la exposicion", level=1)
doc.add_paragraph(
    "Este proyecto es un sistema de gestion de empleados desarrollado con ASP.NET Core. "
    "Tiene dos aplicaciones independientes: una aplicacion MVC para usuarios internos y una Web API REST para clientes externos. "
    "Ambas comparten la misma base de datos mediante la capa Empleados.Data, pero la MVC no consume la API ni la API depende de la MVC."
)
doc.add_paragraph("Frase recomendada para abrir:")
add_code(
    doc,
    '"Desarrolle un sistema de gestion de empleados con arquitectura separada. '
    'La capa Empleados.Data contiene el modelo de datos, reglas y servicios; Empleados.Mvc ofrece la interfaz web; '
    'Empleados.Api expone endpoints REST protegidos con JWT; y Empleados.Tests valida reglas de negocio."',
)

doc.add_heading("2. Donde esta cada punto del proyecto", level=1)
add_table(
    doc,
    ["Punto a explicar", "Archivo exacto", "Que decir"],
    [
        ["Entidades de negocio", "Empleados.Data/Entidades/Empleado.cs:5, Departamento.cs:5, EstadoEmpleado.cs:3", "Aqui estan las clases que EF Core convierte en tablas y el enum de estado."],
        ["DbContext y modelo EF", "Empleados.Data/EmpleadosDbContext.cs:8", "Hereda de IdentityDbContext para unir empleados/departamentos con usuarios y roles."],
        ["Relacion uno a muchos", "Empleados.Data/EmpleadosDbContext.cs:40", "Un Departamento tiene muchos Empleados; DeleteBehavior.Restrict impide borrar departamentos con empleados."],
        ["Seed de catalogos", "Empleados.Data/EmpleadosDbContext.cs:52", "Inserta 3 departamentos y 10 empleados de prueba via HasData."],
        ["Seed de usuarios y roles", "Empleados.Data/Semillas/InicializadorIdentidad.cs:7", "Crea roles Admin/RRHH y usuarios demo al iniciar MVC/API."],
        ["Servicios de empleados", "Empleados.Data/Servicios/Empleados/ServicioEmpleado.cs:7", "Contiene reglas de paginacion, desactivar, reactivar, despedir, actualizar foto."],
        ["Regla de despedido no editable", "Empleados.Data/Servicios/Empleados/ServicioEmpleado.cs:70", "ActualizarAsync retorna false si el empleado esta despedido."],
        ["DTOs de API", "Empleados.Api/Dtos/Empleados/*.cs", "Contratos de entrada/salida para no exponer entidades EF directamente."],
        ["Controlador API empleados", "Empleados.Api/Controllers/EmpleadosController.cs:14", "Define endpoints REST GET, POST, PUT, PATCH y foto."],
        ["Login JWT API", "Empleados.Api/Controllers/AutenticacionController.cs:16", "Valida credenciales con Identity y genera token JWT."],
        ["Swagger y JWT", "Empleados.Api/Program.cs:38 y :64", "Configura JWT Bearer y boton Authorize en Swagger."],
        ["Middleware de errores", "Empleados.Api/Intermediarios/MiddlewareManejoExcepciones.cs:5", "Convierte errores no controlados en ProblemDetails."],
        ["MVC Program", "Empleados.Mvc/Program.cs:15", "Configura Identity con cookies, rutas y servicios."],
        ["MVC empleados", "Empleados.Mvc/Controllers/EmpleadosController.cs:12", "Controla listado, detalle, crear, editar, desactivar, reactivar y despedir."],
        ["ModelosVista MVC", "Empleados.Mvc/ModelosVista/Empleados/*.cs", "Modelos de pantalla/formulario para Razor."],
        ["Vistas Razor", "Empleados.Mvc/Views/Empleados/*.cshtml", "Pantallas HTML con Tag Helpers y validacion cliente/servidor."],
        ["Prueba unitaria", "Empleados.Tests/ServicioEmpleadoTests.cs:11", "Valida que un empleado despedido no pueda modificarse."],
        ["Migracion inicial", "Empleados.Data/Migrations/20260716040828_CreacionInicial.cs", "Archivo que crea tablas, relaciones, indices y seed en SQL Server."],
    ],
    [1.55, 2.25, 2.7],
)

doc.add_heading("3. Arquitectura explicada facil", level=1)
doc.add_paragraph("La solucion esta dividida para separar responsabilidades:")
add_bullets(
    doc,
    [
        "Empleados.Data: capa compartida. No tiene pantallas ni endpoints; contiene entidades, DbContext, servicios, migraciones e Identity.",
        "Empleados.Mvc: aplicacion web con Razor y Bootstrap para operadores internos. Usa cookies de Identity.",
        "Empleados.Api: servicio REST para clientes externos. Usa JWT Bearer y Swagger.",
        "Empleados.Tests: pruebas con xUnit para validar reglas sin depender de la interfaz.",
    ],
)
doc.add_paragraph("Diagrama verbal:")
add_code(
    doc,
    """
Navegador interno -> Empleados.Mvc -> Empleados.Data -> SQL Server
Cliente externo   -> Empleados.Api -> Empleados.Data -> SQL Server

Importante: MVC y API no se llaman entre si. Solo comparten la capa Data y la base.
""",
)

doc.add_heading("4. Capa Empleados.Data: modelo, EF y reglas", level=1)
doc.add_heading("4.1 Entidades", level=2)
doc.add_paragraph("Las entidades estan en Empleados.Data/Entidades. Son las clases que representan el dominio del problema.")
add_table(
    doc,
    ["Archivo", "Responsabilidad"],
    [
        ["Empleado.cs", "Datos del empleado: foto, nombre, apellido, departamento, puesto, salario, fechas, contacto y estado."],
        ["Departamento.cs", "Catalogo separado para normalizacion; un departamento puede tener muchos empleados."],
        ["EstadoEmpleado.cs", "Enum con Activo, Inactivo y Despedido. Evita escribir strings sueltos en el codigo."],
        ["UsuarioAplicacion.cs", "Usuario de Identity extendido con NombreCompleto."],
    ],
    [2.1, 4.4],
)
doc.add_paragraph("Como explicarlo:")
add_bullets(
    doc,
    [
        "Use Departamento como entidad separada para cumplir normalizacion y evitar repetir el nombre del departamento en cada empleado.",
        "Use FotoRuta como string porque el requisito indica guardar el archivo fisicamente y la base solo debe guardar la ruta relativa.",
        "Use DateOnly para fechas puras como nacimiento, contratacion y terminacion.",
    ],
)

doc.add_heading("4.2 DbContext", level=2)
doc.add_paragraph("Ubicacion: Empleados.Data/EmpleadosDbContext.cs:8.")
doc.add_paragraph(
    "El DbContext hereda de IdentityDbContext<UsuarioAplicacion>. Eso significa que en la misma base existen tablas de empleados/departamentos "
    "y tablas de Identity como AspNetUsers, AspNetRoles y AspNetUserRoles."
)
add_bullets(
    doc,
    [
        "DbSet<Departamento> y DbSet<Empleado> indican las tablas principales.",
        "OnModelCreating configura longitudes, campos requeridos, decimal(18,2), indices unicos y relacion uno a muchos.",
        "OnDelete(DeleteBehavior.Restrict) evita borrar un departamento si hay empleados asociados.",
        "SeedCatalogs inserta datos iniciales para probar rapidamente.",
    ],
)

doc.add_heading("4.3 Servicios y reglas de negocio", level=2)
doc.add_paragraph("Ubicacion principal: Empleados.Data/Servicios/Empleados/ServicioEmpleado.cs.")
add_table(
    doc,
    ["Metodo", "Linea", "Que hace"],
    [
        ["ObtenerPaginadoAsync", "16", "Filtra por nombre, apellido y fecha; calcula total; aplica Skip/Take para paginacion."],
        ["GetByIdAsync", "53", "Busca un empleado incluyendo su Departamento."],
        ["CrearAsync", "60", "Crea empleado activo y guarda fecha de creacion."],
        ["ActualizarAsync", "70", "Actualiza datos, pero rechaza empleados despedidos."],
        ["DesactivarAsync", "99", "Cambia estado a Inactivo, reversible."],
        ["ReactivarAsync", "113", "Vuelve un empleado Inactivo a Activo."],
        ["DespedirAsync", "127", "Cambia a Despedido y registra FechaTerminacion."],
        ["ActualizarFotoAsync", "142", "Guarda la ruta relativa de la foto."],
    ],
    [1.4, 0.7, 4.4],
)
doc.add_paragraph("Frase de defensa:")
add_code(
    doc,
    '"La logica de negocio no esta en los controladores. Los controladores reciben la solicitud y delegan al servicio; asi el mismo comportamiento se reutiliza en MVC y API."',
)

doc.add_heading("5. API: endpoints, DTOs, JWT y Swagger", level=1)
doc.add_heading("5.1 Program.cs de API", level=2)
doc.add_paragraph("Ubicacion: Empleados.Api/Program.cs.")
add_table(
    doc,
    ["Linea", "Codigo/concepto", "Explicacion"],
    [
        ["18", "AddDbContext", "Conecta EF Core con SQL Server usando la cadena DefaultConnection."],
        ["26", "AddIdentity", "Configura usuarios, roles y reglas de contrasena."],
        ["38", "AddAuthentication + JwtBearer", "La API valida tokens JWT en el header Authorization."],
        ["54-55", "AddScoped", "Registra servicios de empleados/departamentos para inyeccion de dependencias."],
        ["56", "AddAutoMapper", "Mapea entidades a DTOs y viceversa."],
        ["58", "AddCors", "Permite clientes externos durante desarrollo."],
        ["64", "AddSwaggerGen", "Documenta la API y agrega seguridad Bearer en Swagger."],
        ["104", "MiddlewareManejoExcepciones", "Captura errores no controlados y devuelve ProblemDetails."],
        ["115-117", "UseAuthentication, UseAuthorization, MapControllers", "Activa seguridad y mapea endpoints por atributos."],
    ],
    [0.8, 1.7, 4.0],
)

doc.add_heading("5.2 Controladores API", level=2)
add_table(
    doc,
    ["Controlador", "Archivo", "Responsabilidad"],
    [
        ["AutenticacionController", "Empleados.Api/Controllers/AutenticacionController.cs", "POST /api/Autenticacion/login. Valida usuario y genera token JWT."],
        ["EmpleadosController", "Empleados.Api/Controllers/EmpleadosController.cs", "CRUD de empleados, desactivar, reactivar, despedir y subir foto."],
        ["DepartamentosController", "Empleados.Api/Controllers/DepartamentosController.cs", "CRUD de departamentos con restricciones de rol Admin."],
    ],
    [1.4, 2.4, 2.7],
)

doc.add_heading("5.3 Endpoints y como demostrarlos", level=2)
add_table(
    doc,
    ["Endpoint", "Para que sirve", "Demo sugerida"],
    [
        ["POST /api/Autenticacion/login", "Genera token JWT.", "Usar admin@empresa.local / Admin123$, copiar token y autorizar Swagger."],
        ["GET /api/Empleados", "Listado paginado con filtros.", "Probar page=1, pageSize=10 y luego nombre=Ana."],
        ["GET /api/Empleados/{id}", "Detalle de empleado.", "Probar id=1."],
        ["POST /api/Empleados", "Crear empleado.", "Enviar JSON de ejemplo con departamentoId 1, 2 o 3."],
        ["PUT /api/Empleados/{id}", "Actualizar empleado.", "Modificar salario o puesto de un empleado no despedido."],
        ["PATCH /api/Empleados/{id}/desactivar", "Soft delete reversible.", "Cambiar estado a Inactivo."],
        ["PATCH /api/Empleados/{id}/reactivar", "Volver a Activo.", "Reactivar el mismo empleado."],
        ["PATCH /api/Empleados/{id}/despedir", "Despido irreversible desde interfaz.", "Enviar fechaTerminacion."],
        ["POST /api/Empleados/{id}/foto", "Subir foto.", "Seleccionar JPG/PNG/WEBP menor de 2 MB."],
        ["GET/POST/PUT/DELETE /api/Departamentos", "Gestion de departamentos.", "Mostrar que Delete falla si tiene empleados asociados."],
    ],
    [1.9, 2.3, 2.3],
)

doc.add_heading("5.4 Ejemplos para Swagger", level=2)
doc.add_paragraph("Login:")
add_code(
    doc,
    """
{
  "email": "admin@empresa.local",
  "password": "Admin123$"
}
""",
)
doc.add_paragraph("Crear empleado:")
add_code(
    doc,
    """
{
  "nombre": "Luis",
  "apellido": "Mendez",
  "departamentoId": 1,
  "puesto": "Asistente RRHH",
  "salario": 45000,
  "fechaNacimiento": "1998-05-10",
  "fechaContratacion": "2026-07-16",
  "direccion": "Santo Domingo",
  "telefono": "809-555-2222",
  "correoElectronico": "luis.mendez@empresa.local"
}
""",
)
doc.add_paragraph("Despedir:")
add_code(
    doc,
    """
{
  "fechaTerminacion": "2026-07-16"
}
""",
)

doc.add_heading("6. MVC: pantallas, controladores y vistas", level=1)
doc.add_heading("6.1 Program.cs de MVC", level=2)
doc.add_paragraph("Ubicacion: Empleados.Mvc/Program.cs.")
add_bullets(
    doc,
    [
        "AddDbContext conecta a la misma base EmpleadosProyecto2Db.",
        "AddIdentity configura usuarios y roles con cookies para MVC.",
        "ConfigureApplicationCookie define LoginPath y AccessDeniedPath.",
        "AddScoped registra los mismos servicios de la capa Data.",
        "MapControllerRoute establece la ruta inicial: Empleados/Index.",
        "InicializadorIdentidad.SeedAsync crea roles y usuarios demo si no existen.",
    ],
)

doc.add_heading("6.2 Controladores MVC", level=2)
add_table(
    doc,
    ["Controlador", "Archivo", "Acciones importantes"],
    [
        ["AccountController", "Empleados.Mvc/Controllers/AccountController.cs", "Login GET/POST, Logout, PasswordSignInAsync."],
        ["EmpleadosController", "Empleados.Mvc/Controllers/EmpleadosController.cs", "Index, Details, Create, Edit, Desactivar, Reactivar, Despedir, SavePhotoAsync."],
        ["DepartamentosController", "Empleados.Mvc/Controllers/DepartamentosController.cs", "Index, Create, Edit, Delete; Admin requerido para cambios."],
    ],
    [1.5, 2.4, 2.6],
)
doc.add_paragraph(
    "El atributo [Authorize(Roles = \"Admin,RRHH\")] en EmpleadosController protege el modulo de empleados. "
    "En DepartamentosController las acciones de cambio usan [Authorize(Roles = \"Admin\")]."
)

doc.add_heading("6.3 ModelosVista y vistas", level=2)
add_table(
    doc,
    ["Tipo", "Ubicacion", "Funcion"],
    [
        ["ModeloVistaInicioSesion", "Empleados.Mvc/ModelosVista/Auth/ModeloVistaInicioSesion.cs", "Campos Correo, Contrasena y Recordarme para el login."],
        ["ModeloFormularioEmpleado", "Empleados.Mvc/ModelosVista/Empleados/ModeloFormularioEmpleado.cs", "Formulario de crear/editar empleado, incluye IFormFile Foto y SelectList departamentos."],
        ["ModeloListadoEmpleados", "Empleados.Mvc/ModelosVista/Empleados/ModeloListadoEmpleados.cs", "Listado paginado y filtros."],
        ["ModeloFormularioDepartamento", "Empleados.Mvc/ModelosVista/Departamentos/ModeloFormularioDepartamento.cs", "Formulario de departamentos."],
        ["Views/Empleados/_Form.cshtml", "Empleados.Mvc/Views/Empleados/_Form.cshtml", "Formulario reusable con Tag Helpers asp-for y validacion."],
        ["Views/Empleados/Index.cshtml", "Empleados.Mvc/Views/Empleados/Index.cshtml", "Tabla, filtros, botones de acciones y paginacion."],
        ["Views/Shared/_Layout.cshtml", "Empleados.Mvc/Views/Shared/_Layout.cshtml", "Menu de navegacion y boton de salir."],
    ],
    [1.8, 2.4, 2.3],
)

doc.add_heading("7. Seguridad: cookies, JWT, roles y contrasenas", level=1)
add_table(
    doc,
    ["Tema", "Donde esta", "Explicacion"],
    [
        ["Identity compartido", "Empleados.Data/EmpleadosDbContext.cs:8", "La base contiene usuarios y roles de ASP.NET Identity."],
        ["Cookies MVC", "Empleados.Mvc/Program.cs:15 y :27", "MVC usa cookies para mantener sesion web."],
        ["JWT API", "Empleados.Api/Program.cs:38", "API exige token Bearer para endpoints protegidos."],
        ["Roles", "Empleados.Data/Semillas/InicializadorIdentidad.cs:7", "Crea Admin y RRHH."],
        ["Permisos API", "Empleados.Api/Controllers/*.cs", "Authorize y Authorize(Roles=...) protegen endpoints."],
        ["Permisos MVC", "Empleados.Mvc/Controllers/*.cs", "Authorize protege pantallas y acciones."],
    ],
    [1.6, 2.3, 2.6],
)
doc.add_paragraph("Respuesta si preguntan por hashing:")
add_code(doc, '"No programe hashing manual. ASP.NET Core Identity guarda PasswordHash y aplica hashing de contrasenas automaticamente."')

doc.add_heading("8. Base de datos y migraciones", level=1)
doc.add_paragraph("La base se creo con EF Core Code First. Los comandos importantes son:")
add_code(
    doc,
    """
dotnet ef migrations add CreacionInicial --project Empleados.Data\\Empleados.Data.csproj --startup-project Empleados.Api\\Empleados.Api.csproj --context EmpleadosDbContext

dotnet ef database update --project Empleados.Data\\Empleados.Data.csproj --startup-project Empleados.Api\\Empleados.Api.csproj --context EmpleadosDbContext
""",
)
doc.add_paragraph("Archivos:")
add_bullets(
    doc,
    [
        "Empleados.Data/Migrations/20260716040828_CreacionInicial.cs: instrucciones para crear tablas.",
        "Empleados.Data/Migrations/EmpleadosDbContextModelSnapshot.cs: fotografia actual del modelo para futuras migraciones.",
        "Empleados.Data/EmpleadosDbContextFactory.cs: fabrica de diseno para que dotnet ef pueda crear el DbContext.",
    ],
)

doc.add_heading("9. Guion de demo recomendado", level=1)
doc.add_heading("9.1 Demo MVC", level=2)
add_numbered(
    doc,
    [
        "Ejecutar dotnet run --project Empleados.Mvc\\Empleados.Mvc.csproj.",
        "Abrir la URL que muestre la consola.",
        "Iniciar sesion con admin@empresa.local / Admin123$.",
        "Mostrar listado de empleados y explicar paginacion/filtros.",
        "Filtrar por nombre Ana o apellido Martinez.",
        "Abrir detalle de un empleado y mostrar todos sus datos.",
        "Crear un empleado nuevo con departamentoId desde el combo.",
        "Editar el empleado y cambiar salario o puesto.",
        "Subir foto desde el formulario.",
        "Desactivar y luego reactivar.",
        "Despedir y explicar que ya no se puede modificar.",
        "Ir a Departamentos y explicar que RRHH no elimina, Admin si intenta pero no puede si hay empleados asociados.",
    ],
)
doc.add_heading("9.2 Demo API", level=2)
add_numbered(
    doc,
    [
        "Ejecutar dotnet run --project Empleados.Api\\Empleados.Api.csproj.",
        "Abrir /swagger.",
        "Usar POST /api/Autenticacion/login.",
        "Copiar token y pulsar Authorize con Bearer + token.",
        "Probar GET /api/Empleados.",
        "Probar GET /api/Empleados/{id}.",
        "Crear empleado con POST.",
        "Probar PATCH desactivar/reactivar.",
        "Probar PATCH despedir con fechaTerminacion.",
        "Explicar codigos: 200, 201, 204, 400, 401, 403, 404, 422.",
    ],
)

doc.add_heading("10. Si el profesor pide un cambio en vivo", level=1)
doc.add_heading("10.1 Agregar un campo nuevo al empleado", level=2)
add_numbered(
    doc,
    [
        "Editar Empleados.Data/Entidades/Empleado.cs y agregar la propiedad.",
        "Configurar longitud/tipo en Empleados.Data/EmpleadosDbContext.cs si aplica.",
        "Agregar el campo en Empleados.Api/Dtos/Empleados/EmpleadoCreateDto.cs, EmpleadoUpdateDto.cs y EmpleadoDto.cs.",
        "Actualizar AutoMapper si el mapeo no es automatico.",
        "Agregar el campo en Empleados.Mvc/ModelosVista/Empleados/ModeloFormularioEmpleado.cs.",
        "Agregar input en Empleados.Mvc/Views/Empleados/_Form.cshtml.",
        "Actualizar AEntidad y AModeloVista en Empleados.Mvc/Controllers/EmpleadosController.cs.",
        "Actualizar ActualizarAsync en Empleados.Data/Servicios/Empleados/ServicioEmpleado.cs.",
        "Crear migracion y ejecutar database update.",
        "Compilar y probar.",
    ],
)
doc.add_heading("10.2 Agregar filtro por departamento", level=2)
add_numbered(
    doc,
    [
        "Agregar DepartamentoId nullable en Empleados.Data/Servicios/Empleados/ConsultaEmpleado.cs.",
        "Agregar Where en ServicioEmpleado.ObtenerPaginadoAsync.",
        "Agregar parametro en API si se usara Swagger.",
        "Agregar campo en ModeloListadoEmpleados.",
        "Agregar select o input en Views/Empleados/Index.cshtml.",
    ],
)
doc.add_heading("10.3 Cambiar permisos", level=2)
doc.add_paragraph("Si piden que solo Admin pueda despedir:")
add_code(doc, '[Authorize(Roles = "Admin")]\npublic async Task<IActionResult> Despedir(int id) { ... }')
doc.add_paragraph("Se cambia en:")
add_bullets(
    doc,
    [
        "Empleados.Api/Controllers/EmpleadosController.cs si es API.",
        "Empleados.Mvc/Controllers/EmpleadosController.cs si es MVC.",
    ],
)

doc.add_heading("11. Preguntas probables y respuestas", level=1)
add_table(
    doc,
    ["Pregunta", "Respuesta recomendada"],
    [
        ["Por que MVC no consume la API?", "Porque el enunciado pide aplicaciones independientes que compartan base de datos, no dependencia entre ellas."],
        ["Por que usar DTOs?", "Para no exponer entidades EF directamente y controlar el contrato publico de la API."],
        ["Por que ModelosVista?", "Porque una pantalla/formulario no siempre coincide con la entidad de base de datos."],
        ["Donde esta la regla de no editar despedidos?", "En ServicioEmpleado.ActualizarAsync y reforzada en MVC antes de abrir Edit."],
        ["Como se guarda la foto?", "Se guarda fisicamente en wwwroot/uploads/empleados y la base guarda FotoRuta."],
        ["Que significa soft delete?", "No eliminar fisicamente. Desactivar cambia estado a Inactivo y se puede revertir."],
        ["Que hace ProblemDetails?", "Devuelve errores estandarizados en API sin exponer stack traces."],
        ["Como se prueba?", "Con xUnit y EF InMemory en Empleados.Tests/ServicioEmpleadoTests.cs."],
        ["Que es inyeccion de dependencias?", "Los controladores reciben servicios por constructor; Program.cs registra las implementaciones con AddScoped."],
    ],
    [2.1, 4.4],
)

doc.add_heading("12. Explicacion del flujo completo", level=1)
doc.add_heading("12.1 Flujo MVC para crear empleado", level=2)
add_numbered(
    doc,
    [
        "El usuario abre /Empleados/Create.",
        "EmpleadosController.Create GET prepara ModeloFormularioEmpleado con lista de departamentos.",
        "La vista _Form.cshtml genera inputs con asp-for.",
        "El usuario envia el formulario.",
        "Create POST valida ModelState.",
        "AEntidad convierte ViewModel a entidad Empleado.",
        "ServicioEmpleado.CrearAsync guarda en SQL Server.",
        "Si hay foto, SavePhotoAsync guarda archivo y ActualizarFotoAsync guarda ruta.",
        "Redirige a Index con mensaje de exito.",
    ],
)
doc.add_heading("12.2 Flujo API para crear empleado", level=2)
add_numbered(
    doc,
    [
        "Cliente llama POST /api/Autenticacion/login y recibe token.",
        "Cliente llama POST /api/Empleados con header Authorization: Bearer token.",
        "JWT middleware valida token y roles.",
        "EmpleadosController.Create recibe EmpleadoCreateDto.",
        "AutoMapper convierte DTO a entidad.",
        "ServicioEmpleado.CrearAsync guarda en base.",
        "Controlador devuelve 201 Created con el DTO de respuesta.",
    ],
)

doc.add_heading("13. Checklist antes de presentar", level=1)
add_bullets(
    doc,
    [
        "Abrir la solucion en Visual Studio 2026.",
        "Confirmar que la base EmpleadosProyecto2Db existe o ejecutar database update.",
        "Probar login MVC con admin@empresa.local.",
        "Probar Swagger login y Authorize con Bearer token.",
        "Tener listo un empleado de ejemplo para crear.",
        "Tener una imagen JPG o PNG menor de 2 MB para subida de foto.",
        "Ejecutar dotnet test EmpleadosSolution.slnx si el profesor pregunta por pruebas.",
        "No modificar la cadena de conexion durante la exposicion salvo que el profesor lo pida.",
    ],
)

doc.add_heading("14. Cierre recomendado", level=1)
add_code(
    doc,
    '"En conclusion, el proyecto cumple con MVC, Web API, EF Core Code First, migraciones, '
    'Identity, JWT, roles, validaciones, subida de archivos, paginacion, filtros, Swagger, manejo de errores y pruebas. '
    'La separacion en capas permite mantener el codigo ordenado y facilita cambios futuros."',
)

footer = section.footer.paragraphs[0]
footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
footer.add_run("Guia de defensa - Sistema de Gestion de Empleados").font.size = Pt(8)

doc.save(OUT)
print(OUT)
