import pickle 
import streamlit as st
import requests
import pandas as pd
import numpy as np
import os
import ast
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from nltk.stem import PorterStemmer

# Configuração da página
st.set_page_config(
    page_title="Movie Recommender | @gamarques",
    page_icon="🍿",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={
        'Get Help': 'https://github.com/Gamarques',
        'Report a bug': "https://github.com/Gamarques",
        'About': """
        # Movie Recommendation System 🎬
        
        **Desenvolvido por:** @gamarques
        
        **GitHub:** https://github.com/Gamarques
        
        Sistema de recomendação de filmes usando Machine Learning com algoritmo de Cosine Similarity.
        Base de dados: TMDB 5000 Movies Dataset.
        
        ⭐ Se gostou, deixe uma estrela no GitHub!
        """
    }
)

@st.cache_data
def create_recommendation_data():
    """Cria os dados de recomendação se os arquivos pkl não existirem"""
    
    # Verifica se os arquivos já existem
    if os.path.exists('artifacts/movie_list.pkl') and os.path.exists('artifacts/similarity.pkl'):
        return
    
    # Cria diretório artifacts se não existir
    os.makedirs('artifacts', exist_ok=True)
    
    # Carrega os dados
    movies = pd.read_csv('data/tmdb_5000_movies.csv')
    credits = pd.read_csv('data/tmdb_5000_credits.csv')
    
    # Merge dos dados
    movies2 = movies.merge(credits, on="title")
    movies2 = movies2[['movie_id','title','overview','genres','keywords','cast','crew']]
    movies2.dropna(inplace=True)
    
    # Funções de conversão
    def convert(text):
        l = []
        for i in ast.literal_eval(text):
            l.append(i['name'])
        return l
    
    def convert_cast(text):
        l = []
        counter = 0
        for i in ast.literal_eval(text):
            if counter < 3:
                l.append(i['name'])
            counter += 1
        return l
    
    def fetch_director(text):
        l = []
        for i in ast.literal_eval(text):
            if i['job'] == 'Director':
                l.append(i['name'])
                break
        return l
    
    def remove_space(word):
        l = []
        for i in word:
            l.append(i.replace(" ", ""))
        return l
    
    # Processamento dos dados
    movies2['genres'] = movies2['genres'].apply(convert)
    movies2['keywords'] = movies2['keywords'].apply(convert)
    movies2['cast'] = movies2['cast'].apply(convert_cast)
    movies2['crew'] = movies2['crew'].apply(fetch_director)
    movies2['overview'] = movies2['overview'].apply(lambda x:x.split())
    
    movies2['genres'] = movies2['genres'].apply(remove_space)
    movies2['cast'] = movies2['cast'].apply(remove_space)
    movies2['crew'] = movies2['crew'].apply(remove_space)
    movies2['keywords'] = movies2['keywords'].apply(remove_space)
    
    movies2['tags'] = movies2['overview'] + movies2['genres'] + movies2['keywords'] + movies2['cast'] + movies2['crew']
    
    new_df = movies2[['movie_id', 'title', 'tags']]
    new_df['tags'] = new_df['tags'].apply(lambda x: " ".join(x))
    new_df['tags'] = new_df['tags'].apply(lambda x:x.lower())
    
    # Stemming (opcional - pode ser removido para acelerar)
    try:
        import nltk
        nltk.download('punkt', quiet=True)
        ps = PorterStemmer()
        def stems(text):
            l = []
            for i in text.split():
                l.append(ps.stem(i))
            return " ".join(l)
        new_df['tags'] = new_df['tags'].apply(stems)
    except:
        pass  # Se NLTK não estiver disponível, pula o stemming
    
    # Vetorização
    cv = CountVectorizer(max_features=5000, stop_words='english')
    vector = cv.fit_transform(new_df['tags']).toarray()
    similarity = cosine_similarity(vector)
    
    # Salva os arquivos
    pickle.dump(new_df, open('artifacts/movie_list.pkl', 'wb'))
    pickle.dump(similarity, open('artifacts/similarity.pkl', 'wb'))

