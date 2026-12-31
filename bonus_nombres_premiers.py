def est_premier(n):
    if n < 2:
        return False
    for i in range(2,n):
        if n % i == 0:
            return False
    return True

print(est_premier(5))

def compter_premiers(limite):
    c = 0
    for i in range(2,limite):
        if est_premier(i):
            c += 1
    return c

print(compter_premiers(15))