namespace Empleados.Data.Servicios.Empleados;
public class ConsultaEmpleado
{
    public int Pagina { get; set; } = 1;
    public int TamanoPagina { get; set; } = 10;
    public string? Nombre { get; set; }
    public string? Apellido { get; set; }
    public DateOnly? FechaContratacion { get; set; }
}
