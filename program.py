def verifica_padrao_101(text):
    Status = "q0"

    for letra in text:
        if letra not in ("0", "1"):
            return False  # se letra la binariu

        if Status == "q0":
            if letra == "1":
                Status = "q1"
            #se letra = '0', mantén Status q0

        elif Status == "q1":
            if letra == "0":
                Status = "q2"
            # se letra = '1', mantén Status q1 (ainda busca 10)

        elif Status == "q2":
            if letra == "1":
                # padrao '101' hetan!
                return True
            else:
                # se letra = '0', reinisia busca padrao
                Status = "q0"

    return False  # loop remata, la hetan padrao 101


# --- Programa Principal ---
text = input("Favor hakerek string binariu: ")

if verifica_padrao_101(text):
    print("ACEITA: padrao '101' hetan!")
else:
    print("LA ACEITA: padrao '101' la hetan.")
