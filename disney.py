import streamlit as st
import requests
import random

# URL da API
url = "https://api.disneyapi.dev/character"

st.title("✨ Descubra qual personagem da Disney combina com você hoje ✨")

# Escolha de energia/aventura
n1 = st.radio(
    "Qual é o seu nível de energia para hoje?",
    [
        "1/10: Só quero descansar 😴",
        "3/10: Bem tranquilo 🌙",
        "5/10: Normal, nada demais 😐",
        "7/10: Cheio de energia ⚡",
        "10/10: Pronto para a aventura épica 🚀"
    ]
)

# Dicionário de legendas baseado na energia
legendas = {
    "1/10: Só quero descansar 😴": "Até os personagens da Disney sabem a hora de relaxar. Recarregue suas energias! 🌙",
    "3/10: Bem tranquilo 🌙": "Um dia calmo também pode ser mágico ✨",
    "5/10: Normal, nada demais 😐": "Às vezes, a magia está justamente na simplicidade 🎭",
    "7/10: Cheio de energia ⚡": "Com essa disposição, qualquer aventura vira diversão 🎢",
    "10/10: Pronto para a aventura épica 🚀": "Você está no nível Disney de empolgação! Prepare-se para algo grandioso 🌟"
}

# Botão para buscar personagem aleatório
if st.button("Mostrar personagem da Disney"):
    resposta = requests.get(url)

    if resposta.status_code == 200:
        dados = resposta.json()
        personagens = dados.get("data", [])

        if personagens:
            # Escolhe um personagem aleatório
            personagem = random.choice(personagens)

            # Informações do personagem
            nome = personagem.get("name", "Nome desconhecido")
            filmes = personagem.get("films", [])
            tvshows = personagem.get("tvShows", [])
            imagem = personagem.get("imageUrl", None)

            # Mostra o nome
            st.markdown(f"### 🎬 Personagem: {nome}")

            # Mostra a imagem com legenda
            if imagem:
                st.image(imagem, caption=f"{nome} — {legendas[n1]}")

            # Mostra filmes e séries usando markdown
            st.markdown("**Filmes:**")
            if filmes:
                for f in filmes:
                    st.markdown(f"- {f}")
            else:
                st.markdown("- Não disponível")

            st.markdown("**Séries de TV:**")
            if tvshows:
                for t in tvshows:
                    st.markdown(f"- {t}")
            else:
                st.markdown("- Não disponível")

        else:
            st.markdown("Não foi possível encontrar personagens na API.")
    else:
        st.markdown("Não foi possível acessar a API da Disney.")
