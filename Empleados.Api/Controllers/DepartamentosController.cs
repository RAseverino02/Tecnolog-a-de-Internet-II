using AutoMapper;
using Empleados.Api.Dtos.Departamentos;
using Empleados.Data.Entidades;
using Empleados.Data.Servicios.Departamentos;
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Mvc;

namespace Empleados.Api.Controllers;
[ApiController]
[Authorize]
[Route("api/[controller]")]
public class DepartamentosController : ControllerBase
{
    private readonly IServicioDepartamento _servicioDepartamento;
    private readonly IMapper _mapeador;
    public DepartamentosController(IServicioDepartamento servicioDepartamento, IMapper mapeador)
    {
        _servicioDepartamento = servicioDepartamento;
        _mapeador = mapeador;
    }
    [HttpGet]
    public async Task<ActionResult<IReadOnlyList<DepartamentoDto>>> ObtenerTodos()
    {
        var departamentos = await _servicioDepartamento.ObtenerTodosAsync();
        return Ok(_mapeador.Map<IReadOnlyList<DepartamentoDto>>(departamentos));
    }
    [HttpGet("{id:int}")]
    public async Task<ActionResult<DepartamentoDto>> ObtenerPorId(int id)
    {
        var departamento = await _servicioDepartamento.ObtenerPorIdAsync(id);
        return departamento is null ? NotFound() : Ok(_mapeador.Map<DepartamentoDto>(departamento));
    }
    [HttpPost]
    [Authorize(Roles = "Admin")]
    public async Task<ActionResult<DepartamentoDto>> Crear(CrearDepartamentoDto dto)
    {
        var departamento = _mapeador.Map<Departamento>(dto);
        var creado = await _servicioDepartamento.CrearAsync(departamento);
        var resultado = _mapeador.Map<DepartamentoDto>(creado);
        return CreatedAtAction(nameof(ObtenerPorId), new { id = resultado.Id }, resultado);
    }
    [HttpPut("{id:int}")]
    [Authorize(Roles = "Admin")]
    public async Task<IActionResult> Actualizar(int id, ActualizarDepartamentoDto dto)
    {
        var departamento = _mapeador.Map<Departamento>(dto);
        departamento.Id = id;
        return await _servicioDepartamento.ActualizarAsync(departamento) ? NoContent() : NotFound();
    }
    [HttpDelete("{id:int}")]
    [Authorize(Roles = "Admin")]
    public async Task<IActionResult> Eliminar(int id)
    {
        return await _servicioDepartamento.EliminarAsync(id)
            ? NoContent()
            : Problem("No se puede eliminar un departamento inexistente o con empleados asociados.", statusCode: StatusCodes.Status422UnprocessableEntity);
    }
}
