import streamlit as st


MENSAGEM = "Nenhum dado encontrado para a combinação de filtros escolhida. Ajuste os filtros e tente de novo."


def aviso_sem_dados():
    """Mostra um aviso e interrompe a execução da página."""
    st.warning(MENSAGEM)
    st.stop()
