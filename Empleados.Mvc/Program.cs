using Empleados.Data;
using Empleados.Data.Identidad;
using Empleados.Data.Semillas;
using Empleados.Data.Servicios.Departamentos;
using Empleados.Data.Servicios.Empleados;
using Microsoft.AspNetCore.Identity;
using Microsoft.EntityFrameworkCore;
var constructorAplicacion = WebApplication.CreateBuilder(args);
constructorAplicacion.Services.AddDbContext<EmpleadosDbContext>(opciones =>
    opciones.UseSqlServer(constructorAplicacion.Configuration.GetConnectionString("DefaultConnection")));
constructorAplicacion.Services
    .AddIdentity<UsuarioAplicacion, IdentityRole>(opciones =>
    {
        opciones.Password.RequiredLength = 8;
        opciones.Password.RequireDigit = true;
        opciones.Password.RequireUppercase = true;
        opciones.Password.RequireLowercase = true;
        opciones.Password.RequireNonAlphanumeric = true;
    })
    .AddEntityFrameworkStores<EmpleadosDbContext>()
    .AddDefaultTokenProviders();
constructorAplicacion.Services.ConfigureApplicationCookie(opciones =>
{
    opciones.LoginPath = "/Cuenta/IniciarSesion";
    opciones.AccessDeniedPath = "/Cuenta/IniciarSesion";
});
constructorAplicacion.Services.AddScoped<IServicioEmpleado, ServicioEmpleado>();
constructorAplicacion.Services.AddScoped<IServicioDepartamento, ServicioDepartamento>();
constructorAplicacion.Services.AddControllersWithViews();
var aplicacion = constructorAplicacion.Build();
if (!aplicacion.Environment.IsDevelopment())
{
    aplicacion.UseExceptionHandler("/Inicio/Error");
    aplicacion.UseHsts();
}
aplicacion.UseHttpsRedirection();
aplicacion.UseStaticFiles();
aplicacion.UseRouting();
aplicacion.UseAuthentication();
aplicacion.UseAuthorization();
aplicacion.MapControllerRoute(
    name: "default",
    pattern: "{controller=Empleados}/{action=Index}/{id?}");
await InicializadorIdentidad.SeedAsync(aplicacion.Services);
aplicacion.Run();
