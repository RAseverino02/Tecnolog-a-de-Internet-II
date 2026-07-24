using Empleados.Data.Comun;
using Empleados.Data.Entidades;

namespace Empleados.Data.Servicios.Empleados;
public interface IServicioEmpleado
{
    Task<ResultadoPaginado<Empleado>> ObtenerPaginadoAsync(ConsultaEmpleado consulta);
    Task<Empleado?> ObtenerPorIdAsync(int id);
    Task<Empleado> CrearAsync(Empleado empleado);
    Task<bool> ActualizarAsync(Empleado empleado);
    Task<bool> DesactivarAsync(int id);
    Task<bool> ReactivarAsync(int id);
    Task<bool> DespedirAsync(int id, DateOnly fechaTerminacion);
    Task<bool> ActualizarFotografiaAsync(int id, string rutaFotografia);
}
