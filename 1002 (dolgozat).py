#1. Feladat
import math

a = float(input("első befogó: "))
b = float(input("második befogó: "))

c = math.sqrt(a**2 + b**2)

print("átfogó hossza:", round(c, 2))

#------------------------------------------

#2. Feladat

tomeg = float(input("test tömeged (kg): "))
magassag_cm = float(input("test magasságod (cm): "))

magassag = magassag_cm / 100

bmi = tomeg / (magassag ** 2)

print("(testtömeg Indexed (BMI Érték)):", round(bmi, 2))

#------------------------------------------
#3. Feladat

osszeg = float(input("Irj be egy összeget (Ft): "))
kamat_szazalek = float(input("Add meg a éves kamatot (%): "))
ev = int(input("Add meg az évek számát: "))

kamat = osszeg * (kamat_szazalek / 100) * ev
megtakaritas = osszeg + kamat

print("kamat összege:", round(kamat, 2), "Ft")
print("megtakarításod összesen:", round(megtakaritas, 2), "Ft")

