using System.ComponentModel.DataAnnotations;

namespace Empleados.Data.Entidades;
public class Empleado
{
    public int Id { get; set; }
    [StringLength(300)]
    public string? FotoRuta { get; set; }
    [Required]
    [StringLength(80)]
    public string Nombre { get; set; } = string.Empty;
    [Required]
    [StringLength(80)]
    public string Apellido { get; set; } = string.Empty;
    public int DepartamentoId { get; set; }
    public Departamento? Departamento { get; set; }
    [Required]
    [StringLength(120)]
    public string Puesto { get; set; } = string.Empty;
    public decimal Salario { get; set; }
    public DateOnly FechaNacimiento { get; set; }
    public DateOnly FechaContratacion { get; set; }
    public DateOnly? FechaTerminacion { get; set; }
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
    public EstadoEmpleado Estado { get; set; } = EstadoEmpleado.Activo;
    public DateTime CreadoEn { get; set; } = DateTime.UtcNow;
    public DateTime? ModificadoEn { get; set; }
}