# Sidebar com informações
with st.sidebar:
    st.markdown("## 📊 Informações do Sistema")
    st.markdown("---")
    
    if os.path.exists('artifacts/movie_list.pkl'):
        st.success("✅ **Status:** Sistema carregado")
        st.markdown("🎬 **Base de dados:** TMDB 5000 Movies")
        st.markdown("🤖 **Algoritmo:** Cosine Similarity")
        st.markdown("🔢 **Features:** 5000 características")
    else:
        st.warning("⏳ **Status:** Carregando sistema...")
    
    st.markdown("---")
    st.markdown("### 🔧 Como funciona?")
    st.markdown("""
    1. **📝 Análise textual** do enredo, gênero e elenco
    2. **🔍 Vetorização** das características 
    3. **📊 Cálculo de similaridade** entre filmes
    4. **🎯 Recomendação** dos mais similares
    """)
    
    st.markdown("---")
    st.markdown("### 📈 Estatísticas")
    if os.path.exists('artifacts/movie_list.pkl'):
        try:
            temp_movies = pickle.load(open('artifacts/movie_list.pkl', 'rb'))
            st.metric("Total de Filmes", len(temp_movies))
            st.metric("Recomendações por busca", "5")
        except:
            pass
    
    st.markdown("---")
    st.markdown("### 👨‍💻 Desenvolvedor")
    st.markdown("**🎯 @gamarques@dev**")
    st.markdown("[![GitHub](https://img.shields.io/badge/GitHub-Gamarques-black?style=flat&logo=github)](https://github.com/Gamarques)")
    
    if st.button("⭐ Curtir no GitHub", key="github_button"):
        st.balloons()
        st.success("Obrigado pelo apoio! ⭐")
    
    st.markdown("---")
    st.markdown("*Desenvolvido com ❤️ e Python*")

def fetch_poster(movie_id):
    try:
        url = "https://api.themoviedb.org/3/movie/{}?api_key=7036a5d62c096f4eca7581c5dd19db4e&&language=en-US".format(movie_id)
        data = requests.get(url)
        data = data.json()
        poster_path = data['poster_path']
        full_path = "https://image.tmdb.org/t/p/original" + poster_path
        return full_path
    except:
        return "https://via.placeholder.com/500x750/cccccc/969696?text=Poster+Indisponível"

def recommend(movie):
    movie_row = movies[movies['title'] == movie]
    if len(movie_row) == 0:
        st.error("O filme selecionado não foi encontrado.")
        return [], []

    index = movie_row.index[0]
    distances = sorted(list(enumerate(similarity[index])), reverse=True, key=lambda x: x[1])
    recommended_movies_name = []
    recommended_movies_poster = []
    for i in distances[1:6]:
        movie_id = movies.iloc[i[0]].movie_id
        recommended_movies_poster.append(fetch_poster(movie_id))
        recommended_movies_name.append(movies.iloc[i[0]].title)
    return recommended_movies_name, recommended_movies_poster

# Header personalizado com informações do desenvolvedor
st.markdown("""
<div style='background: linear-gradient(90deg, #ff6b6b, #4ecdc4); padding: 20px; border-radius: 10px; margin-bottom: 20px;'>
    <div style='color: white; text-align: center;'>
        <h2>🍿 Sistema de Recomendação de Filmes</h2>
        <p><strong>Powered by Machine Learning & AI</strong></p>
        <p>Desenvolvido por <strong>@gamarques@dev</strong> | 
        <a href="https://github.com/Gamarques" style="color: #fff; text-decoration: none;">
        🔗 GitHub/Gamarques</a></p>
    </div>
</div>
""", unsafe_allow_html=True)

# Verifica se os dados já estão em cache ou precisam ser gerados
def check_data_exists():
    return os.path.exists('artifacts/movie_list.pkl') and os.path.exists('artifacts/similarity.pkl')

# Sistema de loading inteligente
if not check_data_exists():
    # Exibe mensagem de primeiro carregamento
    st.info("🎭 **Primeira execução detectada!**")
    
    # Container para as etapas de loading
    loading_container = st.container()
    
    with loading_container:
        st.markdown("### 🔄 Preparando seu sistema de recomendações...")
        
        # Barra de progresso
        progress_bar = st.progress(0)
        status_text = st.empty()
        
        # Etapas do carregamento
        status_text.text("📊 Carregando base de dados de filmes...")
        progress_bar.progress(10)
        
        status_text.text("🔍 Processando informações dos filmes...")
        progress_bar.progress(30)
        
        status_text.text("🎯 Extraindo características dos filmes...")
        progress_bar.progress(50)
        
        status_text.text("🧠 Treinando algoritmo de machine learning...")
        progress_bar.progress(70)
        
        status_text.text("📈 Calculando matriz de similaridade...")
        progress_bar.progress(90)
        
        # Chama a função de criação dos dados
        create_recommendation_data()
        
        progress_bar.progress(100)
        status_text.text("✅ Sistema pronto! Dados salvos em cache.")
        
        # Remove a barra de progresso após um momento
        import time
        time.sleep(1)
        loading_container.empty()
        
        # Mensagem de sucesso
        st.success("🎉 **Sistema carregado com sucesso!** Os próximos acessos serão muito mais rápidos.")
        st.balloons()

