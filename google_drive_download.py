import pickle 
import streamlit as st
import requests
import os
import gdown

def download_models():
    """Baixa os modelos do Google Drive se não existirem localmente"""
    
    # Cria diretório se não existir
    os.makedirs('artifacts', exist_ok=True)
    
    # URLs do Google Drive (você precisa substituir pelos seus IDs)
    movie_list_url = "https://drive.google.com/uc?id=SEU_ID_DO_MOVIE_LIST"
    similarity_url = "https://drive.google.com/uc?id=SEU_ID_DO_SIMILARITY"
    
    # Baixa os arquivos se não existirem
    if not os.path.exists('artifacts/movie_list.pkl'):
        st.info("Baixando dados dos filmes...")
        gdown.download(movie_list_url, 'artifacts/movie_list.pkl', quiet=False)
    
    if not os.path.exists('artifacts/similarity.pkl'):
        st.info("Baixando matriz de similaridade...")
        gdown.download(similarity_url, 'artifacts/similarity.pkl', quiet=False)

# Use essa função antes de carregar os pickle files
# download_models()
