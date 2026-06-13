def mult(A, B):
    baris_A = len(A)
    kolom_A = len(A[0])
    baris_B = len(B)
    kolom_B = len(B[0])

    if kolom_A != baris_B:
        raise ValueError
    C = [[0 for _ in range(kolom_B)] for _ in range(baris_A)]
    for i in range(baris_A):
        for k in range(kolom_B):
            for j in range(kolom_A):
                C[i][k] += A[i][j] * B[j][k]
                
    return C

def norm(A):
    kuadrat = 0
    for baris in A:
        for elemen in baris:
            kuadrat += elemen ** 2
            
    return kuadrat ** 0.5

def invers(A):
    if len(A) != 2 or len(A[0]) != 2:
        raise ValueError

    a, b = A[0][0], A[0][1]
    c, d = A[1][0], A[1][1]
    det = (a * d) - (b * c)

    if det == 0:
        raise ValueError
    invers = [
        [d / det, -b / det],
        [-c / det, a / det]
    ]
    
    return invers
