namespace Empleados.Mvc.Modelos;
public class ModeloVistaError
{
    public string? IdSolicitud { get; set; }
    public bool MostrarIdSolicitud => !string.IsNullOrEmpty(IdSolicitud);
}
