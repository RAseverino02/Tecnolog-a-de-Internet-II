from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor


RUTA_SALIDA = "Guia_Explicacion_Sistema_Empleados.docx"


def configurar_documento(doc):
    section = doc.sections[0]
    section.top_margin = Inches(1)
    section.bottom_margin = Inches(1)
    section.left_margin = Inches(1)
    section.right_margin = Inches(1)
    section.header_distance = Inches(0.492)
    section.footer_distance = Inches(0.492)

    styles = doc.styles
    normal = styles["Normal"]
    normal.font.name = "Calibri"
    normal.font.size = Pt(11)
    normal.paragraph_format.space_after = Pt(6)
    normal.paragraph_format.line_spacing = 1.25

    for nombre, tamano, color, antes, despues in [
        ("Heading 1", 16, "2E74B5", 18, 10),
        ("Heading 2", 13, "2E74B5", 14, 7),
        ("Heading 3", 12, "1F4D78", 10, 5),
    ]:
        estilo = styles[nombre]
        estilo.font.name = "Calibri"
        estilo.font.size = Pt(tamano)
        estilo.font.color.rgb = RGBColor.from_string(color)
        estilo.paragraph_format.space_before = Pt(antes)
        estilo.paragraph_format.space_after = Pt(despues)
        estilo.paragraph_format.line_spacing = 1.25


def sombrear_celda(celda, color):
    tc_pr = celda._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:fill"), color)
    tc_pr.append(shd)


def fijar_ancho_celda(celda, ancho_dxa):
    tc_pr = celda._tc.get_or_add_tcPr()
    tc_w = tc_pr.first_child_found_in("w:tcW")
    if tc_w is None:
        tc_w = OxmlElement("w:tcW")
        tc_pr.append(tc_w)
    tc_w.set(qn("w:w"), str(ancho_dxa))
    tc_w.set(qn("w:type"), "dxa")


def tabla(doc, encabezados, filas, anchos):
    table = doc.add_table(rows=1, cols=len(encabezados))
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.style = "Table Grid"
    table.autofit = False

    hdr = table.rows[0].cells
    for i, texto in enumerate(encabezados):
        hdr[i].text = texto
        sombrear_celda(hdr[i], "E8EEF5")
        fijar_ancho_celda(hdr[i], anchos[i])
        for p in hdr[i].paragraphs:
            p.runs[0].bold = True
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER

    for fila in filas:
        celdas = table.add_row().cells
        for i, texto in enumerate(fila):
            celdas[i].text = texto
            celdas[i].vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
            fijar_ancho_celda(celdas[i], anchos[i])
    doc.add_paragraph()
    return table


def bullet(doc, texto):
    p = doc.add_paragraph(style="List Bullet")
    p.add_run(texto)


def numero(doc, texto):
    p = doc.add_paragraph(style="List Number")
    p.add_run(texto)


def parrafo(doc, texto):
    doc.add_paragraph(texto)


