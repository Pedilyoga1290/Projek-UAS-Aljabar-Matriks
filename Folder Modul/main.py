import fadhil041 as pd

def paparkan_matriks(matriks):
    for baris in matriks:
        print(baris)
        
Matriks_A = [
    [1, 2],
    [2, 3]
]
Matriks_B = [
    [4, 6],
    [6, 5]
]

print(f"Matriks A : {Matriks_A}")

print(f"\nMatriks B : {Matriks_B}")

print("\n1. Perkalian Matriks")

hasil_kali = pd.mult(Matriks_A, Matriks_B)
paparkan_matriks(hasil_kali)

print("\n2. Frobenius Norm")

hasil_norm = pd.norm(hasil_kali)
print(f"Frobenius Norm Dari Hasil Perkaliannya adalah : {hasil_norm}")

print("\n3. Hasil Invers")

hasil_invers = pd.invers(hasil_kali)
paparkan_matriks(hasil_invers)
