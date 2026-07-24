# Sistema de Gestion de Empleados

Proyecto ASP.NET Core con dos aplicaciones independientes que comparten una misma base de datos:

- `Empleados.Mvc`: aplicacion web MVC para operadores internos.
- `Empleados.Api`: Web API REST para clientes externos.
- `Empleados.Data`: capa compartida con entidades, DbContext, Identity y servicios.
- `Empleados.Tests`: pruebas unitarias con xUnit.

## 1. Abrir el proyecto

Abre esta carpeta en Visual Studio 2022 o Visual Studio Code:

```text
C:\Users\ADMINISTRADO\Documents\UCE\TECNOLOGIAS DE INTERNET II\TI II
```

La solucion principal es:

```text
EmpleadosSolution.slnx
```

## 2. Restaurar paquetes

En una terminal dentro de la carpeta del proyecto:

```powershell
dotnet restore EmpleadosSolution.slnx
```

## 3. Crear o actualizar la base de datos

La base configurada se llama `EmpleadosProyecto2Db` y usa LocalDB.

```powershell
dotnet ef database update --project Empleados.Data\Empleados.Data.csproj --startup-project Empleados.Api\Empleados.Api.csproj --context EmpleadosDbContext
```

Esto crea las tablas de empleados, departamentos e Identity. Tambien inserta 3 departamentos y 10 empleados de prueba.

## 4. Ejecutar la aplicacion MVC

```powershell
dotnet run --project Empleados.Mvc\Empleados.Mvc.csproj
```

Al iniciar por primera vez, se crean estos usuarios:

```text
Admin: admin@empresa.local / Admin123$
RRHH:  rrhh@empresa.local / Rrhh123$
```

El rol `Admin` puede gestionar empleados y departamentos. El rol `RRHH` puede gestionar empleados, pero no eliminar departamentos.

## 5. Ejecutar la API

En otra terminal:

```powershell
dotnet run --project Empleados.Api\Empleados.Api.csproj
```

Abre Swagger en la URL que muestre la terminal, normalmente algo como:

```text
https://localhost:xxxx/swagger
```

Primero llama:

```http
POST /api/Autenticacion/login
```

Con este cuerpo:

```json
{
  "correo": "admin@empresa.local",
  "contrasena": "Admin123$"
}
```

Copia el token, presiona `Authorize` en Swagger y escribe:

```text
Bearer TU_TOKEN
```

## 6. Ejecutar pruebas

```powershell
dotnet test EmpleadosSolution.slnx
```

## 7. Estructura importante

```text
Empleados.Data\Entidades
Empleados.Data\Servicios
Empleados.Data\Migrations
Empleados.Api\Controllers
Empleados.Api\Dtos
Empleados.Mvc\Controllers
Empleados.Mvc\Modelos
Empleados.Mvc\ModelosVista
Empleados.Mvc\Views
Empleados.Tests
```

## 8. Notas

- Las fotos se guardan fisicamente en `wwwroot/uploads/empleados`.
- La base de datos guarda solo la ruta relativa de la fotografia.
- La API usa JWT Bearer.
- MVC usa cookies de Identity.
- MVC y API no se llaman entre si; ambas usan directamente `Empleados.Data`.
