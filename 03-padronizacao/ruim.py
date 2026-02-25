import json,os
from datetime import datetime

def CadastrarUsuario(Nome,Email,Idade):
  d={}
  d['nome']=Nome
  d['email']=Email
  d['idade']=Idade
  d['cadastro']=str(datetime.now())
  if Idade<18:
   print("usuario menor de idade")
   return None
  if '@' not in Email:
   print("email invalido")
   return None
  return d

def salvarUsuario( usuario,arquivo ):
    DATA=[]
    if os.path.exists(arquivo):
     with open( arquivo,'r') as f:
      DATA=json.load(f)
    DATA.append(usuario)
    with open(arquivo,'w') as f:
        json.dump(DATA,f)
    print("Salvo!")

u=CadastrarUsuario("Ana","ana@email.com",25)
if u != None:
 salvarUsuario(u,"usuarios.json")
