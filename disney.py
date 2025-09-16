import streamlit as st
import requests
import random

def carregar_personagens(paginas=10):
    personagens = []
    for i in range(1, paginas + 1):
        url = f"https://api.disneyapi.dev/character?page={i}"
        resposta = requests.get(url)
        if resposta.status_code == 200:
            dados = resposta.json()
            personagens.extend(dados.get("data", []))
    return personagens

st.title("🍿 Descubra um filme aleatório da Disney 🎬")

st.markdown(
    "Clique no botão abaixo e receba a sugestão de um **filme aleatório** da Disney, "
    "junto com os personagens relacionados ✨"
)

if st.button("Sortear filme"):
    personagens = carregar_personagens(paginas=10)

    if personagens:
        todos_filmes = []
        for p in personagens:
            for f in p.get("films", []):
                if f not in todos_filmes:
                    todos_filmes.append(f)

        if todos_filmes:

            filme = random.choice(todos_filmes)
            st.markdown(f"## 🎥 Filme sorteado: **{filme}**")

            relacionados = [p for p in personagens if filme in p.get("films", [])]

            if relacionados:
                st.markdown(f"### 👥 Personagens relacionados ({len(relacionados)} encontrados):")

                tabela = "| Personagem |\n|---|\n"
                for p in relacionados:
                    tabela += f"| {p.get('name', 'Desconhecido')} |\n"
                st.markdown(tabela)

                cols = st.columns(3)
                for i, p in enumerate(relacionados):
                    nome = p.get("name", "Desconhecido")
                    imagem = p.get("imageUrl", None)
                    if imagem:
                        with cols[i % 3]:
                            st.image(imagem, caption=nome, width=200)
            else:
                st.markdown("❌ Nenhum personagem encontrado para este filme.")
        else:
            st.markdown("❌ Não foi possível encontrar filmes na API.")
    else:
        st.markdown("❌ Não foi possível carregar personagens da API.")

st.set_page_config(page_title="Filmes Disney", page_icon="🐭")