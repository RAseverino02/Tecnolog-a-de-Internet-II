namespace Empleados.Api.Dtos.Empleados;
public class EmpleadoDto
{
    public int Id { get; set; }
    public string? FotoRuta { get; set; }
    public string Nombre { get; set; } = string.Empty;
    public string Apellido { get; set; } = string.Empty;
    public int DepartamentoId { get; set; }
    public string Departamento { get; set; } = string.Empty;
    public string Puesto { get; set; } = string.Empty;
    public decimal Salario { get; set; }
    public DateOnly FechaNacimiento { get; set; }
    public DateOnly FechaContratacion { get; set; }
    public DateOnly? FechaTerminacion { get; set; }
    public string Direccion { get; set; } = string.Empty;
    public string Telefono { get; set; } = string.Empty;
    public string CorreoElectronico { get; set; } = string.Empty;
    public string Estado { get; set; } = string.Empty;
}
