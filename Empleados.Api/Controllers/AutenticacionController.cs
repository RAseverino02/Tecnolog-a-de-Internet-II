using System.IdentityModel.Tokens.Jwt;
using System.Security.Claims;
using System.Text;
using Empleados.Api.Dtos.Autenticacion;
using Empleados.Api.Opciones;
using Empleados.Data.Identidad;
using Microsoft.AspNetCore.Identity;
using Microsoft.AspNetCore.Mvc;
using Microsoft.Extensions.Options;
using Microsoft.IdentityModel.Tokens;

namespace Empleados.Api.Controllers;
[ApiController]
[Route("api/[controller]")]
public class AutenticacionController : ControllerBase
{
    private readonly UserManager<UsuarioAplicacion> _administradorUsuarios;
    private readonly OpcionesJwt _opcionesJwt;
    public AutenticacionController(UserManager<UsuarioAplicacion> administradorUsuarios, IOptions<OpcionesJwt> opcionesJwt)
    {
        _administradorUsuarios = administradorUsuarios;
        _opcionesJwt = opcionesJwt.Value;
    }
    [HttpPost("login")]
    [ProducesResponseType(typeof(RespuestaInicioSesion), StatusCodes.Status200OK)]
    [ProducesResponseType(StatusCodes.Status401Unauthorized)]
    public async Task<ActionResult<RespuestaInicioSesion>> IniciarSesion(SolicitudInicioSesion solicitud)
    {
        var usuario = await _administradorUsuarios.FindByEmailAsync(solicitud.Correo);
        if (usuario is null || !await _administradorUsuarios.CheckPasswordAsync(usuario, solicitud.Contrasena))
        {
            return Unauthorized();
        }
        var roles = await _administradorUsuarios.GetRolesAsync(usuario);
        var expiraEn = DateTime.UtcNow.AddMinutes(_opcionesJwt.ExpirationMinutes);
        var reclamaciones = new List<Claim>
        {
            new(JwtRegisteredClaimNames.Sub, usuario.Id),
            new(JwtRegisteredClaimNames.Email, usuario.Email ?? string.Empty),
            new(ClaimTypes.Name, usuario.Email ?? string.Empty)
        };
        reclamaciones.AddRange(roles.Select(rol => new Claim(ClaimTypes.Role, rol)));
        var clave = new SymmetricSecurityKey(Encoding.UTF8.GetBytes(_opcionesJwt.SecretKey));
        var credenciales = new SigningCredentials(clave, SecurityAlgorithms.HmacSha256);
        var token = new JwtSecurityToken(
            issuer: _opcionesJwt.Issuer,
            audience: _opcionesJwt.Audience,
            claims: reclamaciones,
            expires: expiraEn,
            signingCredentials: credenciales);
        return Ok(new RespuestaInicioSesion
        {
            Token = new JwtSecurityTokenHandler().WriteToken(token),
            ExpiraEn = expiraEn
        });
    }
}
