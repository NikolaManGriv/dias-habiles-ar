"""Final values shared by the app, and  the functions."""
from typing import Final

MAX_DAY: Final = 31
MIN_DAY: Final = 0
YEAR: Final = 2027
CACHE_TTL: Final = 60 * 60 * 24 * 7
API_URL: Final = "https://calendariosnacionales.com/ar/v1/{year}/provincias/{province}.json"
NATIONAL_URL: Final = "https://calendariosnacionales.com/ar/v1/{year}/nacionales.json"

PROVINCES: Final = {
    "Buenos Aires": "buenos-aires",
    "Ciudad Autónoma de Buenos Aires": "caba",
    "Catamarca": "catamarca",
    "Chaco": "chaco",
    "Chubut": "chubut",
    "Córdoba": "cordoba",
    "Corrientes": "corrientes",
    "Entre Ríos": "entre-rios",
    "Formosa": "formosa",
    "Jujuy": "jujuy",
    "La Pampa": "la-pampa",
    "La Rioja": "la-rioja",
    "Mendoza": "mendoza",
    "Misiones": "misiones",
    "Neuquén": "neuquen",
    "Río Negro": "rio-negro",
    "Salta": "salta",
    "San Juan": "san-juan",
    "San Luis": "san-luis",
    "Santa Cruz": "santa-cruz",
    "Santa Fe": "santa-fe",
    "Santiago del Estero": "santiago-del-estero",
    "Tierra del Fuego": "tierra-del-fuego",
    "Tucumán": "tucuman",
}

# ISO 3166-2 codes used by the holidays library for each province, keyed by API id.
PROVINCE_CODES: Final = {
    "buenos-aires": "B",
    "caba": "C",
    "catamarca": "K",
    "chaco": "H",
    "chubut": "U",
    "cordoba": "X",
    "corrientes": "W",
    "entre-rios": "E",
    "formosa": "P",
    "jujuy": "Y",
    "la-pampa": "L",
    "la-rioja": "F",
    "mendoza": "M",
    "misiones": "N",
    "neuquen": "Q",
    "rio-negro": "R",
    "salta": "A",
    "san-juan": "J",
    "san-luis": "D",
    "santa-cruz": "Z",
    "santa-fe": "S",
    "santiago-del-estero": "G",
    "tierra-del-fuego": "V",
    "tucuman": "T",
}
