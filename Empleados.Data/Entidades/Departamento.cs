using System.ComponentModel.DataAnnotations;

namespace Empleados.Data.Entidades;
public class Departamento
{
    public int Id { get; set; }
    [Required]
    [StringLength(80)]
    public string Nombre { get; set; } = string.Empty;
    [StringLength(250)]
    public string? Descripcion { get; set; }
    public bool EstaActivo { get; set; } = true;
    public ICollection<Empleado> Empleados { get; set; } = new List<Empleado>();
}
