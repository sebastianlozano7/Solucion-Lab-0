import math
def bsa(height_cm, weight_kg):
    """
    BSA = sqrt((height_cm * weight_kg) / 3600)
    """
    return math.sqrt((height_cm * weight_kg) / 3600)
if __name__ == "__main__":
    h = float(input("Altura (cm): "))
    w = float(input("Peso (kg): "))
    area = bsa(h, w)
    print(f"BSA estimada: {area:.2f} m²")

if area < 1.20:
    print("Su BSA es muy bajo (hipotrofia) ")
elif 1.20 < area < 1.50:
    print("Su BSA es bajo")    
elif 1.50 < area < 1.90:
    print("Su BSA es normal")
elif 1.90 < area < 2.20:
    print("Su BSA es alto")
else:
    print("Su BSA es muy alto (hipertrofia/obesidad)")