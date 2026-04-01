import streamlit as st
from deep_translator import GoogleTranslator

# Configuração da página
st.set_page_config(page_title="Tradutor de Arquivos", layout="centered")

st.title("🌐 Tradutor Simples")
st.markdown("Traduza só textos, já que o PDF é quebrado.")

# Opções de Idioma
idioma_destino = st.selectbox(
    "Traduzir para:",
    ["Portuguese", "English", "Spanish", "French", "German"],
)

codigos = {
    "Portuguese": "pt",
    "English": "en",
    "Spanish": "es",
    "French": "fr",
    "German": "de",
}

# Entrada de texto ou arquivo
texto_usuario = st.text_area(
    "Cole seu texto aqui ou use o campo abaixo para arquivos:",
    height=150,
)
arquivo_upload = st.file_uploader(
    "Ou envie um arquivo (TXT) — PDF ainda não suportado",
    type=["txt"],
)

if st.button("Traduzir Agora"):
    texto_para_traduzir = ""

    if arquivo_upload is not None:
        if arquivo_upload.type == "text/plain":
            texto_para_traduzir = arquivo_upload.read().decode(
                "utf-8", errors="ignore"
            )
        else:
            st.warning("No momento, só estou tratando arquivos TXT diretamente.")
    else:
        texto_para_traduzir = texto_usuario

    if texto_para_traduzir.strip():
        with st.spinner("Traduzindo..."):
            try:
                tradutor = GoogleTranslator(
                    source="auto",
                    target=codigos[idioma_destino],
                )
                resultado_texto = tradutor.translate(texto_para_traduzir)

                st.subheader("Tradução Concluída:")
                st.write(resultado_texto)

                st.download_button(
                    "Baixar Tradução",
                    resultado_texto,
                    file_name="traducao.txt",
                )
            except Exception as e:
                st.error(f"Erro na tradução: {e}")
    else:
        st.error("Por favor, insira um texto ou arquivo.")