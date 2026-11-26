import os
import pickle
import pandas as pd
import streamlit as st


st.title('Movie Recommender System')


BASE_DIR = os.path.dirname(os.path.abspath(__file__))


movies_dict_path = os.path.join(BASE_DIR, 'movie_dict.pkl')
similarity_path = os.path.join(BASE_DIR, 'similarity.pkl')

movies_dict = pickle.load(open(movies_dict_path, 'rb'))
movies = pd.DataFrame(movies_dict)

similarity = pickle.load(open(similarity_path, 'rb'))



def recommend(movie):
    movie_index = movies[movies['title'] == movie].index[0]
    distances = similarity[movie_index]
    movies_list = sorted(
        list(enumerate(distances)), reverse=True, key=lambda x: x[1]
    )[1:6]

    recommended_movies = []
    for i in movies_list:
        movie_id = i[0]
        recommended_movies.append(movies.iloc[i[0]].title)

    return recommended_movies


selected_movie_name = st.selectbox(
    'Select a movie to get recommendations:', movies['title'].values
)

if st.button('Recommend'):
    recommendations = recommend(selected_movie_name)
    st.subheader('Recommended Movies:')
    for movie in recommendations:
        st.write(movie)