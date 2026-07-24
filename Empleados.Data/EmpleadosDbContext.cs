using Empleados.Data.Entidades;
using Empleados.Data.Identidad;
using Microsoft.AspNetCore.Identity.EntityFrameworkCore;
using Microsoft.EntityFrameworkCore;

namespace Empleados.Data;
public class EmpleadosDbContext : IdentityDbContext<UsuarioAplicacion>
{
    public EmpleadosDbContext(DbContextOptions<EmpleadosDbContext> opciones)
        : base(opciones)
    {
    }
    public DbSet<Departamento> Departamentos => Set<Departamento>();
    public DbSet<Empleado> Empleados => Set<Empleado>();
    protected override void OnModelCreating(ModelBuilder constructorModelo)
    {
        base.OnModelCreating(constructorModelo);
        constructorModelo.Entity<Departamento>(entidad =>
        {
            entidad.Property(x => x.Nombre).HasMaxLength(80).IsRequired();
            entidad.Property(x => x.Descripcion).HasMaxLength(250);
            entidad.HasIndex(x => x.Nombre).IsUnique();
        });
        constructorModelo.Entity<Empleado>(entidad =>
        {
            entidad.Property(x => x.FotoRuta).HasMaxLength(300);
            entidad.Property(x => x.Nombre).HasMaxLength(80).IsRequired();
            entidad.Property(x => x.Apellido).HasMaxLength(80).IsRequired();
            entidad.Property(x => x.Puesto).HasMaxLength(120).IsRequired();
            entidad.Property(x => x.Salario).HasColumnType("decimal(18,2)");
            entidad.Property(x => x.Direccion).HasMaxLength(250).IsRequired();
            entidad.Property(x => x.Telefono).HasMaxLength(25).IsRequired();
            entidad.Property(x => x.CorreoElectronico).HasMaxLength(120).IsRequired();
            entidad.Property(x => x.Estado).HasConversion<string>().HasMaxLength(20);
            entidad.HasIndex(x => x.CorreoElectronico).IsUnique();
            entidad.HasOne(x => x.Departamento)
                .WithMany(x => x.Empleados)
                .HasForeignKey(x => x.DepartamentoId)
                .OnDelete(DeleteBehavior.Restrict);
        });
        InicializarCatalogos(constructorModelo);
    }
    private static void InicializarCatalogos(ModelBuilder constructorModelo)
    {
        constructorModelo.Entity<Departamento>().HasData(
            new Departamento { Id = 1, Nombre = "Recursos Humanos", Descripcion = "Gestion del talento y bienestar laboral" },
            new Departamento { Id = 2, Nombre = "Tecnologia", Descripcion = "Infraestructura, soporte y desarrollo" },
            new Departamento { Id = 3, Nombre = "Finanzas", Descripcion = "Contabilidad, pagos y presupuesto" });
        constructorModelo.Entity<Empleado>().HasData(
            new Empleado { Id = 1, Nombre = "Ana", Apellido = "Martinez", DepartamentoId = 1, Puesto = "Analista RRHH", Salario = 52000, FechaNacimiento = new DateOnly(1992, 4, 12), FechaContratacion = new DateOnly(2021, 2, 1), Direccion = "Av. Independencia 100", Telefono = "809-555-1001", CorreoElectronico = "ana.martinez@empresa.local", Estado = EstadoEmpleado.Activo },
            new Empleado { Id = 2, Nombre = "Carlos", Apellido = "Pena", DepartamentoId = 2, Puesto = "Desarrollador Junior", Salario = 65000, FechaNacimiento = new DateOnly(1998, 8, 23), FechaContratacion = new DateOnly(2023, 1, 16), Direccion = "Calle Duarte 45", Telefono = "809-555-1002", CorreoElectronico = "carlos.pena@empresa.local", Estado = EstadoEmpleado.Activo },
            new Empleado { Id = 3, Nombre = "Lucia", Apellido = "Gomez", DepartamentoId = 3, Puesto = "Contadora", Salario = 70000, FechaNacimiento = new DateOnly(1990, 11, 7), FechaContratacion = new DateOnly(2020, 7, 20), Direccion = "Calle Mella 18", Telefono = "809-555-1003", CorreoElectronico = "lucia.gomez@empresa.local", Estado = EstadoEmpleado.Activo },
            new Empleado { Id = 4, Nombre = "Miguel", Apellido = "Santos", DepartamentoId = 2, Puesto = "Soporte Tecnico", Salario = 48000, FechaNacimiento = new DateOnly(1995, 2, 14), FechaContratacion = new DateOnly(2022, 5, 9), Direccion = "Ensanche Ozama 22", Telefono = "809-555-1004", CorreoElectronico = "miguel.santos@empresa.local", Estado = EstadoEmpleado.Activo },
            new Empleado { Id = 5, Nombre = "Patricia", Apellido = "Reyes", DepartamentoId = 1, Puesto = "Coordinadora RRHH", Salario = 76000, FechaNacimiento = new DateOnly(1988, 6, 30), FechaContratacion = new DateOnly(2019, 3, 4), Direccion = "Gazcue 12", Telefono = "809-555-1005", CorreoElectronico = "patricia.reyes@empresa.local", Estado = EstadoEmpleado.Activo },
            new Empleado { Id = 6, Nombre = "Jose", Apellido = "Ramirez", DepartamentoId = 3, Puesto = "Auxiliar Financiero", Salario = 43000, FechaNacimiento = new DateOnly(1999, 9, 2), FechaContratacion = new DateOnly(2024, 4, 15), Direccion = "Villa Mella 33", Telefono = "809-555-1006", CorreoElectronico = "jose.ramirez@empresa.local", Estado = EstadoEmpleado.Activo },
            new Empleado { Id = 7, Nombre = "Elena", Apellido = "Nunez", DepartamentoId = 2, Puesto = "DBA", Salario = 92000, FechaNacimiento = new DateOnly(1987, 12, 19), FechaContratacion = new DateOnly(2018, 10, 1), Direccion = "Naco 78", Telefono = "809-555-1007", CorreoElectronico = "elena.nunez@empresa.local", Estado = EstadoEmpleado.Activo },
            new Empleado { Id = 8, Nombre = "Rafael", Apellido = "Ortiz", DepartamentoId = 3, Puesto = "Analista de Presupuesto", Salario = 68000, FechaNacimiento = new DateOnly(1991, 1, 28), FechaContratacion = new DateOnly(2021, 9, 13), Direccion = "Bella Vista 40", Telefono = "809-555-1008", CorreoElectronico = "rafael.ortiz@empresa.local", Estado = EstadoEmpleado.Activo },
            new Empleado { Id = 9, Nombre = "Camila", Apellido = "Fernandez", DepartamentoId = 1, Puesto = "Reclutadora", Salario = 50000, FechaNacimiento = new DateOnly(1996, 5, 5), FechaContratacion = new DateOnly(2022, 11, 21), Direccion = "Los Prados 64", Telefono = "809-555-1009", CorreoElectronico = "camila.fernandez@empresa.local", Estado = EstadoEmpleado.Inactivo },
            new Empleado { Id = 10, Nombre = "Victor", Apellido = "Diaz", DepartamentoId = 2, Puesto = "Administrador de Redes", Salario = 81000, FechaNacimiento = new DateOnly(1989, 7, 17), FechaContratacion = new DateOnly(2017, 6, 12), Direccion = "Arroyo Hondo 7", Telefono = "809-555-1010", CorreoElectronico = "victor.diaz@empresa.local", Estado = EstadoEmpleado.Activo });
    }
}
