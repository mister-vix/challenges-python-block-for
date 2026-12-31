def factorielle(n):
    ft = 1
    for i in range(1,n+1):
        ft *= i
    return ft

print(factorielle(5))

def est_carre_parfait(nombre):
    for i in range(nombre):
        mlt = i * i
        if mlt == nombre:
            return True
        elif mlt > nombre:
            return False
        
print(est_carre_parfait(10))