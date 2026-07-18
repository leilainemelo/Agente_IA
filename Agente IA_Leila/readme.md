markdown
# 🤖 Projeto Agente Python com OpenAI

Este projeto implementa um **agente interativo em Python** utilizando o framework **Agno**, o modelo **OpenAI GPT-4o-mini** e variáveis de ambiente configuradas via **dotenv**.

---

## 📦 Dependências

Antes de rodar o projeto, certifique-se de instalar os frameworks necessários:

```bash
pip install agno openai python-dotenv
⚙️ Estrutura do Código
1. Importação dos frameworks
python
from agno.agent import Agent
from agno.models.openai import OpenAIChat
from dotenv import load_dotenv
Agent: Classe principal para criar o agente.

OpenAIChat: Modelo de linguagem da OpenAI.

load_dotenv: Carrega variáveis do arquivo .env.

2. Carregar variáveis de ambiente
python
load_dotenv()
Permite configurar chaves de API e outras variáveis sensíveis no arquivo .env.

3. Configuração do agente
python
agente = Agent(
    model=OpenAIChat(id="gpt-4o-mini"),
    description="você é um programador em python",
    markdown=True
)
Define o modelo GPT-4o-mini.

Adiciona uma descrição para o agente.

Ativa suporte a Markdown para respostas formatadas.

4. Loop interativo
python
while True:
    pergunta = input("Digite sua pergunta: ")
    if pergunta.lower() == "sair":
        print("Encerrando agente")
        break
    else:
        agente.print_response(pergunta)
O programa roda em loop infinito.

O usuário digita perguntas.

Se digitar "sair", o programa encerra.

Caso contrário, o agente responde usando o modelo configurado.

🚀 Como Executar
Crie um arquivo .env na raiz do projeto com sua chave da OpenAI:

Código
OPENAI_API_KEY=your_api_key_here
Execute o script:

bash
python main.py
Digite suas perguntas diretamente no terminal.

Para encerrar, digite:

Código
sair
📝 Exemplo de Uso
bash
Digite sua pergunta: Como criar uma função em Python?
# O agente responde com código e explicação.

Digite sua pergunta: sair
Encerrando agente
📖 Observações
O agente foi configurado para atuar como programador Python.

As respostas podem incluir código formatado em Markdown.

É necessário ter uma chave válida da OpenAI no .env.

