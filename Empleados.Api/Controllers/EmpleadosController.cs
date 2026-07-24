using AutoMapper;
using Empleados.Api.Dtos.Empleados;
using Empleados.Data.Comun;
using Empleados.Data.Entidades;
using Empleados.Data.Servicios.Empleados;
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Mvc;

namespace Empleados.Api.Controllers;
[ApiController]
[Authorize]
[Route("api/[controller]")]
public class EmpleadosController : ControllerBase
{
    private static readonly string[] TiposImagenPermitidos = ["image/jpeg", "image/png", "image/webp"];
    private readonly IServicioEmpleado _servicioEmpleado;
    private readonly IMapper _mapeador;
    private readonly IWebHostEnvironment _ambiente;
    public EmpleadosController(IServicioEmpleado servicioEmpleado, IMapper mapeador, IWebHostEnvironment ambiente)
    {
        _servicioEmpleado = servicioEmpleado;
        _mapeador = mapeador;
        _ambiente = ambiente;
    }
    [HttpGet]
    public async Task<ActionResult<ResultadoPaginado<EmpleadoDto>>> ObtenerPaginado([FromQuery] ConsultaEmpleado consulta)
    {
        var resultado = await _servicioEmpleado.ObtenerPaginadoAsync(consulta);
        return Ok(new ResultadoPaginado<EmpleadoDto>
        {
            Elementos = _mapeador.Map<IReadOnlyList<EmpleadoDto>>(resultado.Elementos),
            TotalRegistros = resultado.TotalRegistros,
            Pagina = resultado.Pagina,
            TamanoPagina = resultado.TamanoPagina
        });
    }
    [HttpGet("{id:int}")]
    public async Task<ActionResult<EmpleadoDto>> ObtenerPorId(int id)
    {
        var empleado = await _servicioEmpleado.ObtenerPorIdAsync(id);
        return empleado is null ? NotFound() : Ok(_mapeador.Map<EmpleadoDto>(empleado));
    }
    [HttpPost]
    [Authorize(Roles = "Admin,RRHH")]
    public async Task<ActionResult<EmpleadoDto>> Crear(CrearEmpleadoDto dto)
    {
        var empleado = _mapeador.Map<Empleado>(dto);
        var creado = await _servicioEmpleado.CrearAsync(empleado);
        var cargado = await _servicioEmpleado.ObtenerPorIdAsync(creado.Id);
        var resultado = _mapeador.Map<EmpleadoDto>(cargado);
        return CreatedAtAction(nameof(ObtenerPorId), new { id = resultado.Id }, resultado);
    }
    [HttpPut("{id:int}")]
    [Authorize(Roles = "Admin,RRHH")]
    public async Task<IActionResult> Actualizar(int id, ActualizarEmpleadoDto dto)
    {
        var empleado = _mapeador.Map<Empleado>(dto);
        empleado.Id = id;
        return await _servicioEmpleado.ActualizarAsync(empleado) ? NoContent() : NotFound();
    }
    [HttpPatch("{id:int}/desactivar")]
    [Authorize(Roles = "Admin,RRHH")]
    public async Task<IActionResult> Desactivar(int id)
    {
        return await _servicioEmpleado.DesactivarAsync(id) ? NoContent() : NotFound();
    }
    [HttpPatch("{id:int}/reactivar")]
    [Authorize(Roles = "Admin,RRHH")]
    public async Task<IActionResult> Reactivar(int id)
    {
        return await _servicioEmpleado.ReactivarAsync(id) ? NoContent() : NotFound();
    }
    [HttpPatch("{id:int}/despedir")]
    [Authorize(Roles = "Admin,RRHH")]
    public async Task<IActionResult> Despedir(int id, RegistrarDespidoDto dto)
    {
        return await _servicioEmpleado.DespedirAsync(id, dto.FechaTerminacion) ? NoContent() : NotFound();
    }
    [HttpPost("{id:int}/fotografia")]
    [Authorize(Roles = "Admin,RRHH")]
    [RequestSizeLimit(2_000_000)]
    public async Task<IActionResult> SubirFotografia(int id, IFormFile fotografia)
    {
        if (fotografia.Length == 0)
        {
            return BadRequest("Debe enviar una fotografia.");
        }
        if (!TiposImagenPermitidos.Contains(fotografia.ContentType))
        {
            return Problem("Solo se permiten imagenes JPG, PNG o WEBP.", statusCode: StatusCodes.Status422UnprocessableEntity);
        }
        var carpetaSubidas = Path.Combine(_ambiente.WebRootPath, "uploads", "empleados");
        Directory.CreateDirectory(carpetaSubidas);
        var extensionArchivo = Path.GetExtension(fotografia.FileName);
        var nombreArchivo = $"{Guid.NewGuid():N}{extensionArchivo}";
        var rutaAbsoluta = Path.Combine(carpetaSubidas, nombreArchivo);
        await using (var stream = System.IO.File.Create(rutaAbsoluta))
        {
            await fotografia.CopyToAsync(stream);
        }
        var rutaRelativa = $"/uploads/empleados/{nombreArchivo}";
        return await _servicioEmpleado.ActualizarFotografiaAsync(id, rutaRelativa)
            ? Ok(new { rutaFotografia = rutaRelativa })
            : NotFound();
    }
}
