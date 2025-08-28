import os
import random
def limpar_tela():
    if os.name=='nt':
        os.system('cls')

class Identificacao():
    def __init__(self,BI,NIF,TIPO):
        self.BI=BI
        self.NIF=NIF
        self.TIPO=TIPO
class Endereco():
    def __init__(self, rua, casa, municipio, provincia, pais):
        self.rua=rua
        self.casa=casa
        self.municipio=municipio
        self.provincia=provincia
        self.pais=pais
class Contacto():
    def __init__(self,id, nome, telefone,email,codigo_postal,endereco,identificacao):
        self.id=id
        self.nome=nome
        self.telefone=telefone
        self.email=email
        self.codigo_postal=codigo_postal
        self.endereco=endereco
        self.identificacao=identificacao
class Agenda():
    def __init__(self):
        self.contacto=[]
    def Adicionar(self,contacto):
       self.contacto.append(contacto)
    def Editar(self,ide,novo_contacto):
      for i,contacto in enumerate(self.contacto):
         if ide==contacto.id:
            self.contacto[i]=novo_contacto
         else:
             print("Não é possível editar, o seu ID está incorreto.")
    def remover(self,id):
         for contacto in self.contacto:
             if id==contacto.id:
                 self.contacto.remove(contacto)  
                 print("Contacto removido com sucesso") 
             else:
              print("Não é possível remover, o seu ID está incorreto.")                  
    def listar(self):
      if self.contacto:
          for c in self.contacto:    
            if c.identificacao.TIPO==1:
                print("======= CONTACTOS ==========")
                print(f"ID: {c.id}")
                print(f"Nome: {c.nome}")
                print(f"Telefone: {c.telefone}")
                print(f"Email: {c.email}")
                print(f"Codigo_Postal {c.codigo_postal}")
                print(f"BI {c.identificacao.BI}")
                print(f"Rua: {c.endereco.rua}")
                print(f"Casa: {c.endereco.casa}")
                print(f"Município: {c.endereco.municipio}")
                print(f"Provincia: {c.endereco.provincia}")
                print(f"Pais: {c.endereco.pais}")
                print("======= Fim ==========")
            elif c.identificacao.TIPO==2:
                print("======= CONTACTOS ==========")
                print(f"ID: {c.id}")
                print(f"Nome: {c.nome}")
                print(f"Telefone: {c.telefone}")
                print(f"Email: {c.email}")
                print(f"Codigo_Postal {c.codigo_postal}")
                print(f"NIF {c.identificacao.NIF}")
                print(f"Rua: {c.endereco.rua}")
                print(f"Casa: {c.endereco.casa}")
                print(f"Município: {c.endereco.municipio}")
                print(f"Provincia: {c.endereco.provincia}")
                print(f"Pais: {c.endereco.pais}")
                print("======= Fim ==========")
      else:
          print("Nenhum dado encontrado")
    def Pesquisar_contacto_nome(self, nome):
       for contacto in self.contacto:
        if contacto.nome==nome:
            if contacto.identificacao.TIPO==1:
                print("======= CONTACTOS ==========")
                print(f"Nome: {contacto.nome}")
                print(f"Telefone: {contacto.telefone}")
                print(f"Email: {contacto.email}")
                print(f"BI: {contacto.identificacao.BI}")
                print(f"Codigo_Postal {contacto.codigo_postal}")
                print(f"Rua: {contacto.endereco.rua}")
                print(f"Casa: {contacto.endereco.casa}")
                print(f"Município: {contacto.endereco.municipio}")
                print(f"Provincia: {contacto.endereco.provincia}")
                print(f"Pais: {contacto.endereco.pais}")
                print("======= Fim ==========")
            elif contacto.identificacao.TIPO==2:
                print("======= CONTACTOS ==========")
                print(f"Nome: {contacto.nome}")
                print(f"Telefone: {contacto.telefone}")
                print(f"Email: {contacto.email}")
                print(f"NIF: {contacto.identificacao.NIF}")
                print(f"Codigo_Postal {contacto.codigo_postal}")
                print(f"Rua: {contacto.endereco.rua}")
                print(f"Casa: {contacto.endereco.casa}")
                print(f"Município: {contacto.endereco.municipio}")
                print(f"Provincia: {contacto.endereco.provincia}")
                print(f"Pais: {contacto.endereco.pais}")
                print("======= Fim ==========")

    def Pesquisar_contacto_numero(self, telefone):
       for contacto in self.contacto:
        if contacto.telefone==telefone:
            if contacto.identificacao.TIPO==1:
                print("======= CONTACTOS ==========")
                print(f"Nome: {contacto.nome}")
                print(f"Telefone: {contacto.telefone}")
                print(f"Email: {contacto.email}")
                print(f"BI: {contacto.identificacao.BI}")
                print(f"Codigo_Postal {contacto.codigo_postal}")
                print(f"Rua: {contacto.endereco.rua}")
                print(f"Casa: {contacto.endereco.casa}")
                print(f"Município: {contacto.endereco.municipio}")
                print(f"Provincia: {contacto.endereco.provincia}")
                print(f"Pais: {contacto.endereco.pais}")
                print("======= Fim ==========")
            elif contacto.identificacao.TIPO==2:
                print("======= CONTACTOS ==========")
                print(f"Nome: {contacto.nome}")
                print(f"Telefone: {contacto.telefone}")
                print(f"Email: {contacto.email}")
                print(f"NIF: {contacto.identificacao.NIF}")
                print(f"Codigo_Postal {contacto.codigo_postal}")
                print(f"Rua: {contacto.endereco.rua}")
                print(f"Casa: {contacto.endereco.casa}")
                print(f"Município: {contacto.endereco.municipio}")
                print(f"Provincia: {contacto.endereco.provincia}")
                print(f"Pais: {contacto.endereco.pais}")
                print("======= Fim ==========")
                    
