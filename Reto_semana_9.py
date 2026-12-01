import random

def simular_canica(niveles=12):
    """
    Simulacion de la caída de una canica a través de una serie de niveles de obstáculos.
    
    Parámetros:
    niveles (int): El número de niveles que la canica debe descender. Por defecto es 12.
    
    Retorna:
    int: El número del contenedor final (del 1 al 13) donde termina la canica.
    """
    
    # La canica siempre empieza en la posición 0 (luego se suma 1 para el contenedor)
    posicion = 0
    
    print(f"\n--- Iniciando simulación de caída ({niveles} niveles) ---")
    
    # Ciclo para decidir 12 veces la dirección (izquierda o derecha)
    for i in range(niveles):
        # random.choice elige aleatoriamente entre 0 (izquierda) o 1 (derecha)
        decision = random.choice([0, 1])
        
        if decision == 0:
            print(f"Nivel {i+1}: La canica va a la IZQUIERDA.")
            # Si va a la izquierda, no sumamos nada (se queda en su posición)
        else:
            print(f"Nivel {i+1}: La canica va a la DERECHA.")
            # Si va a la derecha, sumamos 1 a su posición
            posicion += 1
            
    # Los contenedores suelen numerarse del 1 en adelante, 
    # por lo que a la posición final le sumamos 1.
    contenedor_final = posicion + 1
    
    print("--------------------------------------------------")
    print(f"¡La canica ha caído en el contenedor #{contenedor_final}!")
    
    # Criterio de evaluación: Retorna un valor entero
    return contenedor_final


# ==========================================
# Bloque para ejecutar la función
# ==========================================
if __name__ == "__main__":
    # Llamamos a la función sin parámetros para probar el valor por defecto (12)
    resultado = simular_canica()
    
    # Imprimimos el retorno para comprobar que funciona
    print(f"\n[RETORNO DE LA FUNCIÓN]: {resultado} (Tipo de dato: {type(resultado).__name__})")
    
    # Si quieres probar con otra cantidad de niveles, puedes descomentar la siguiente línea:
    # simular_canica(5)
    # Entregable reto hecho G.J.S 
    # Matrucula: 010812154
