using Empleados.Data;
using Empleados.Data.Entidades;
using Empleados.Data.Servicios.Empleados;
using Microsoft.EntityFrameworkCore;

namespace Empleados.Tests;

public class ServicioEmpleadoTests
{
    [Fact]
    public async Task ActualizarAsync_CuandoEmpleadoEstaDespedido_RetornaFalso()
    {
        var opciones = new DbContextOptionsBuilder<EmpleadosDbContext>()
            .UseInMemoryDatabase(Guid.NewGuid().ToString())
            .Options;

        await using var contexto = new EmpleadosDbContext(opciones);
        contexto.Departamentos.Add(new Departamento { Id = 1, Nombre = "Tecnologia" });
        contexto.Empleados.Add(new Empleado
        {
            Id = 1,
            Nombre = "Victor",
            Apellido = "Diaz",
            DepartamentoId = 1,
            Puesto = "Administrador de Redes",
            Salario = 81000,
            FechaNacimiento = new DateOnly(1989, 7, 17),
            FechaContratacion = new DateOnly(2017, 6, 12),
            FechaTerminacion = new DateOnly(2026, 1, 10),
            Direccion = "Arroyo Hondo 7",
            Telefono = "809-555-1010",
            CorreoElectronico = "victor.diaz@empresa.local",
            Estado = EstadoEmpleado.Despedido
        });
        await contexto.SaveChangesAsync();

        var servicio = new ServicioEmpleado(contexto);
        var resultado = await servicio.ActualizarAsync(new Empleado
        {
            Id = 1,
            Nombre = "Victor Modificado",
            Apellido = "Diaz",
            DepartamentoId = 1,
            Puesto = "Administrador de Redes",
            Salario = 90000,
            FechaNacimiento = new DateOnly(1989, 7, 17),
            FechaContratacion = new DateOnly(2017, 6, 12),
            Direccion = "Nueva direccion",
            Telefono = "809-555-1010",
            CorreoElectronico = "victor.diaz@empresa.local"
        });

        Assert.False(resultado);
    }
}
