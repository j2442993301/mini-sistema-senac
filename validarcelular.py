def validarcelular():
    validar = input("deseja validar seu celular?").lower.strip()
    if validar == "sim" or validar =="s":
        print("celular validado com sucesso")
    else:
        print("autoriza~ção bloqueada")