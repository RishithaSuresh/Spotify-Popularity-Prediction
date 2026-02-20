import streamlit as st
import pickle
import numpy as np

# Load model
model = pickle.load(open("spotify_model.pkl", "rb"))

st.set_page_config(page_title="Spotify Popularity Predictor", layout="wide")

st.markdown("""
    <h1 style='text-align: center; color: #1DB954;'>
    🎵 Spotify Popularity Prediction App
    </h1>
    <p style='text-align: center;'>
    Adjust the audio features below to estimate song popularity.
    </p>
""", unsafe_allow_html=True)

st.divider()

# Create 2 column layout
col1, col2 = st.columns(2)

with col1:
    duration_ms = st.number_input("Duration (ms)", 0)
    explicit = st.selectbox("Explicit (0 = No, 1 = Yes)", [0, 1])
    danceability = st.slider("Danceability", 0.0, 1.0, 0.5)
    energy = st.slider("Energy", 0.0, 1.0, 0.5)
    key = st.slider("Key", 0, 11, 5)
    loudness = st.slider("Loudness", -60.0, 10.0, -10.0)
    mode = st.selectbox("Mode (0 = Minor, 1 = Major)", [0, 1])

with col2:
    speechiness = st.slider("Speechiness", 0.0, 1.0, 0.5)
    acousticness = st.slider("Acousticness", 0.0, 1.0, 0.5)
    instrumentalness = st.slider("Instrumentalness", 0.0, 1.0, 0.0)
    liveness = st.slider("Liveness", 0.0, 1.0, 0.5)
    valence = st.slider("Valence", 0.0, 1.0, 0.5)
    tempo = st.slider("Tempo", 0.0, 250.0, 120.0)
    time_signature = st.slider("Time Signature", 0, 5, 4)

st.divider()

if st.button("🎯 Predict Popularity", use_container_width=True):

    features = np.array([[duration_ms, explicit, danceability,
                          energy, key, loudness, mode,
                          speechiness, acousticness,
                          instrumentalness, liveness,
                          valence, tempo, time_signature]])

    prediction = model.predict(features)[0]

    st.markdown("## 🎶 Prediction Result")

    # Popularity Progress Bar
    popularity_score = max(0, min(100, prediction))
    st.progress(int(popularity_score))

    st.markdown(f"""
        <div style="
            background-color:#1DB954;
            padding:20px;
            border-radius:10px;
            text-align:center;
            color:white;
            font-size:24px;">
            Predicted Popularity Score: {popularity_score:.2f}
        </div>
    """, unsafe_allow_html=True)

    if popularity_score > 70:
        st.success("🔥 This track has high hit potential!")
    elif popularity_score > 40:
        st.info("🎧 Moderate popularity expected.")
    else:
        st.warning("🎵 Might remain a niche track.")