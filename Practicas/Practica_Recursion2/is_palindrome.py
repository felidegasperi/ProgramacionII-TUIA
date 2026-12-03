def is_palindrome(string: str) -> bool:
    #caso base
    if len(string) <= 1:
        return True
    # caso base 2
    elif string[0] != string[-1]:
        return False
    else:
        return is_palindrome(string[1:-1])

#prueba = is_palindrome("radar")

#print(prueba)

# ---- iterativo ----

def is_palindrome_ite(string: str) -> bool:
    inicio = 0
    fin = len(string) - 1

    while inicio < fin:
        if string[inicio] != string[fin]:
            return False
        inicio += 1
        fin -= 1
    return True

prueba2 = is_palindrome_ite("radar")

print(prueba2)