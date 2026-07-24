using Empleados.Data.Entidades;
using Empleados.Data.Servicios.Departamentos;
using Empleados.Data.Servicios.Empleados;
using Empleados.Mvc.ModelosVista.Empleados;
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Mvc;
using Microsoft.AspNetCore.Mvc.Rendering;

namespace Empleados.Mvc.Controllers;
[Authorize(Roles = "Admin,RRHH")]
public class EmpleadosController : Controller
{
    private static readonly string[] TiposImagenPermitidos = ["image/jpeg", "image/png", "image/webp"];
    private readonly IServicioEmpleado _servicioEmpleado;
    private readonly IServicioDepartamento _servicioDepartamento;
    private readonly IWebHostEnvironment _ambiente;
    public EmpleadosController(IServicioEmpleado servicioEmpleado, IServicioDepartamento servicioDepartamento, IWebHostEnvironment ambiente)
    {
        _servicioEmpleado = servicioEmpleado;
        _servicioDepartamento = servicioDepartamento;
        _ambiente = ambiente;
    }
    public async Task<IActionResult> Index(string? nombre, string? apellido, DateOnly? fechaContratacion, int pagina = 1)
    {
        var resultado = await _servicioEmpleado.ObtenerPaginadoAsync(new ConsultaEmpleado
        {
            Nombre = nombre,
            Apellido = apellido,
            FechaContratacion = fechaContratacion,
            Pagina = pagina,
            TamanoPagina = 10
        });
        return View(new ModeloListadoEmpleados
        {
            Empleados = resultado,
            Nombre = nombre,
            Apellido = apellido,
            FechaContratacion = fechaContratacion
        });
    }
    public async Task<IActionResult> Detalles(int id)
    {
        var empleado = await _servicioEmpleado.ObtenerPorIdAsync(id);
        return empleado is null ? NotFound() : View(empleado);
    }
    public async Task<IActionResult> Crear()
    {
        return View(await ConstruirModeloFormularioAsync(new ModeloFormularioEmpleado()));
    }
    [HttpPost]
    [ValidateAntiForgeryToken]
    public async Task<IActionResult> Crear(ModeloFormularioEmpleado model)
    {
        if (!ModelState.IsValid)
        {
            return View(await ConstruirModeloFormularioAsync(model));
        }
        var empleado = AEntidad(model);
        await _servicioEmpleado.CrearAsync(empleado);
        if (model.Foto is not null)
        {
            var rutaFotografia = await GuardarFotografiaAsync(model.Foto);
            await _servicioEmpleado.ActualizarFotografiaAsync(empleado.Id, rutaFotografia);
        }
        TempData["Message"] = "Empleado creado correctamente.";
        return RedirectToAction(nameof(Index));
    }
    public async Task<IActionResult> Editar(int id)
    {
        var empleado = await _servicioEmpleado.ObtenerPorIdAsync(id);
        if (empleado is null)
        {
            return NotFound();
        }
        if (empleado.Estado == EstadoEmpleado.Despedido)
        {
            TempData["Error"] = "Un empleado despedido no puede ser modificado.";
            return RedirectToAction(nameof(Detalles), new { id });
        }
        return View(await ConstruirModeloFormularioAsync(AModeloVista(empleado)));
    }
    [HttpPost]
    [ValidateAntiForgeryToken]
    public async Task<IActionResult> Editar(int id, ModeloFormularioEmpleado model)
    {
        if (id != model.Id)
        {
            return BadRequest();
        }
        if (!ModelState.IsValid)
        {
            return View(await ConstruirModeloFormularioAsync(model));
        }
        if (!await _servicioEmpleado.ActualizarAsync(AEntidad(model)))
        {
            return NotFound();
        }
        if (model.Foto is not null)
        {
            var rutaFotografia = await GuardarFotografiaAsync(model.Foto);
            await _servicioEmpleado.ActualizarFotografiaAsync(model.Id, rutaFotografia);
        }
        TempData["Message"] = "Empleado actualizado correctamente.";
        return RedirectToAction(nameof(Index));
    }
    [HttpPost]
    [ValidateAntiForgeryToken]
    public async Task<IActionResult> Desactivar(int id)
    {
        await _servicioEmpleado.DesactivarAsync(id);
        return RedirectToAction(nameof(Index));
    }
    [HttpPost]
    [ValidateAntiForgeryToken]
    public async Task<IActionResult> Reactivar(int id)
    {
        await _servicioEmpleado.ReactivarAsync(id);
        return RedirectToAction(nameof(Index));
    }
    [HttpPost]
    [ValidateAntiForgeryToken]
    public async Task<IActionResult> Despedir(int id)
    {
        await _servicioEmpleado.DespedirAsync(id, DateOnly.FromDateTime(DateTime.Today));
        return RedirectToAction(nameof(Index));
    }
    private async Task<ModeloFormularioEmpleado> ConstruirModeloFormularioAsync(ModeloFormularioEmpleado model)
    {
        var departamentos = await _servicioDepartamento.ObtenerTodosAsync();
        model.Departamentos = departamentos
            .Where(d => d.EstaActivo)
            .Select(d => new SelectListItem(d.Nombre, d.Id.ToString()));
        return model;
    }
    private static Empleado AEntidad(ModeloFormularioEmpleado model)
    {
        return new Empleado
        {
            Id = model.Id,
            Nombre = model.Nombre,
            Apellido = model.Apellido,
            DepartamentoId = model.DepartamentoId,
            Puesto = model.Puesto,
            Salario = model.Salario,
            FechaNacimiento = model.FechaNacimiento,
            FechaContratacion = model.FechaContratacion,
            Direccion = model.Direccion,
            Telefono = model.Telefono,
            CorreoElectronico = model.CorreoElectronico
        };
    }
    private static ModeloFormularioEmpleado AModeloVista(Empleado empleado)
    {
        return new ModeloFormularioEmpleado
        {
            Id = empleado.Id,
            Nombre = empleado.Nombre,
            Apellido = empleado.Apellido,
            DepartamentoId = empleado.DepartamentoId,
            Puesto = empleado.Puesto,
            Salario = empleado.Salario,
            FechaNacimiento = empleado.FechaNacimiento,
            FechaContratacion = empleado.FechaContratacion,
            Direccion = empleado.Direccion,
            Telefono = empleado.Telefono,
            CorreoElectronico = empleado.CorreoElectronico,
            FotoRuta = empleado.FotoRuta,
            Estado = empleado.Estado
        };
    }
    private async Task<string> GuardarFotografiaAsync(IFormFile fotografia)
    {
        if (!TiposImagenPermitidos.Contains(fotografia.ContentType))
        {
            throw new InvalidOperationException("Solo se permiten imagenes JPG, PNG o WEBP.");
        }
        var carpetaSubidas = Path.Combine(_ambiente.WebRootPath, "uploads", "empleados");
        Directory.CreateDirectory(carpetaSubidas);
        var nombreArchivo = $"{Guid.NewGuid():N}{Path.GetExtension(fotografia.FileName)}";
        var rutaAbsoluta = Path.Combine(carpetaSubidas, nombreArchivo);
        await using var stream = System.IO.File.Create(rutaAbsoluta);
        await fotografia.CopyToAsync(stream);
        return $"/uploads/empleados/{nombreArchivo}";
    }
}
