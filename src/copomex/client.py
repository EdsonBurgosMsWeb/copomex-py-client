from __future__ import annotations

from typing import Optional

import requests

from .exceptions import CopomexAPIError, CopomexHTTPError

_DEFAULT_BASE_URL = "https://api.copomex.com/query"


class Copomex:
    """Cliente para la API de Copomex (https://copomex.com)."""

    def __init__(self, token: str, timeout: int = 10, base_url: Optional[str] = None) -> None:
        self.token = token
        self.timeout = timeout
        self._base_url = base_url or _DEFAULT_BASE_URL
        self._session = requests.Session()

    def _get(self, path: str, params: Optional[dict] = None) -> dict | list:
        url = f"{self._base_url}/{path}"
        query: dict = {"token": self.token}
        if params:
            query.update({k: v for k, v in params.items() if v is not None})

        response = self._session.get(url, params=query, timeout=self.timeout)

        if not response.ok:
            raise CopomexHTTPError(response.status_code)

        data = response.json()

        # Algunos endpoints devuelven una lista de objetos envueltos
        if isinstance(data, list):
            for item in data:
                if item.get("error"):
                    raise CopomexAPIError(item.get("code_error", 0), item.get("error_message", ""))
            return [item.get("response", item) for item in data]

        if data.get("error"):
            raise CopomexAPIError(data.get("code_error", 0), data.get("error_message", ""))

        return data.get("response", data)

    # -------------------------------------------------------------------------
    # Códigos postales
    # -------------------------------------------------------------------------

    def info_cp(self, cp: str, *, simplified: bool = False) -> dict:
        params = {"type": "simplified"} if simplified else None
        return self._get(f"info_cp/{cp}", params)

    def search_cp(self, texto: str, *, limit: Optional[int] = None) -> dict:
        return self._get(f"search_cp/{texto}", {"limit": limit})

    def get_colonia_por_cp(self, cp: str) -> dict:
        return self._get(f"get_colonia_por_cp/{cp}")

    def get_cp_por_estado(self, estado: str) -> dict:
        return self._get(f"get_cp_por_estado/{estado}")

    def get_cp_por_municipio(self, municipio: str) -> dict:
        return self._get(f"get_cp_por_municipio/{municipio}")

    def search_cp_advanced(
        self,
        estado: str,
        *,
        limit: Optional[int] = None,
        municipio: Optional[str] = None,
        colonia: Optional[str] = None,
    ) -> dict:
        return self._get(
            f"search_cp_advanced/{estado}",
            {"limit": limit, "municipio": municipio, "colonia": colonia},
        )

    def get_cp_advanced(
        self,
        estado: str,
        *,
        limit: Optional[int] = None,
        municipio: Optional[str] = None,
        colonia: Optional[str] = None,
    ) -> dict:
        return self._get(
            f"get_cp_advanced/{estado}",
            {"limit": limit, "municipio": municipio, "colonia": colonia},
        )

    # -------------------------------------------------------------------------
    # Estados
    # -------------------------------------------------------------------------

    def get_estados(self) -> dict:
        return self._get("get_estados")

    def get_estado_clave(self) -> dict:
        return self._get("get_estado_clave")

    # -------------------------------------------------------------------------
    # Municipios
    # -------------------------------------------------------------------------

    def get_municipio_por_estado(self, estado: str) -> dict:
        return self._get(f"get_municipio_por_estado/{estado}")

    def get_municipio_clave_por_estado(self, estado: str) -> dict:
        return self._get(f"get_municipio_clave_por_estado/{estado}")

    def get_municipio_clave_por_clave_estado(self, clave: str) -> dict:
        return self._get(f"get_municipio_clave_por_clave_estado/{clave}")

    # -------------------------------------------------------------------------
    # Colonias
    # -------------------------------------------------------------------------

    def get_colonia_por_municipio(self, municipio: str) -> dict:
        return self._get(f"get_colonia_por_municipio/{municipio}")

    def get_colonia_por_estado_municipio(self, estado: str, municipio: str) -> dict:
        return self._get(
            "get_colonia_por_estado_municipio",
            {"estado": estado, "municipio": municipio},
        )

    # -------------------------------------------------------------------------
    # Ciudades
    # -------------------------------------------------------------------------

    def get_cities_by_state_code(self, clave_estado: str) -> dict:
        return self._get(f"getCitiesByStateCode/{clave_estado}")

    # -------------------------------------------------------------------------
    # Localidades
    # -------------------------------------------------------------------------

    def get_localidad_por_estado_municipio(self, estado: str, municipio: str) -> dict:
        return self._get(
            "get_localidad_por_estado_municipio",
            {"estado": estado, "municipio": municipio},
        )

    def get_localidad_por_clave_estado_municipio(
        self, clave_estado: str, clave_municipio: str
    ) -> dict:
        return self._get(
            "get_localidad_por_clave_estado_municipio",
            {"clave_estado": clave_estado, "clave_municipio": clave_municipio},
        )

    def info_localidad(
        self, clave_estado: str, clave_municipio: str, clave_localidad: str
    ) -> dict:
        return self._get(
            "info_localidad",
            {
                "clave_estado": clave_estado,
                "clave_municipio": clave_municipio,
                "clave_localidad": clave_localidad,
            },
        )

    # -------------------------------------------------------------------------
    # Vialidades
    # -------------------------------------------------------------------------

    def get_vialidad(
        self,
        clave_estado: str,
        clave_municipio: str,
        busqueda: str,
        limit: int,
        *,
        clave_localidad: Optional[str] = None,
    ) -> dict:
        return self._get(
            "get_vialidad",
            {
                "clave_estado": clave_estado,
                "clave_municipio": clave_municipio,
                "busqueda": busqueda,
                "limit": limit,
                "clave_localidad": clave_localidad,
            },
        )

    def get_tipo_vialidad(self) -> dict:
        return self._get("get_tipo_vialidad")

    # -------------------------------------------------------------------------
    # Geocoding — 2 créditos por consulta
    # -------------------------------------------------------------------------

    def info_cp_geocoding(
        self,
        cp: str,
        *,
        type: Optional[str] = None,
        calle: Optional[str] = None,
        numero: Optional[str] = None,
    ) -> dict:
        return self._get(
            f"info_cp_geocoding/{cp}",
            {"type": type, "calle": calle, "numero": numero},
        )

    def info_cp_geocoding_reverse(self, lat: float, lng: float) -> dict:
        return self._get(
            "info_cp_geocoding_reverse",
            {"lat": lat, "lng": lng},
        )

    # -------------------------------------------------------------------------
    # Cuenta
    # -------------------------------------------------------------------------

    def consultas_disponibles(self) -> dict:
        return self._get("cuenta/consultas_disponibles")

    def ultima_actualizacion_db(self) -> dict:
        return self._get("cuenta/ultima_actualizacion_db")
