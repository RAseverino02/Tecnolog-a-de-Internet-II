using Microsoft.AspNetCore.Mvc;

namespace Empleados.Api.Intermediarios;
public class MiddlewareManejoExcepciones
{
    private readonly RequestDelegate _siguiente;
    private readonly ILogger<MiddlewareManejoExcepciones> _registrador;
    public MiddlewareManejoExcepciones(RequestDelegate siguiente, ILogger<MiddlewareManejoExcepciones> registrador)
    {
        _siguiente = siguiente;
        _registrador = registrador;
    }
    public async Task InvokeAsync(HttpContext contexto)
    {
        try
        {
            await _siguiente(contexto);
        }
        catch (Exception excepcion)
        {
            _registrador.LogError(excepcion, "Error no controlado en la API");
            var problema = new ProblemDetails
            {
                Status = StatusCodes.Status500InternalServerError,
                Title = "Ocurrio un error inesperado.",
                Detail = "El servidor no pudo completar la solicitud.",
                Instance = contexto.Request.Path
            };
            contexto.Response.StatusCode = problema.Status.Value;
            contexto.Response.ContentType = "application/problem+json";
            await contexto.Response.WriteAsJsonAsync(problema);
        }
    }
}
