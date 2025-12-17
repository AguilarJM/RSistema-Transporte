# Sistema Experto para Recomendación de Transporte
Examen de Recuperación – Programación Lógica

---

## Objetivo del proyecto

El objetivo de este proyecto es desarrollar un sistema experto sencillo basado en reglas, utilizando Python, que permita recomendar un medio de transporte a una persona de acuerdo con ciertas condiciones.  
El sistema simula los principios de la programación lógica mediante la separación de hechos, reglas y un motor de inferencia, sin utilizar librerías externas.

---

## Descripción de la base de conocimiento

La base de conocimiento del sistema está compuesta por hechos y reglas.

### Hechos
Los hechos representan la información inicial que el sistema utiliza para razonar.  
Se definen mediante estructuras adecuadas en Python (diccionarios y listas) para facilitar su evaluación por el sistema.

Los hechos considerados son:
- Distancia del recorrido: corta, media o larga
- Estado del clima: bueno o malo
- Disponibilidad de transporte público: True o False

---

### Reglas del sistema

Las reglas representan el conocimiento experto y se implementan como funciones independientes, siguiendo una estructura lógica del tipo SI–ENTONCES.

Las reglas implementadas son:
- Si la distancia es corta y el clima es bueno → recomendar caminar
- Si la distancia es corta y el clima es malo → recomendar taxi
- Si la distancia es media y hay transporte público → recomendar autobús
- Si la distancia es larga → recomendar automóvil

Cada regla puede evaluarse de forma independiente y no se utilizan estructuras if-elif-else directas.

---

## Motor de inferencia

El motor de inferencia es el componente encargado de realizar el razonamiento lógico del sistema.  
Su funcionamiento consiste en recibir los hechos iniciales, analizar dinámicamente las reglas disponibles y determinar cuál se cumple primero para generar una conclusión o recomendación final.

---

## Casos utilizados y explicación

Para validar el funcionamiento del sistema se implementaron varios casos de prueba.  
Cada caso muestra los hechos de entrada, la regla aplicada y la recomendación final.

Los casos utilizados son:
- Distancia corta, clima bueno, sin transporte público
- Distancia media, clima malo, con transporte público
- Distancia larga, cualquier clima
- Distancia corta, clima malo

Estos casos permiten comprobar que el sistema toma decisiones correctas de acuerdo con las reglas definidas.

---

## Instrucciones para ejecutar el proyecto

### Requisitos
- Python 3.8 o superior
- No se requiere el uso de librerías externas

### Ejecución
Desde la carpeta donde se encuentra el archivo sistema.py, ejecutar el siguiente comando:

```bash
python sistema.py
