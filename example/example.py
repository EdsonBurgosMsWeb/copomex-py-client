"""
Ejemplos de uso de copomex-py-client.

Instalación previa:
    pip install copomex-py-client
    # o en desarrollo local:
    pip install -e ..

Ejecución:
    python example.py
"""

from copomex import Copomex, CopomexAPIError, CopomexHTTPError

client = Copomex("tu-token-aqui")


def demo(label: str, fn, *args, **kwargs) -> None:
    separator = "-" * 60
    print(f"\n{separator}")
    print(f"  {label}")
    print(separator)
    try:
        result = fn(*args, **kwargs)
        print(result)
    except CopomexAPIError as e:
        print(f"  API Error [{e.code}]: {e.message}")
    except CopomexHTTPError as e:
        print(f"  HTTP Error: {e.status_code}")


# -----------------------------------------------------------------------------
# Códigos postales
# -----------------------------------------------------------------------------
demo("info_cp('06600')", client.info_cp, "06600")
demo("info_cp('06600', simplified=True)", client.info_cp, "06600", simplified=True)
demo("search_cp('066', limit=5)", client.search_cp, "066", limit=5)
demo("get_colonia_por_cp('06600')", client.get_colonia_por_cp, "06600")
demo("get_cp_por_estado('Jalisco')", client.get_cp_por_estado, "Jalisco")
demo("get_cp_por_municipio('Guadalajara')", client.get_cp_por_municipio, "Guadalajara")
demo(
    "search_cp_advanced('Jalisco', municipio='Guadalajara', limit=5)",
    client.search_cp_advanced,
    "Jalisco",
    municipio="Guadalajara",
    limit=5,
)
demo(
    "get_cp_advanced('Jalisco', municipio='Guadalajara')",
    client.get_cp_advanced,
    "Jalisco",
    municipio="Guadalajara",
)

# -----------------------------------------------------------------------------
# Estados
# -----------------------------------------------------------------------------
demo("get_estados()", client.get_estados)
demo("get_estado_clave()", client.get_estado_clave)

# -----------------------------------------------------------------------------
# Municipios
# -----------------------------------------------------------------------------
demo("get_municipio_por_estado('Jalisco')", client.get_municipio_por_estado, "Jalisco")
demo("get_municipio_clave_por_estado('Jalisco')", client.get_municipio_clave_por_estado, "Jalisco")
demo("get_municipio_clave_por_clave_estado('14')", client.get_municipio_clave_por_clave_estado, "14")

# -----------------------------------------------------------------------------
# Colonias
# -----------------------------------------------------------------------------
demo("get_colonia_por_municipio('Guadalajara')", client.get_colonia_por_municipio, "Guadalajara")
demo(
    "get_colonia_por_estado_municipio('Jalisco', 'Guadalajara')",
    client.get_colonia_por_estado_municipio,
    "Jalisco",
    "Guadalajara",
)

# -----------------------------------------------------------------------------
# Ciudades
# -----------------------------------------------------------------------------
demo("get_cities_by_state_code('14')", client.get_cities_by_state_code, "14")

# -----------------------------------------------------------------------------
# Localidades
# -----------------------------------------------------------------------------
demo(
    "get_localidad_por_estado_municipio('Jalisco', 'Guadalajara')",
    client.get_localidad_por_estado_municipio,
    "Jalisco",
    "Guadalajara",
)
demo(
    "get_localidad_por_clave_estado_municipio('14', '039')",
    client.get_localidad_por_clave_estado_municipio,
    "14",
    "039",
)
demo("info_localidad('14', '039', '0001')", client.info_localidad, "14", "039", "0001")

# -----------------------------------------------------------------------------
# Vialidades
# -----------------------------------------------------------------------------
demo(
    "get_vialidad('14', '039', 'juarez', limit=10)",
    client.get_vialidad,
    "14",
    "039",
    "juarez",
    10,
)
demo("get_tipo_vialidad()", client.get_tipo_vialidad)

# -----------------------------------------------------------------------------
# Geocoding (consume 2 créditos por llamada)
# -----------------------------------------------------------------------------
demo("info_cp_geocoding('06600')", client.info_cp_geocoding, "06600")
demo(
    "info_cp_geocoding('06600', calle='Insurgentes', numero='123')",
    client.info_cp_geocoding,
    "06600",
    calle="Insurgentes",
    numero="123",
)
demo(
    "info_cp_geocoding_reverse(19.4326, -99.1332)",
    client.info_cp_geocoding_reverse,
    19.4326,
    -99.1332,
)

# -----------------------------------------------------------------------------
# Cuenta
# -----------------------------------------------------------------------------
demo("consultas_disponibles()", client.consultas_disponibles)
demo("ultima_actualizacion_db()", client.ultima_actualizacion_db)
