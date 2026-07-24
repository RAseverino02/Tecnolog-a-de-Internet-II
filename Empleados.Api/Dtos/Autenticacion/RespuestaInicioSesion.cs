namespace Empleados.Api.Dtos.Autenticacion;
public class RespuestaInicioSesion
{
    public string Token { get; set; } = string.Empty;
    public DateTime ExpiraEn { get; set; }
}