agenda=Agenda()
def menu_principal():
    while True:
        print("=========== MENU PRINCIPAL ===============")
        print("1- Adicionar Contacto")
        print("2- Editar Contacto")
        print("3- Remover Contacto")
        print("4- Listar Contacto")
        print("5- Pesquisar Contacto por nome")
        print("6- Pesquisar Contacto por número telemóvel")
        print("7- Sair")
        escolha=int(input("Esolhe uma das opções: "))
        match escolha:
            case 1:
                Adicionar_Contacto()
            case 2:
                editar_Contacto()
            case 3:
                remover_Contacto()
            case 4:
                listar_Contacto()
            case 5:
                Pesquisar_contacto_nome()
            case 6:
                Pesquisar_contacto_numero()
            case 7:
                break
        tela=input("Pretendes limpar a tela? [S/N]")
        if tela.lower()=="s":
          limpar_tela()

def Adicionar_Contacto():
    id=random.randint(20,200000)
    nome=input("Digite o seu nome: ")
    while True:
        telefone=int(input("Digite o número do telemóvel: "))
        telefone_existe = False
        for contato in agenda.contacto:
            if contato.telefone == telefone:
                telefone_existe = True
                break
                
        if telefone_existe:
            print("Este número de telefone já está cadastrado. Por favor, use outro número.")
            a=input("Pretendes sair [S/N]")
            if a.lower()=="s":
                break
            
        else:
            email=input("Digite o seu email")
            codigo_postal=input("Digite o seu codigo postal: ")
            rua=input("Digite a sua rua")
            casa=(input("Digite o número de casa: "))
            municipio=input("Digite o seu município: ")
            provincia=input("Digite a sua provincia: ")
            pais=input("Digite o seu país: ")
            print("1-Física")
            print("2-Jurídica")
            pessoa=int(input("Que tipo de pessoa és?"))
            match pessoa:
                case 1:
                    TIPO=int(1)
                    BI=input("Digite o numero do seu bilhete de identidade: ")
                    identificacao=Identificacao(BI,0,TIPO)
                    endereco=Endereco(rua,casa,municipio,provincia,pais)
                    contacto=Contacto(id,nome,telefone,email,codigo_postal,endereco,identificacao)
                    agenda.Adicionar(contacto)
                    break
                case 2:
                    TIPO=int(2)
                    NIF=input("Digite o numero do seu nif: ")
                    identificacao=Identificacao(0,NIF,TIPO)
                    endereco=Endereco(rua,casa,municipio,provincia,pais)
                    contacto=Contacto(id,nome,telefone,email,codigo_postal,endereco,identificacao)
                    agenda.Adicionar(contacto)
                    break

def listar_Contacto():
    agenda.listar()
def editar_Contacto():    
    while True:
        ide=int(input("Digite o seu ID: "))
        id=ide
        id_existe = False
        for contato in agenda.contacto:
            if contato.id == id:
                id_existe = True
                break
                
        if id_existe:
            nome=input("Digite o seu nome: ")
            telefone=int(input("Digite o número do telemóvel: "))
            email=input("Digite o seu email")
            codigo_postal=input("Digite o seu codigo postal: ")
            rua=input("Digite a sua rua")
            casa=int(input("Digite o número de casa: "))
            municipio=input("Digite o seu município: ")
            provincia=input("Digite a sua provincia: ")
            pais=input("Digite o seu país: ")
            print("1-Física")
            print("2-Jurídica")
            pessoa=int(input("Que tipo de pessoa és?"))
            match pessoa:
                case 1:
                    TIPO=int(1)
                    BI=input("Digite o numero do seu bilhete de identidade: ")
                    dentificacao=Identificacao(BI,0,TIPO)
                    endereco=Endereco(rua,casa,municipio,provincia,pais)
                    novo_contacto=Contacto(id,nome,telefone,email,codigo_postal,endereco,identificacao=identificacao)
                    agenda.Editar(id,novo_contacto)  
                    break
                    
                case 2:
                    TIPO=int(2)
                    NIF=input("Digite o numero do seu nif: ")
                    identificacao=Identificacao(0,NIF,TIPO)
                    endereco=Endereco(rua,casa,municipio,provincia,pais)
                    novo_contacto=Contacto(id,nome,telefone,email,codigo_postal,endereco,identificacao=identificacao)
                    agenda.Editar(id,novo_contacto)   
                    break  
           
        else:
             print("Este ID não existe.")
             resp=input("Voltar ao menu principal [S/N]")
             if resp.lower()=="s":
                break
      
def remover_Contacto():
    id=int(input("Digite o seu ID: "))
    agenda.remover(id)
def Pesquisar_contacto_nome():
    nome=input("Digite o seu nome: ")
    nome_existe = False
    for contato in agenda.contacto:
            if contato.nome == nome:
                nome_existe = True            
    if nome_existe:
            agenda.Pesquisar_contacto_numero(nome)
    else:
            print("Nenhum dado encontrado")
    agenda.Pesquisar_contacto_nome(nome)
def Pesquisar_contacto_numero():
        telefone=int(input("Digite o múmero do telefone: "))
        telefone_existe = False
        for contato in agenda.contacto:
            if contato.telefone == telefone:
                telefone_existe = True
                break
                
        if telefone_existe:
            agenda.Pesquisar_contacto_numero(telefone)
        else:
            print("Nenhum dado encontrado")
      
menu_principal()