using Empleados.Data.Entidades;

namespace Empleados.Data.Servicios.Departamentos;
public interface IServicioDepartamento
{
    Task<IReadOnlyList<Departamento>> ObtenerTodosAsync();
    Task<Departamento?> ObtenerPorIdAsync(int id);
    Task<Departamento> CrearAsync(Departamento departamento);
    Task<bool> ActualizarAsync(Departamento departamento);
    Task<bool> EliminarAsync(int id);
}
