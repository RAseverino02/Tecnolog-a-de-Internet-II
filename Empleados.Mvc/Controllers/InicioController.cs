using System.Diagnostics;
using Microsoft.AspNetCore.Mvc;
using Empleados.Mvc.Modelos;

namespace Empleados.Mvc.Controllers;
public class InicioController : Controller
{
    private readonly ILogger<InicioController> _registrador;
    public InicioController(ILogger<InicioController> registrador)
    {
        _registrador = registrador;
    }
    public IActionResult Index()
    {
        return View();
    }
    public IActionResult Privacidad()
    {
        return View();
    }
    [ResponseCache(Duration = 0, Location = ResponseCacheLocation.None, NoStore = true)]
    public IActionResult Error()
    {
        return View(new ModeloVistaError { IdSolicitud = Activity.Current?.Id ?? HttpContext.TraceIdentifier });
    }
}
