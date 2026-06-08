def kalikan_matriks_vektor(A, v):
    pilihan_x = A[0][0] * v[0] + A[0][1] * v[1]
    pilihan_y = A[1][0] * v[0] + A[1][1] * v[1]
    return [pilihan_x, pilihan_y]

def kalikan_skalar_vektor(lambd, v):
    return [lambd * v[0], lambd * v[1]]

def cek_persamaan_eigen(A, v, lambd):
    kiri = kalikan_matriks_vektor(A, v)
    kanan = kalikan_skalar_vektor(lambd, v)
    if kiri == kanan:
        print(f"Benar! Vektor {v} adalah eigenvector[cite: 37, 48].")
        print(f"Arahnya tidak berubah, hanya diskalakan sebesar nilai eigen: {lambd}[cite: 37].")
        return True
    else:
        print(f"Salah. Vektor {v} bukan eigenvector dari matriks tersebut.")
        return False
