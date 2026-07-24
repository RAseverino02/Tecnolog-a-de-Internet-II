using System.ComponentModel.DataAnnotations;

namespace Empleados.Api.Dtos.Empleados;
public class CrearEmpleadoDto
{
    [Required]
    [StringLength(80)]
    public string Nombre { get; set; } = string.Empty;
    [Required]
    [StringLength(80)]
    public string Apellido { get; set; } = string.Empty;
    [Range(1, int.MaxValue)]
    public int DepartamentoId { get; set; }
    [Required]
    [StringLength(120)]
    public string Puesto { get; set; } = string.Empty;
    [Range(1, 10000000)]
    public decimal Salario { get; set; }
    [Required]
    public DateOnly FechaNacimiento { get; set; }
    [Required]
    public DateOnly FechaContratacion { get; set; }
    [Required]
    [StringLength(250)]
    public string Direccion { get; set; } = string.Empty;
    [Required]
    [StringLength(25)]
    public string Telefono { get; set; } = string.Empty;
    [Required]
    [EmailAddress]
    [StringLength(120)]
    public string CorreoElectronico { get; set; } = string.Empty;
}
