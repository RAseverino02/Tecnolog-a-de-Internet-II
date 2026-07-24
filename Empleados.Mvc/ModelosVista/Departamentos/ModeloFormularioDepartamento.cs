using System.ComponentModel.DataAnnotations;

namespace Empleados.Mvc.ModelosVista.Departamentos;
public class ModeloFormularioDepartamento
{
    public int Id { get; set; }
    [Required]
    [StringLength(80)]
    public string Nombre { get; set; } = string.Empty;
    [StringLength(250)]
    public string? Descripcion { get; set; }
    public bool EstaActivo { get; set; } = true;
}
