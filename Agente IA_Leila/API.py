'''import requests
url = "https://viacep.com.br/ws/13473829/json/"
dados = requests.get(url)
endereço = dados.json()
print(endereço)

print(f"Voce mora na rua {endereço['logradouro']}")'''



'''import requests
url = "https://publica.cnpj.ws/cnpj/40432544000147" 
dados = requests.get(url)
resposta = dados.json()
print(resposta["razao_social"])'''


import requests
cep = input("digite seu cep")
url = f"https://viacep.com.br/ws/{cep}/json/"
dados = requests.get(url)
endereço = dados.json()
print(endereço)

print(f"Voce mora na rua {endereço['logradouro']}")