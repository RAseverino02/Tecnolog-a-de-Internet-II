using Empleados.Data.Comun;
using Empleados.Data.Entidades;

namespace Empleados.Mvc.ModelosVista.Empleados;
public class ModeloListadoEmpleados
{
    public ResultadoPaginado<Empleado> Empleados { get; set; } = new();
    public string? Nombre { get; set; }
    public string? Apellido { get; set; }
    public DateOnly? FechaContratacion { get; set; }
}
