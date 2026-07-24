namespace Empleados.Data.Comun;
public class ResultadoPaginado<T>
{
    public IReadOnlyList<T> Elementos { get; set; } = Array.Empty<T>();
    public int TotalRegistros { get; set; }
    public int Pagina { get; set; }
    public int TamanoPagina { get; set; }
    public int TotalPaginas => TamanoPagina <= 0 ? 0 : (int)Math.Ceiling(TotalRegistros / (double)TamanoPagina);
}