else:
    # Dados já existem, carregamento rápido
    st.info("⚡ Carregando dados do cache...")

# Carrega os dados (agora sempre existem)
movies = pickle.load(open('artifacts/movie_list.pkl', 'rb'))
similarity = pickle.load(open('artifacts/similarity.pkl', 'rb'))

# Limpa a mensagem de cache após carregar
if check_data_exists():
    st.success(f"✅ **{len(movies)} filmes** carregados e prontos para recomendação!")

# Interface principal
st.markdown("---")
st.markdown("### 🎯 Selecione um filme para receber recomendações")

# Cria duas colunas para uma interface mais limpa
col1, col2 = st.columns([3, 1])

with col1:
    movie_list = movies['title'].values
    selected_movie = st.selectbox(
        '🔍 Digite ou selecione um filme:',
        movie_list,
        help="Digite algumas letras do nome do filme para encontrá-lo mais rapidamente"
    )

with col2:
    st.markdown("") # Espaço em branco
    st.markdown("") # Espaço em branco  
    show_recommendations = st.button(
        '🎬 Mostrar Recomendações', 
        type="primary",
        key="show_rec_button"
    )

def get_movie_id(movie_name):
    movie_row = movies.loc[movies['title'] == movie_name]
    return movie_row.iloc[0]['movie_id']

if show_recommendations:
    st.markdown("---")
    st.markdown(f"### 🎯 Recomendações baseadas em: **{selected_movie}**")
    
    # Mostra loading enquanto busca recomendações
    with st.spinner('🎬 Buscando filmes similares...'):
        recommended_movie_names, recommended_movie_posters = recommend(selected_movie)
    
    if recommended_movie_names:  # Só exibe se encontrou recomendações
        st.markdown("#### 🍿 Filmes que você pode gostar:")
        
        # Cria 5 colunas para os filmes recomendados
        col1, col2, col3, col4, col5 = st.columns(5)
        
        columns = [col1, col2, col3, col4, col5]
        
        for i, (col, movie_name, poster_url) in enumerate(zip(columns, recommended_movie_names, recommended_movie_posters)):
            with col:
                try:
                    st.image(poster_url, caption=movie_name)
                    st.markdown(f"**{i+1}. {movie_name}**")
                except:
                    st.error(f"❌ Erro ao carregar poster")
                    st.markdown(f"**{i+1}. {movie_name}**")
        
        # Adiciona informações extras
        st.markdown("---")
        st.info("💡 **Dica:** As recomendações são baseadas em similaridade de gênero, elenco, diretor e palavras-chave!")
    else:
        st.error("😔 Não foi possível encontrar recomendações para este filme.")

# Footer com informações do desenvolvedor
st.markdown("---")
st.markdown("---")

# Cria três colunas para o footer
footer_col1, footer_col2, footer_col3 = st.columns([1, 2, 1])

with footer_col2:
    st.markdown("""
    <div style='text-align: center; padding: 20px;'>
        <h4>🎬 Movie Recommendation System</h4>
        <p><strong>Desenvolvido por:</strong> <code>gamarques@dev</code></p>
        <p>
            <a href="https://github.com/Gamarques" target="_blank">
                <img src="https://img.shields.io/badge/GitHub-Gamarques-181717?style=for-the-badge&logo=github" alt="GitHub">
            </a>
        </p>
        <p><em>Sistema de recomendação de filmes usando Machine Learning</em></p>
        <p>📊 Base de dados: TMDB 5000 Movies | 🤖 Algoritmo: Cosine Similarity</p>
        <hr>
        <p style='font-size: 12px; color: #666;'>
            ⭐ Se gostou do projeto, não esqueça de dar uma estrela no GitHub!<br>
            Desenvolvido com ❤️ usando Python, Streamlit e Scikit-learn
        </p>
    </div>
    """, unsafe_allow_html=True)
