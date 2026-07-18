#IMPORTANTO OS FRAMEWORKS NECESSARIOS PARA O PROJETO
from agno.agent import Agent
from agno.models.openai import OpenAIChat
from dotenv import load_dotenv

#LER O .ENV
load_dotenv()


agente = Agent(
    model=OpenAIChat(id="gpt-4o-mini"),
    description="você é um programador em python",
    markdown=True
)

while True:
    pergunta =input("Digite sua pergunta")
    if pergunta.lower() =="sair":
        print("Encerrando agente")
        break 
    else:
        agente.print_response(pergunta)




