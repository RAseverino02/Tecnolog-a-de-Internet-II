using System.ComponentModel.DataAnnotations;

namespace Empleados.Api.Dtos.Autenticacion;
public class SolicitudInicioSesion
{
    [Required]
    [EmailAddress]
    public string Correo { get; set; } = string.Empty;
    [Required]
    public string Contrasena { get; set; } = string.Empty;
}
