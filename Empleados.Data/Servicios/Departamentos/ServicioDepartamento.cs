using Empleados.Data.Entidades;
using Microsoft.EntityFrameworkCore;

namespace Empleados.Data.Servicios.Departamentos;
public class ServicioDepartamento : IServicioDepartamento
{
    private readonly EmpleadosDbContext _contexto;
    public ServicioDepartamento(EmpleadosDbContext contexto)
    {
        _contexto = contexto;
    }
    public async Task<IReadOnlyList<Departamento>> ObtenerTodosAsync()
    {
        return await _contexto.Departamentos
            .AsNoTracking()
            .OrderBy(d => d.Nombre)
            .ToListAsync();
    }
    public Task<Departamento?> ObtenerPorIdAsync(int id)
    {
        return _contexto.Departamentos.FirstOrDefaultAsync(d => d.Id == id);
    }
    public async Task<Departamento> CrearAsync(Departamento departamento)
    {
        _contexto.Departamentos.Add(departamento);
        await _contexto.SaveChangesAsync();
        return departamento;
    }
    public async Task<bool> ActualizarAsync(Departamento departamento)
    {
        var existente = await _contexto.Departamentos.FindAsync(departamento.Id);
        if (existente is null)
        {
            return false;
        }
        existente.Nombre = departamento.Nombre;
        existente.Descripcion = departamento.Descripcion;
        existente.EstaActivo = departamento.EstaActivo;
        await _contexto.SaveChangesAsync();
        return true;
    }
    public async Task<bool> EliminarAsync(int id)
    {
        var departamento = await _contexto.Departamentos
            .Include(d => d.Empleados)
            .FirstOrDefaultAsync(d => d.Id == id);
        if (departamento is null || departamento.Empleados.Count > 0)
        {
            return false;
        }
        _contexto.Departamentos.Remove(departamento);
        await _contexto.SaveChangesAsync();
        return true;
    }
}
