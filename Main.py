# def my_function():
#     for i in range(20,21):
#         if i  == 20:
#             print("kamu mendapatkan 20!")
#
# my_function()

from random import randint
dice = ["1","2","3","4","5","6",]
dice_acak = randint (0,5)

print(dice[dice_acak])


tahun = int(input("kamu lahir ditahun berapa?"))
if tahun > 1980 and tahun <= 1994:
    print("kamu adalah minelenial!")
elif tahun > 1994:
    print("kamu adalah gen z")
try:
    umur = int (input("umur kamu berapa?:"))
except ValueError:
    print("kamu mengatik dalam bentuk tipe string gunakan bilangan bulat (int)untuk  input data")
    umur = int(input("umur kamu berapa?:"))
if umur > 18:
    print(f"kamu bisa mengedarai di umur {umur}!")
