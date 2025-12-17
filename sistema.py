# HECHOS DEL SISTEMA
# Contiene los hechos que utilizaremos para el razonamiento

def obtener_casos_prueba():
    return [
        {
            "descripcion": "Distancia corta, clima bueno, sin transporte público",
            "hechos": {
                "distancia": "corta",
                "clima": "bueno",
                "transporte_publico": False
            }
        },
        {
            "descripcion": "Distancia media, clima malo, con transporte público",
            "hechos": {
                "distancia": "media",
                "clima": "malo",
                "transporte_publico": True
            }
        },
        {
            "descripcion": "Distancia larga, cualquier clima",
            "hechos": {
                "distancia": "larga",
                "clima": "bueno",
                "transporte_publico": False
            }
        }
    ]

# REGLAS

# Regla 1 
# Si la distancia es corta y el clima es bueno
# Se recomienda caminar
def regla_caminar(hechos):
    return hechos["distancia"] == "corta" and hechos["clima"] == "bueno"

# Regla 2
# Si la distancia es media y hay transporte publico
# Se recomienda usar transporte publico
def regla_autobus(hechos):
    return hechos["distancia"] == "media" and hechos["transporte_publico"] is True

# Regla 3
# Si la distancia es larga
# Se recomienda usar automovil
def regla_automovil(hechos):
    return hechos["distancia"] == "larga"


# Base de reglas
# Representada diccionario contiene
# nombre, condicion y accion
REGLAS = [
    {
        "nombre": "Regla Caminar",
        "condicion": regla_caminar,
        "accion": lambda: "Caminar"
    },
    {
        "nombre": "Regla Autobús",
        "condicion": regla_autobus,
        "accion": lambda: "Autobús"
    },
    {
        "nombre": "Regla Automóvil",
        "condicion": regla_automovil,
        "accion": lambda: "Automóvil"
    }
]

# MOTOR DE INFERENCIA
# Evalua las reglas utilizando los hechos y genera su conclusion
def motor_inferencia(hechos, reglas):
    for regla in reglas:
        if regla["condicion"](hechos):
            return regla["nombre"], regla["accion"]()

    return "Ninguna", "No se pudo determinar un transporte"

# ===============================
# PROGRAMA PRINCIPAL
# ===============================

from hechos import obtener_casos_prueba
from reglas import REGLAS
from motor_inferencia import motor_inferencia


def main():
    casos = obtener_casos_prueba()

    for caso in casos:
        print(caso["descripcion"])
        print("Hechos:", caso["hechos"])

        regla, recomendacion = motor_inferencia(caso["hechos"], REGLAS)

        print("Regla aplicada:", regla)
        print("Recomendación final:", recomendacion)
        print("-" * 50)


if __name__ == "__main__":
    main()
