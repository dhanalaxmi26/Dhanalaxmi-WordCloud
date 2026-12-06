import streamlit as st
from wordcloud import WordCloud
import matplotlib.pyplot as plt

st.title("WordCloud Creators - Word Cloud Maker")
st.write("Team: Dhanalaxmi, Dharani, Bhuvaneshwari, Dhiwahar, Dharani Dharan")

text = st.text_area("Inga unga text-a type pannunga:")

if st.button("Create Word Cloud"):
    if text:
        wordcloud = WordCloud(width=800, height=400, background_color='white').generate(text)
        fig, ax = plt.subplots()
        ax.imshow(wordcloud, interpolation='bilinear')
        ax.axis("off")
        st.pyplot(fig)
    else:
        st.warning("Please enter some text!")
