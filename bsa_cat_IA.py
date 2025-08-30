import math

def bsa(height_cm, weight_kg):
    """
    BSA = sqrt((height_cm * weight_kg) / 3600)
    """
    return math.sqrt((height_cm * weight_kg) / 3600)

def clasificar_bsa(area):
    """
    Clasifica la BSA según los siguientes rangos:
    - BSA bajo (hipotrofia): < 1.5 m²
    - BSA normal: 1.5–2.0 m²
    - BSA alto (hipertrofia/obesidad): > 2.0 m²
    """
    if area < 1.5:
        return "BSA bajo (hipotrofia)"
    elif 1.5 <= area <= 2.0:
        return "BSA normal"
    else:
        return "BSA alto (hipertrofia/obesidad)"

if __name__ == "__main__":
    h = float(input("Altura (cm): "))
    w = float(input("Peso (kg): "))
    area = bsa(h, w)
    clasificacion = clasificar_bsa(area)
    print(f"BSA estimada: {area:.2f} m²")
    print(f"Clasificación: {clasificacion}")