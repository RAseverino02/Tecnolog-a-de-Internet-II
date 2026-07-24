using Empleados.Data.Comun;
using Empleados.Data.Entidades;
using Microsoft.EntityFrameworkCore;

namespace Empleados.Data.Servicios.Empleados;
public class ServicioEmpleado : IServicioEmpleado
{
    private readonly EmpleadosDbContext _contexto;
    public ServicioEmpleado(EmpleadosDbContext contexto)
    {
        _contexto = contexto;
    }
    public async Task<ResultadoPaginado<Empleado>> ObtenerPaginadoAsync(ConsultaEmpleado consulta)
    {
        var pagina = consulta.Pagina < 1 ? 1 : consulta.Pagina;
        var tamanoPagina = consulta.TamanoPagina is < 1 or > 100 ? 10 : consulta.TamanoPagina;
        var consultaEmpleados = _contexto.Empleados
            .Include(e => e.Departamento)
            .AsNoTracking()
            .AsQueryable();
        if (!string.IsNullOrWhiteSpace(consulta.Nombre))
        {
            consultaEmpleados = consultaEmpleados.Where(e => e.Nombre.Contains(consulta.Nombre));
        }
        if (!string.IsNullOrWhiteSpace(consulta.Apellido))
        {
            consultaEmpleados = consultaEmpleados.Where(e => e.Apellido.Contains(consulta.Apellido));
        }
        if (consulta.FechaContratacion.HasValue)
        {
            consultaEmpleados = consultaEmpleados.Where(e => e.FechaContratacion == consulta.FechaContratacion.Value);
        }
        var totalRegistros = await consultaEmpleados.CountAsync();
        var elementos = await consultaEmpleados
            .OrderBy(e => e.Apellido)
            .ThenBy(e => e.Nombre)
            .Skip((pagina - 1) * tamanoPagina)
            .Take(tamanoPagina)
            .ToListAsync();
        return new ResultadoPaginado<Empleado>
        {
            Elementos = elementos,
            TotalRegistros = totalRegistros,
            Pagina = pagina,
            TamanoPagina = tamanoPagina
        };
    }
    public Task<Empleado?> ObtenerPorIdAsync(int id)
    {
        return _contexto.Empleados
            .Include(e => e.Departamento)
            .FirstOrDefaultAsync(e => e.Id == id);
    }
    public async Task<Empleado> CrearAsync(Empleado empleado)
    {
        empleado.Estado = EstadoEmpleado.Activo;
        empleado.CreadoEn = DateTime.UtcNow;
        _contexto.Empleados.Add(empleado);
        await _contexto.SaveChangesAsync();
        return empleado;
    }
    public async Task<bool> ActualizarAsync(Empleado empleado)
    {
        var existente = await _contexto.Empleados.FindAsync(empleado.Id);
        if (existente is null || existente.Estado == EstadoEmpleado.Despedido)
        {
            return false;
        }
        existente.Nombre = empleado.Nombre;
        existente.Apellido = empleado.Apellido;
        existente.DepartamentoId = empleado.DepartamentoId;
        existente.Puesto = empleado.Puesto;
        existente.Salario = empleado.Salario;
        existente.FechaNacimiento = empleado.FechaNacimiento;
        existente.FechaContratacion = empleado.FechaContratacion;
        existente.Direccion = empleado.Direccion;
        existente.Telefono = empleado.Telefono;
        existente.CorreoElectronico = empleado.CorreoElectronico;
        existente.ModificadoEn = DateTime.UtcNow;
        await _contexto.SaveChangesAsync();
        return true;
    }
    public async Task<bool> DesactivarAsync(int id)
    {
        var empleado = await _contexto.Empleados.FindAsync(id);
        if (empleado is null || empleado.Estado == EstadoEmpleado.Despedido)
        {
            return false;
        }
        empleado.Estado = EstadoEmpleado.Inactivo;
        empleado.ModificadoEn = DateTime.UtcNow;
        await _contexto.SaveChangesAsync();
        return true;
    }
    public async Task<bool> ReactivarAsync(int id)
    {
        var empleado = await _contexto.Empleados.FindAsync(id);
        if (empleado is null || empleado.Estado == EstadoEmpleado.Despedido)
        {
            return false;
        }
        empleado.Estado = EstadoEmpleado.Activo;
        empleado.ModificadoEn = DateTime.UtcNow;
        await _contexto.SaveChangesAsync();
        return true;
    }
    public async Task<bool> DespedirAsync(int id, DateOnly fechaTerminacion)
    {
        var empleado = await _contexto.Empleados.FindAsync(id);
        if (empleado is null || empleado.Estado == EstadoEmpleado.Despedido)
        {
            return false;
        }
        empleado.Estado = EstadoEmpleado.Despedido;
        empleado.FechaTerminacion = fechaTerminacion;
        empleado.ModificadoEn = DateTime.UtcNow;
        await _contexto.SaveChangesAsync();
        return true;
    }
    public async Task<bool> ActualizarFotografiaAsync(int id, string rutaFotografia)
    {
        var empleado = await _contexto.Empleados.FindAsync(id);
        if (empleado is null)
        {
            return false;
        }
        empleado.FotoRuta = rutaFotografia;
        empleado.ModificadoEn = DateTime.UtcNow;
        await _contexto.SaveChangesAsync();
        return true;
    }
}
