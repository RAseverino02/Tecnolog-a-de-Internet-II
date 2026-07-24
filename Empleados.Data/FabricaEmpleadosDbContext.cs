using Microsoft.EntityFrameworkCore;
using Microsoft.EntityFrameworkCore.Design;

namespace Empleados.Data;
public class FabricaEmpleadosDbContext : IDesignTimeDbContextFactory<EmpleadosDbContext>
{
    public EmpleadosDbContext CreateDbContext(string[] argumentos)
    {
        var constructorOpciones = new DbContextOptionsBuilder<EmpleadosDbContext>();
        constructorOpciones.UseSqlServer("Server=(localdb)\\MSSQLLocalDB;Database=EmpleadosProyecto2Db;Trusted_Connection=True;MultipleActiveResultSets=true;TrustServerCertificate=True");
        return new EmpleadosDbContext(constructorOpciones.Options);
    }
}
