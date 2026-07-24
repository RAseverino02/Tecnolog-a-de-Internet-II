using System.ComponentModel.DataAnnotations;

namespace Empleados.Mvc.ModelosVista.Autenticacion;
public class ModeloVistaInicioSesion
{
    [Required(ErrorMessage = "El correo es obligatorio.")]
    [EmailAddress(ErrorMessage = "Digite un correo valido.")]
    public string Correo { get; set; } = string.Empty;
    [Required(ErrorMessage = "La contrasena es obligatoria.")]
    [DataType(DataType.Password)]
    public string Contrasena { get; set; } = string.Empty;
    public bool Recordarme { get; set; }
}
