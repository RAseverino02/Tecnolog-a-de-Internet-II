using Microsoft.AspNetCore.Identity;

namespace Empleados.Data.Identidad;
public class UsuarioAplicacion : IdentityUser
{
    public string NombreCompleto { get; set; } = string.Empty;
}
