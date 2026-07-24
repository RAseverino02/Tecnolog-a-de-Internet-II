using System.ComponentModel.DataAnnotations;
using Empleados.Data.Entidades;
using Microsoft.AspNetCore.Mvc.Rendering;

namespace Empleados.Mvc.ModelosVista.Empleados;
public class ModeloFormularioEmpleado
{
    public int Id { get; set; }
    [Required(ErrorMessage = "El nombre es obligatorio.")]
    [StringLength(80)]
    public string Nombre { get; set; } = string.Empty;
    [Required(ErrorMessage = "El apellido es obligatorio.")]
    [StringLength(80)]
    public string Apellido { get; set; } = string.Empty;
    [Display(Name = "Departamento")]
    [Range(1, int.MaxValue, ErrorMessage = "Seleccione un departamento.")]
    public int DepartamentoId { get; set; }
    [Required]
    [StringLength(120)]
    public string Puesto { get; set; } = string.Empty;
    [Range(1, 10000000)]
    public decimal Salario { get; set; }
    [DataType(DataType.Date)]
    [Display(Name = "Fecha de nacimiento")]
    public DateOnly FechaNacimiento { get; set; } = DateOnly.FromDateTime(DateTime.Today.AddYears(-18));
    [DataType(DataType.Date)]
    [Display(Name = "Fecha de contratacion")]
    public DateOnly FechaContratacion { get; set; } = DateOnly.FromDateTime(DateTime.Today);
    [Required]
    [StringLength(250)]
    public string Direccion { get; set; } = string.Empty;
    [Required]
    [StringLength(25)]
    public string Telefono { get; set; } = string.Empty;
    [Required]
    [EmailAddress]
    [StringLength(120)]
    [Display(Name = "Correo electronico")]
    public string CorreoElectronico { get; set; } = string.Empty;
    public string? FotoRuta { get; set; }
    [Display(Name = "Fotografia")]
    public IFormFile? Foto { get; set; }
    public EstadoEmpleado Estado { get; set; } = EstadoEmpleado.Activo;
    public IEnumerable<SelectListItem> Departamentos { get; set; } = Enumerable.Empty<SelectListItem>();
}
