using System.ComponentModel.DataAnnotations;

namespace Empleados.Api.Dtos.Departamentos;
public class ActualizarDepartamentoDto
{
    [Required]
    [StringLength(80)]
    public string Nombre { get; set; } = string.Empty;
    [StringLength(250)]
    public string? Descripcion { get; set; }
    public bool EstaActivo { get; set; } = true;
}
