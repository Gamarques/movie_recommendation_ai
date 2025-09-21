# 🎬 Movie Recommendation System

[![Python](https://img.shields.io/badge/Python-3.8+-blue?style=for-the-badge&logo=python)](https://python.org)
[![Streamlit](https://img.shields.io/badge/Streamlit-red?style=for-the-badge&logo=streamlit)](https://streamlit.io)
[![Machine Learning](https://img.shields.io/badge/Machine%20Learning-Scikit--learn-orange?style=for-the-badge)](https://scikit-learn.org)

> Sistema inteligente de recomendação de filmes usando Machine Learning e algoritmo de Cosine Similarity

## 📱 Demo ao Vivo

🚀 **[Acesse o App](link-do-streamlit-cloud-aqui)** 

## 🎯 Sobre o Projeto

Este é um sistema de recomendação de filmes desenvolvido com **Python** e **Machine Learning** que utiliza o algoritmo de **Cosine Similarity** para encontrar filmes similares baseado em:

- 📝 **Enredo** do filme
- 🎭 **Gênero** 
- 👥 **Elenco principal**
- 🎬 **Diretor**
- 🏷️ **Palavras-chave**

## ✨ Funcionalidades

- 🔍 **Busca inteligente** de filmes
- 🎯 **5 recomendações personalizadas** por filme
- 🖼️ **Posters dinâmicos** via API do TMDB
- ⚡ **Cache inteligente** para performance
- 📱 **Interface responsiva** e moderna
- 🔄 **Geração automática** dos dados de ML

## 🚀 Como Usar

### Localmente

1. **Clone o repositório:**
```bash
git clone https://github.com/Gamarques/Movie-recomendation-system-clean
cd Movie-recomendation-system-clean
```

2. **Instale as dependências:**
```bash
pip install -r requirements.txt
```

3. **Execute o app:**
```bash
streamlit run app.py
```

4. **Acesse:** `http://localhost:8501`

### Streamlit Cloud

1. Faça o deploy diretamente no [Streamlit Cloud](https://streamlit.io/cloud)
2. O sistema irá automaticamente gerar os dados de ML na primeira execução
3. Execuções subsequentes serão muito mais rápidas devido ao cache

## 🛠️ Tecnologias Utilizadas

- **Python 3.8+** - Linguagem principal
- **Streamlit** - Framework web interativo  
- **Pandas** - Manipulação de dados
- **Scikit-learn** - Machine Learning
- **NLTK** - Processamento de linguagem natural
- **Requests** - API calls para posters
- **NumPy** - Computação numérica

## 📊 Base de Dados

- **Dataset:** TMDB 5000 Movies
- **Filmes:** ~4,800 títulos
- **Features:** 5,000 características vetorizadas
- **Fonte:** [Kaggle - TMDB 5000 Movie Dataset](https://www.kaggle.com/tmdb/tmdb-movie-metadata)

## 🧠 Como Funciona o Algoritmo

1. **📊 Pré-processamento:** Limpeza e estruturação dos dados
2. **🔤 Vetorização:** Conversão de texto para vetores numéricos (CountVectorizer)
3. **📐 Similaridade:** Cálculo de Cosine Similarity entre filmes
4. **🎯 Recomendação:** Seleção dos 5 filmes mais similares
5. **🖼️ Enriquecimento:** Busca de posters via API TMDB

## 📈 Performance

- ⚡ **Primeira execução:** ~30-60 segundos (geração do modelo)
- 🚀 **Execuções seguintes:** <3 segundos (dados em cache)
- 💾 **Uso de memória:** ~200MB
- 🎯 **Precisão:** Alta similaridade contextual

## 🤝 Contribuindo

1. Faça um **fork** do projeto
2. Crie uma **branch** para sua feature (`git checkout -b feature/AmazingFeature`)
3. **Commit** suas mudanças (`git commit -m 'Add some AmazingFeature'`)
4. **Push** para a branch (`git push origin feature/AmazingFeature`)
5. Abra um **Pull Request**

## 📝 Licença

Este projeto está sob a licença MIT. Veja o arquivo [LICENSE](LICENSE) para mais detalhes.

## 👨‍💻 Desenvolvedor

**Gabriel Marques** - *@gamarques@dev*

[![GitHub](https://img.shields.io/badge/GitHub-Gamarques-black?style=flat&logo=github)](https://github.com/Gamarques)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-blue?style=flat&logo=linkedin)](https://linkedin.com/in/seu-linkedin)

---

⭐ **Se este projeto te ajudou, deixe uma estrela!** ⭐

*Desenvolvido com ❤️ e muito ☕*