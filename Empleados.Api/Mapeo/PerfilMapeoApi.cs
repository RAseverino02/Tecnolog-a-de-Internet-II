using AutoMapper;
using Empleados.Api.Dtos.Departamentos;
using Empleados.Api.Dtos.Empleados;
using Empleados.Data.Entidades;

namespace Empleados.Api.Mapeo;
public class PerfilMapeoApi : Profile
{
    public PerfilMapeoApi()
    {
        CreateMap<Departamento, DepartamentoDto>();
        CreateMap<CrearDepartamentoDto, Departamento>();
        CreateMap<ActualizarDepartamentoDto, Departamento>();
        CreateMap<Empleado, EmpleadoDto>()
            .ForMember(dest => dest.Departamento, opt => opt.MapFrom(src => src.Departamento == null ? string.Empty : src.Departamento.Nombre))
            .ForMember(dest => dest.Estado, opt => opt.MapFrom(src => src.Estado.ToString()));
        CreateMap<CrearEmpleadoDto, Empleado>();
        CreateMap<ActualizarEmpleadoDto, Empleado>();
    }
}
