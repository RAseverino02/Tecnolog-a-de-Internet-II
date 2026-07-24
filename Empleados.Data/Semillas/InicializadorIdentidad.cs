using Empleados.Data.Identidad;
using Microsoft.AspNetCore.Identity;
using Microsoft.Extensions.DependencyInjection;

namespace Empleados.Data.Semillas;
public static class InicializadorIdentidad
{
    public const string RolAdmin = "Admin";
    public const string RolRrhh = "RRHH";
    public static async Task SeedAsync(IServiceProvider serviceProvider)
    {
        using var scope = serviceProvider.CreateScope();
        var administradorRoles = scope.ServiceProvider.GetRequiredService<RoleManager<IdentityRole>>();
        var administradorUsuarios = scope.ServiceProvider.GetRequiredService<UserManager<UsuarioAplicacion>>();
        await AsegurarRolAsync(administradorRoles, RolAdmin);
        await AsegurarRolAsync(administradorRoles, RolRrhh);
        await AsegurarUsuarioAsync(
            administradorUsuarios,
            correo: "admin@empresa.local",
            contrasena: "Admin123$",
            nombreCompleto: "Administrador del Sistema",
            rol: RolAdmin);
        await AsegurarUsuarioAsync(
            administradorUsuarios,
            correo: "rrhh@empresa.local",
            contrasena: "Rrhh123$",
            nombreCompleto: "Operador Recursos Humanos",
            rol: RolRrhh);
    }
    private static async Task AsegurarRolAsync(RoleManager<IdentityRole> administradorRoles, string rol)
    {
        if (!await administradorRoles.RoleExistsAsync(rol))
        {
            await administradorRoles.CreateAsync(new IdentityRole(rol));
        }
    }
    private static async Task AsegurarUsuarioAsync(
        UserManager<UsuarioAplicacion> administradorUsuarios,
        string correo,
        string contrasena,
        string nombreCompleto,
        string rol)
    {
        var usuario = await administradorUsuarios.FindByEmailAsync(correo);
        if (usuario is null)
        {
            usuario = new UsuarioAplicacion
            {
                UserName = correo,
                Email = correo,
                EmailConfirmed = true,
                NombreCompleto = nombreCompleto
            };
            await administradorUsuarios.CreateAsync(usuario, contrasena);
        }
        if (!await administradorUsuarios.IsInRoleAsync(usuario, rol))
        {
            await administradorUsuarios.AddToRoleAsync(usuario, rol);
        }
    }
}
