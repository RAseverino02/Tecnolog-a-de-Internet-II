using Empleados.Data.Entidades;
using Empleados.Data.Servicios.Departamentos;
using Empleados.Mvc.ModelosVista.Departamentos;
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Mvc;

namespace Empleados.Mvc.Controllers;
[Authorize]
public class DepartamentosController : Controller
{
    private readonly IServicioDepartamento _servicioDepartamento;
    public DepartamentosController(IServicioDepartamento servicioDepartamento)
    {
        _servicioDepartamento = servicioDepartamento;
    }
    public async Task<IActionResult> Index()
    {
        return View(await _servicioDepartamento.ObtenerTodosAsync());
    }
    [Authorize(Roles = "Admin")]
    public IActionResult Crear()
    {
        return View(new ModeloFormularioDepartamento());
    }
    [HttpPost]
    [Authorize(Roles = "Admin")]
    [ValidateAntiForgeryToken]
    public async Task<IActionResult> Crear(ModeloFormularioDepartamento model)
    {
        if (!ModelState.IsValid)
        {
            return View(model);
        }
        await _servicioDepartamento.CrearAsync(AEntidad(model));
        return RedirectToAction(nameof(Index));
    }
    [Authorize(Roles = "Admin")]
    public async Task<IActionResult> Editar(int id)
    {
        var departamento = await _servicioDepartamento.ObtenerPorIdAsync(id);
        return departamento is null ? NotFound() : View(AModeloVista(departamento));
    }
    [HttpPost]
    [Authorize(Roles = "Admin")]
    [ValidateAntiForgeryToken]
    public async Task<IActionResult> Editar(int id, ModeloFormularioDepartamento model)
    {
        if (id != model.Id)
        {
            return BadRequest();
        }
        if (!ModelState.IsValid)
        {
            return View(model);
        }
        return await _servicioDepartamento.ActualizarAsync(AEntidad(model))
            ? RedirectToAction(nameof(Index))
            : NotFound();
    }
    [HttpPost]
    [Authorize(Roles = "Admin")]
    [ValidateAntiForgeryToken]
    public async Task<IActionResult> Eliminar(int id)
    {
        if (!await _servicioDepartamento.EliminarAsync(id))
        {
            TempData["Error"] = "No se puede eliminar un departamento con empleados asociados.";
        }
        return RedirectToAction(nameof(Index));
    }
    private static Departamento AEntidad(ModeloFormularioDepartamento model)
    {
        return new Departamento
        {
            Id = model.Id,
            Nombre = model.Nombre,
            Descripcion = model.Descripcion,
            EstaActivo = model.EstaActivo
        };
    }
    private static ModeloFormularioDepartamento AModeloVista(Departamento departamento)
    {
        return new ModeloFormularioDepartamento
        {
            Id = departamento.Id,
            Nombre = departamento.Nombre,
            Descripcion = departamento.Descripcion,
            EstaActivo = departamento.EstaActivo
        };
    }
}
