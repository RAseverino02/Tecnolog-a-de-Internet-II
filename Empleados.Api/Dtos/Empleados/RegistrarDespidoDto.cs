using System.ComponentModel.DataAnnotations;

namespace Empleados.Api.Dtos.Empleados;
public class RegistrarDespidoDto
{
    [Required]
    public DateOnly FechaTerminacion { get; set; } = DateOnly.FromDateTime(DateTime.Today);
}