def crear_documento():
    doc = Document()
    configurar_documento(doc)

    titulo = doc.add_paragraph()
    titulo.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = titulo.add_run("Guia de Explicacion del Sistema de Gestion de Empleados")
    run.bold = True
    run.font.size = Pt(20)
    run.font.color.rgb = RGBColor.from_string("0B2545")

    subtitulo = doc.add_paragraph()
    subtitulo.alignment = WD_ALIGN_PARAGRAPH.CENTER
    subtitulo.add_run("ASP.NET Core MVC + Web API + Entity Framework Core + Identity").italic = True

    doc.add_paragraph()
    parrafo(doc, "Este documento sirve para explicar el proyecto parte por parte durante una presentacion o defensa oral. Resume para que sirve cada componente, como se conectan las aplicaciones y que debe demostrarse al maestro.")

    doc.add_heading("1. Resumen del sistema", level=1)
    parrafo(doc, "El sistema permite gestionar empleados y departamentos de una empresa. Tiene una aplicacion visual MVC para usuarios internos y una API REST para clientes externos. Ambas aplicaciones comparten la misma capa de datos y la misma base de datos.")
    bullet(doc, "MVC: interfaz visual para iniciar sesion, listar empleados, crear, editar, ver detalles y cambiar estados.")
    bullet(doc, "API: endpoints REST documentados con Swagger para probar operaciones desde navegador o clientes externos.")
    bullet(doc, "Data: capa comun con entidades, DbContext, migraciones, servicios y usuarios de Identity.")
    bullet(doc, "Tests: pruebas unitarias para validar reglas de negocio.")

    doc.add_heading("2. Arquitectura general", level=1)
    tabla(doc, ["Componente", "Proyecto", "Para que sirve"], [
        ["Capa de datos", "Empleados.Data", "Centraliza entidades, contexto de base de datos, migraciones, servicios y usuarios."],
        ["Aplicacion visual", "Empleados.Mvc", "Permite usar el sistema desde pantallas Razor con login por cookies."],
        ["API REST", "Empleados.Api", "Expone endpoints protegidos con JWT y documentados con Swagger."],
        ["Pruebas", "Empleados.Tests", "Valida reglas de negocio sin depender de SQL Server real."],
    ], [1900, 1800, 5660])
    parrafo(doc, "La independencia entre MVC y API se demuestra porque ninguna depende directamente de la otra. Las dos consumen Empleados.Data, pero se ejecutan por separado.")

    doc.add_heading("3. Proyecto Empleados.Data", level=1)
    parrafo(doc, "Este proyecto es una biblioteca de clases. No es una aplicacion visible; su trabajo es guardar la logica comun que usan MVC y API.")
    tabla(doc, ["Archivo/carpeta", "Funcion"], [
        ["Entidades/Empleado.cs", "Representa la tabla de empleados y sus campos: nombre, puesto, salario, estado, fechas y foto."],
        ["Entidades/Departamento.cs", "Representa departamentos de la empresa y su relacion con empleados."],
        ["Entidades/EstadoEmpleado.cs", "Enum con los estados Activo, Inactivo y Despedido."],
        ["EmpleadosDbContext.cs", "Configura Entity Framework Core, relaciones, restricciones y datos iniciales."],
        ["Migraciones", "Archivos versionados que crean la base de datos con Update-Database."],
        ["Servicios", "Contienen reglas de negocio para empleados y departamentos."],
        ["Semillas/InicializadorIdentidad.cs", "Crea roles Admin/RRHH y usuarios demo al iniciar la app."],
    ], [2600, 6760])

    doc.add_heading("4. Base de datos e Identity", level=1)
    parrafo(doc, "La base de datos usa SQL Server LocalDB mediante Entity Framework Core. El contexto hereda de IdentityDbContext<UsuarioAplicacion>, por eso se crean tablas propias del sistema y tablas de ASP.NET Identity.")
    tabla(doc, ["Tabla", "Origen", "Explicacion"], [
        ["Departamentos", "Sistema", "Guarda los departamentos de la empresa."],
        ["Empleados", "Sistema", "Guarda datos laborales y personales de empleados."],
        ["AspNetUsers", "Identity", "Guarda usuarios que pueden iniciar sesion."],
        ["AspNetRoles", "Identity", "Guarda roles como Admin y RRHH."],
        ["AspNetUserRoles", "Identity", "Relaciona usuarios con roles."],
        ["__EFMigrationsHistory", "EF Core", "Registra migraciones aplicadas a la base."],
    ], [1800, 1600, 5960])

    doc.add_heading("5. Reglas de negocio principales", level=1)
    bullet(doc, "Un empleado nuevo siempre inicia con estado Activo.")
    bullet(doc, "Un empleado despedido no puede ser actualizado.")
    bullet(doc, "Desactivar cambia el estado a Inactivo, pero no elimina el empleado.")
    bullet(doc, "Reactivar cambia el estado a Activo si el empleado no esta despedido.")
    bullet(doc, "Despedir registra FechaTerminacion y bloquea futuras ediciones.")
    bullet(doc, "Un departamento no se elimina si tiene empleados asociados.")
    bullet(doc, "Las fotos se guardan fisicamente en wwwroot/uploads/empleados y la base guarda solo la ruta.")

    doc.add_heading("6. Proyecto Empleados.Mvc", level=1)
    parrafo(doc, "La aplicacion MVC es la parte visual del proyecto. Usa controladores MVC, vistas Razor y modelos de vista. La autenticacion se maneja con cookies de Identity.")
    tabla(doc, ["Componente MVC", "Funcion"], [
        ["Controllers/CuentaController.cs", "Maneja iniciar sesion y cerrar sesion."],
        ["Controllers/EmpleadosController.cs", "Gestiona pantallas de empleados: listar, crear, editar, detalles y estados."],
        ["Controllers/DepartamentosController.cs", "Gestiona pantallas de departamentos."],
        ["ModelosVista", "Modelos especiales para formularios y listados Razor."],
        ["Views/Empleados", "Pantallas visuales para empleados."],
        ["Views/Departamentos", "Pantallas visuales para departamentos."],
        ["Views/Shared/_Layout.cshtml", "Plantilla general con menu, scripts y contenido comun."],
    ], [3000, 6360])

    doc.add_heading("7. Proyecto Empleados.Api", level=1)
    parrafo(doc, "La API expone operaciones REST para usar el sistema desde clientes externos. Usa JWT Bearer para proteger endpoints y Swagger para documentarlos.")
    tabla(doc, ["Componente API", "Funcion"], [
        ["Program.cs", "Configura SQL Server, Identity, JWT, CORS, Swagger y controladores."],
        ["AutenticacionController", "Recibe correo/contrasena y devuelve token JWT."],
        ["EmpleadosController", "Expone endpoints para listar, crear, actualizar, desactivar, reactivar, despedir y subir foto."],
        ["DepartamentosController", "Expone endpoints para consultar, crear, actualizar y eliminar departamentos."],
        ["Dtos", "Define datos de entrada y salida de la API."],
        ["Mapeo/PerfilMapeoApi.cs", "Convierte entidades a DTOs usando AutoMapper."],
        ["Intermediarios/MiddlewareManejoExcepciones.cs", "Devuelve errores estandarizados si ocurre una excepcion."],
    ], [3100, 6260])

    doc.add_heading("8. Endpoints principales de la API", level=1)
    tabla(doc, ["Metodo", "Ruta", "Uso"], [
        ["POST", "/api/Autenticacion/login", "Obtiene token JWT."],
        ["GET", "/api/Empleados", "Lista empleados con filtros y paginacion."],
        ["POST", "/api/Empleados", "Crea empleado."],
        ["GET", "/api/Empleados/{id}", "Consulta empleado por id."],
        ["PUT", "/api/Empleados/{id}", "Actualiza empleado."],
        ["PATCH", "/api/Empleados/{id}/desactivar", "Desactiva empleado."],
        ["PATCH", "/api/Empleados/{id}/reactivar", "Reactiva empleado."],
        ["PATCH", "/api/Empleados/{id}/despedir", "Despide empleado."],
        ["POST", "/api/Empleados/{id}/fotografia", "Sube foto."],
        ["GET", "/api/Departamentos", "Lista departamentos."],
        ["POST", "/api/Departamentos", "Crea departamento."],
        ["PUT", "/api/Departamentos/{id}", "Actualiza departamento."],
        ["DELETE", "/api/Departamentos/{id}", "Elimina departamento si no tiene empleados."],
    ], [1100, 3200, 5060])

    doc.add_heading("9. Seguridad y roles", level=1)
    parrafo(doc, "El proyecto usa ASP.NET Identity para usuarios y roles. La MVC usa cookies porque es una aplicacion web con sesiones. La API usa JWT porque un cliente externo necesita enviar el token en cada solicitud.")
    tabla(doc, ["Rol", "Permisos principales"], [
        ["Admin", "Gestiona empleados y departamentos. Puede crear, editar y eliminar departamentos."],
        ["RRHH", "Gestiona empleados, pero no elimina departamentos."],
    ], [1800, 7560])
    parrafo(doc, "Credenciales de prueba: Admin: admin@empresa.local / Admin123$; RRHH: rrhh@empresa.local / Rrhh123$. En Swagger se inicia sesion, se copia el token y se usa Authorize con Bearer TU_TOKEN.")

    doc.add_heading("10. Pruebas", level=1)
    parrafo(doc, "El proyecto incluye una prueba unitaria en Empleados.Tests/ServicioEmpleadoTests.cs. La prueba usa una base en memoria para comprobar que un empleado despedido no pueda modificarse. Esto demuestra que hay validacion automatica de reglas de negocio.")

    doc.add_heading("11. Como demostrarlo en la defensa", level=1)
    numero(doc, "Abrir la solucion EmpleadosSolution.slnx y explicar que tiene cuatro proyectos.")
    numero(doc, "Mostrar Empleados.Data y explicar entidades, DbContext, migraciones y servicios.")
    numero(doc, "Ejecutar la MVC, iniciar sesion con Admin y demostrar listado, filtros, crear/editar empleado y cambio de estado.")
    numero(doc, "Ejecutar la API por separado, abrir Swagger, iniciar sesion y probar endpoints con token Bearer.")
    numero(doc, "Mostrar que MVC y API son independientes porque ambas usan Empleados.Data, pero no se llaman entre si.")
    numero(doc, "Ejecutar dotnet test para demostrar prueba unitaria.")

    doc.add_heading("12. Si el maestro pide un cambio", level=1)
    tabla(doc, ["Cambio pedido", "Donde tocar"], [
        ["Agregar campo a empleado", "Empleado.cs, ModeloFormularioEmpleado, vistas, AutoMapper/DTO si aplica y nueva migracion."],
        ["Nuevo filtro de listado", "ConsultaEmpleado, ServicioEmpleado.ObtenerPaginadoAsync, vista Index y controlador MVC/API."],
        ["Nuevo endpoint", "Crear metodo en controlador API, DTO si aplica y usar servicio de Data."],
        ["Nueva regla de negocio", "Agregar o modificar metodo en Servicios y crear prueba unitaria."],
        ["Nuevo rol", "InicializadorIdentidad y atributos Authorize donde aplique."],
    ], [2500, 6860])

    doc.add_heading("13. Frase corta para presentar", level=1)
    parrafo(doc, "Este sistema esta construido con una arquitectura separada en capas. La capa Data contiene la base del dominio y las reglas de negocio; la MVC ofrece una interfaz visual para usuarios internos; la API expone los mismos datos para clientes externos usando JWT; y las pruebas verifican reglas importantes. MVC y API son independientes, pero reutilizan la misma base de datos y la misma logica compartida.")

    doc.save(RUTA_SALIDA)


if __name__ == "__main__":
    crear_documento()
