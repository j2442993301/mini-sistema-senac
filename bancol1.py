saldos = {
   "saldoconta":0,
   "score":2000
}
cadastro = {}
senha = {
   "senha_usuario":1212
}

import re
while(True):
    print("\nbanco naster")
    print("\n1 - cadastro\n2 - deposito\n3 - sacar\n4 - consultar saldo\n5 - alterar senha")
    try:
       option = int(input("selecione uma opcao:"))
       if not option:
            print("nao deixe o campo vazio")
       elif(option==1):
           print("1 - cadastro de pessoa fisica\n2 - cadastro de pessoa juridica")
           opcao = int(input("selecione uma opção:"))
           if(opcao==1 or opcao ==2):
                while(True):
                    nomepessoa = input("\ndigite seu nome:")
                    if not nomepessoa:
                     print("nao pode ficar vazio")
                    elif nomepessoa.replace(" ","").isalpha():
                      cadastro["nome:"] = nomepessoa
                      print("nome cadastrado")
                    break
                while(True):
                    datanasci = input("digite sua data de nascimento:")
                    if not datanasci:
                     print("campo vazio digite novamente")
                    elif datanasci.replace(" ","").isalnum():
                     cadastro["data de nascimento:"] = int(datanasci)
                     print("informação recebida")
                     break
                while(True):
                    documentacao = input("digite seu cpf ou cnpj:")
                    if not documentacao:
                     print("campo vazio digite novamente")
                    elif documentacao.replace(" ","").isalnum():
                     cadastro["documentação(rg/cpf):"] = int(documentacao)
                     print("informação recebida")
                     break
                while(True):
                    rg =  input("digite seu rg:")
                    if not rg:
                     print("campo vazio, tente novamente")
                    elif rg.replace(" ","").isalnum():
                     cadastro["rg:"] = int(rg)
                     print("informação recebida")
                     break
                while(True):
                    telefone = input("digite seu numero de telefone:")
                    if not telefone:
                       print("campo vazio digite algo")
                    elif telefone.isdigit():
                       cadastro["telefone:"] = int(telefone)
                       print("informação salva")
                    break
                while(True):
                    endereco = input("digite seu endereço:")
                    if not endereco:
                       print("campo vazio tente novamente")
                    elif endereco.replace(" ","").isalpha():
                       cadastro["endereço:"] = endereco
                       print("informação salva")
                       break
                while(True):
                   numero_imovel = input("digite o numero de sua casa:")
                   if not numero_imovel:
                      print("campo vazio digite novamente")
                   elif numero_imovel.isdigit():
                      cadastro["numero do imovel:"] = int(numero_imovel)
                      print("informação salva")
                      break
                while(True):
                   cep = input("digite seu cep:")
                   if not cep:
                      print("campo vazaio tente novamente")
                   elif cep.isdigit():
                      cadastro["cep:"] = int(cep)
                      print("informação salva")
                      break
                while(True):
                   cidade = input("digite sua cidade:")
                   if not cidade:
                      print("campo vazio tente novamente")
                   elif cidade.replace("","").isalpha:
                      cadastro["cidade:"] = cidade
                      print("informação salva")
                      break
                while(True):
                   estado = input("digite seu estado:")
                   if not estado:
                      print("campo vazio tente novamente")
                   elif estado.replace("","").isalpha:
                      cadastro["estado:"] = estado
                      print("informação salva")
                      break
                while(True):
                   padraoemail = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
                   email = input("digite seu email:")
                   if not email:
                      print("campo vazio")
                   elif (re.match(padraoemail,email)):
                        cadastro["email:"] = email
                        print("email válido, cadastro finalizado!")
                        break
                   else:
                      print("email invalido")

       elif(option==2):
            while(True):
               deposito = int(input("digite o valor que deseja depositar:"))
               if not deposito:
                  print("campo vazio digite novamente")
               else:
                  saldos["saldoconta"]+=deposito
                  print(saldos)
                  print("valor depositado")
                  if deposito > 10000:
                     saldos["score"] += 1000
                     break

       elif(option==3):
            while(True):
             sacar = input("digite o valor que deseja sacar:")
             if not sacar:
                print("campo vazio, digite novamente")
             elif sacar.isdigit():
                int(sacar)
                if sacar <= saldos["saldoconta"]:
                   saldos["saldoconta"]-=sacar              
                print(f"valor retirado, saldo restante:{saldos['saldoconta']}")
             else:
                print("saldo insuficiente")
                break
         
       elif(option==4):
          print(f"seu saldo é de:{saldos['saldoconta']} e seu score é de: {saldos['score']}")

       elif(option==5):
          while(True):
            senhaeu = input("digite sua senha atual:")
            if not senhaeu:
               print("campo vazaio digite novamente")
            elif senhaeu == senha["senha_usuario"] and senhaeu.isdigit():
               novasenha = input("digite sua nova senha:")
               if not novasenha:
                  print("campo vazaio digite novamente")
               elif novasenha.isdigit():
                  senha["senha_usuario"] = int(novasenha)
                  print("senha alterada com sucesso")
                  break

    except Exception as e:
      print("ocorreu um erro",e)