from openai import OpenAI

# ==============================
# CONFIGURAÇÃO DA API
# ==============================

client = OpenAI()

# ==============================
# DADOS DOS USUÁRIOS (FICTÍCIOS)
# ==============================

usuarios = [
    {
        "nome": "Ana Silva",
        "email": "ana.silva@emailteste.com",
        "peso_atual": 72.5,
        "altura": 1.65,
        "peso_objetivo": 62.0,
        "duracao_dieta_meses": 3
    },
    {
        "nome": "Carlos Pereira",
        "email": "carlos.pereira@emailteste.com",
        "peso_atual": 88.0,
        "altura": 1.78,
        "peso_objetivo": 75.0,
        "duracao_dieta_meses": 6
    },
    {
        "nome": "Mariana Souza",
        "email": "mariana.souza@emailteste.com",
        "peso_atual": 65.0,
        "altura": 1.62,
        "peso_objetivo": 58.0,
        "duracao_dieta_meses": 9
    },
    {
        "nome": "João Oliveira",
        "email": "joao.oliveira@emailteste.com",
        "peso_atual": 95.0,
        "altura": 1.80,
        "peso_objetivo": 82.0,
        "duracao_dieta_meses": 12
    }
]

# ==============================
# FUNÇÕES DE CÁLCULO
# ==============================

def calcular_imc(peso, altura):
    return round(peso / (altura ** 2), 2)


def calcular_perda_mensal(peso_atual, peso_objetivo, meses):
    return round((peso_atual - peso_objetivo) / meses, 2)

# ==============================
# PROMPT
# ==============================

def criar_prompt_receita(usuario):
    imc = calcular_imc(usuario["peso_atual"], usuario["altura"])
    perda_mensal = calcular_perda_mensal(
        usuario["peso_atual"],
        usuario["peso_objetivo"],
        usuario["duracao_dieta_meses"]
    )

    return f"""
Crie uma receita simples, saudável e fácil de preparar.

Dados da pessoa:
- Peso atual: {usuario['peso_atual']} kg
- Altura: {usuario['altura']} m
- IMC: {imc}
- Peso objetivo: {usuario['peso_objetivo']} kg
- Duração do projeto: {usuario['duracao_dieta_meses']} meses
- Meta de perda mensal: {perda_mensal} kg

A receita deve ser adequada para um plano de emagrecimento,
com ingredientes simples, preparo rápido e baixo custo.
"""

# ==============================
# CHATGPT
# ==============================

def gerar_receita_chatgpt(prompt):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "system",
                "content": "Você é um nutricionista que cria receitas simples, saudáveis e práticas."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.7
    )
    return response.choices[0].message.content

# ==============================
# FLUXO PRINCIPAL
# ==============================

def main():
    # TESTE COM APENAS UM USUÁRIO (RECOMENDADO)
    usuario = usuarios[0]

    prompt = criar_prompt_receita(usuario)
    receita = gerar_receita_chatgpt(prompt)

    print("===================================")
    print("Receita para:", usuario["nome"])
    print(receita)


if __name__ == "__main__":
    main()
