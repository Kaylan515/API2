import streamlit as st
import requests
import random

url = "https://api.disneyapi.dev/character"

st.title("Bom dia! Como você está se sentindo no momento? ")

n1 = st.radio(
    "Numa escala de 1-10, como está seu humor?",
    [
        "1/10: Você está triste 😢",
        "3/10: Desanimado 🙁",
        "5/10: Nada de mais 😐",
        "7/10: Você está pra cima 😀",
        "10/10: INABALÁVEL 🤩"
    ]
)

if st.button("Mostrar personagem da Disney"):
    resposta = requests.get(url)
n1 = st.radio
("seu humoor é igual desse personagem",)
if resposta.status_code == 200:
        dados = resposta.json()
        personagens = dados.get("data", [])

        if personagens:
            personagem = random.choice(personagens)

            nome = personagem.get("name", "Nome desconhecido")
            filmes = personagem.get("films", [])
            tvshows = personagem.get("tvShows", [])
            imagem = personagem.get("imageUrl", None)

            st.markdown(f"### 🎬 Personagem: {nome}")

            if imagem:
                st.image(imagem)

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