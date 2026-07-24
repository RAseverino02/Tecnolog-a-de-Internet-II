using System.Text;
using Empleados.Api.Mapeo;
using Empleados.Api.Intermediarios;
using Empleados.Api.Opciones;
using Empleados.Data;
using Empleados.Data.Identidad;
using Empleados.Data.Semillas;
using Empleados.Data.Servicios.Departamentos;
using Empleados.Data.Servicios.Empleados;
using Microsoft.AspNetCore.Authentication.JwtBearer;
using Microsoft.AspNetCore.Identity;
using Microsoft.EntityFrameworkCore;
using Microsoft.IdentityModel.Tokens;
using Microsoft.OpenApi.Models;
var constructorAplicacion = WebApplication.CreateBuilder(args);
constructorAplicacion.Services.Configure<OpcionesJwt>(constructorAplicacion.Configuration.GetSection("Jwt"));
var opcionesJwt = constructorAplicacion.Configuration.GetSection("Jwt").Get<OpcionesJwt>()
    ?? throw new InvalidOperationException("La configuracion Jwt es requerida.");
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
constructorAplicacion.Services
    .AddAuthentication(JwtBearerDefaults.AuthenticationScheme)
    .AddJwtBearer(opciones =>
    {
        opciones.TokenValidationParameters = new TokenValidationParameters
        {
            ValidateIssuer = true,
            ValidateAudience = true,
            ValidateLifetime = true,
            ValidateIssuerSigningKey = true,
            ValidIssuer = opcionesJwt.Issuer,
            ValidAudience = opcionesJwt.Audience,
            IssuerSigningKey = new SymmetricSecurityKey(Encoding.UTF8.GetBytes(opcionesJwt.SecretKey))
        };
    });
constructorAplicacion.Services.AddAuthorization();
constructorAplicacion.Services.AddScoped<IServicioEmpleado, ServicioEmpleado>();
constructorAplicacion.Services.AddScoped<IServicioDepartamento, ServicioDepartamento>();
constructorAplicacion.Services.AddAutoMapper(typeof(PerfilMapeoApi));
constructorAplicacion.Services.AddCors(opciones =>
{
    opciones.AddPolicy("AllowDevelopmentClients", politica =>
        politica.AllowAnyOrigin()
            .AllowAnyHeader()
            .AllowAnyMethod());
});
constructorAplicacion.Services.AddControllers();
constructorAplicacion.Services.AddEndpointsApiExplorer();
constructorAplicacion.Services.AddSwaggerGen(opciones =>
{
    opciones.SwaggerDoc("v1", new OpenApiInfo
    {
        Title = "Empleados API",
        Version = "v1",
        Description = "API REST para gestionar empleados y departamentos."
    });
    opciones.AddSecurityDefinition("Bearer", new OpenApiSecurityScheme
    {
        Description = "Escriba: Bearer {token}",
        Name = "Authorization",
        In = ParameterLocation.Header,
        Type = SecuritySchemeType.ApiKey,
        Scheme = "Bearer"
    });
    opciones.AddSecurityRequirement(new OpenApiSecurityRequirement
    {
        {
            new OpenApiSecurityScheme
            {
                Reference = new OpenApiReference
                {
                    Type = ReferenceType.SecurityScheme,
                    Id = "Bearer"
                }
            },
            Array.Empty<string>()
        }
    });
});
var aplicacion = constructorAplicacion.Build();
aplicacion.UseMiddleware<MiddlewareManejoExcepciones>();
if (aplicacion.Environment.IsDevelopment())
{
    aplicacion.UseSwagger();
    aplicacion.UseSwaggerUI();
}
aplicacion.UseHttpsRedirection();
aplicacion.UseStaticFiles();
aplicacion.UseCors("AllowDevelopmentClients");
aplicacion.UseAuthentication();
aplicacion.UseAuthorization();
aplicacion.MapControllers();
await InicializadorIdentidad.SeedAsync(aplicacion.Services);
aplicacion.Run();
