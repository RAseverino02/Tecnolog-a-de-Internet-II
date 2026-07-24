using Empleados.Data.Identidad;
using Empleados.Mvc.ModelosVista.Autenticacion;
using Microsoft.AspNetCore.Identity;
using Microsoft.AspNetCore.Mvc;

namespace Empleados.Mvc.Controllers;
public class CuentaController : Controller
{
    private readonly SignInManager<UsuarioAplicacion> _administradorInicioSesion;
    public CuentaController(SignInManager<UsuarioAplicacion> administradorInicioSesion)
    {
        _administradorInicioSesion = administradorInicioSesion;
    }
    [HttpGet]
    public IActionResult IniciarSesion(string? urlRetorno = null)
    {
        ViewData["UrlRetorno"] = urlRetorno;
        return View(new ModeloVistaInicioSesion());
    }
    [HttpPost]
    [ValidateAntiForgeryToken]
    public async Task<IActionResult> IniciarSesion(ModeloVistaInicioSesion model, string? urlRetorno = null)
    {
        ViewData["UrlRetorno"] = urlRetorno;
        if (!ModelState.IsValid)
        {
            return View(model);
        }
        var resultado = await _administradorInicioSesion.PasswordSignInAsync(model.Correo, model.Contrasena, model.Recordarme, lockoutOnFailure: false);
        if (resultado.Succeeded)
        {
            return LocalRedirect(urlRetorno ?? Url.Action("Index", "Empleados")!);
        }
        ModelState.AddModelError(string.Empty, "Credenciales invalidas.");
        return View(model);
    }
    [HttpPost]
    [ValidateAntiForgeryToken]
    public async Task<IActionResult> CerrarSesion()
    {
        await _administradorInicioSesion.SignOutAsync();
        return RedirectToAction(nameof(IniciarSesion));
    }
}
