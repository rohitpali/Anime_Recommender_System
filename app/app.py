import streamlit as st
from pipeline.pipeline import AnimeRecommendationPipeline
from dotenv import load_dotenv
import os, base64, time

st.set_page_config(page_title="Anime Recommender", layout="wide")

load_dotenv()

def stream_data(text):
    for word in text.split(" "):
        yield word + " "
        time.sleep(0.02)

# Function to convert image to base64
def load_image_as_base64(image_file):
    with open(image_file, "rb") as f:
        data = f.read()
    return base64.b64encode(data).decode()

# Set dark background with overlay
def add_bg_from_local(image_file):
    b64 = load_image_as_base64(image_file)
    st.markdown(
         f"""
         <style>
         .stApp {{
             background: 
                 linear-gradient(rgba(0,0,0,0.6), rgba(0,0,0,0.6)),
                 url("data:image/jpeg;base64,{b64}");
             background-size: cover;
             background-repeat: no-repeat;
             background-attachment: fixed;
             color: white;
         }}

         /* ✅ Top Header and Toolbar area black */
         [data-testid="stHeader"], [data-testid="stToolbar"] {{
             background: black !important;
         }}

         h1, h2, h3, h4, h5, h6, p, label, .stTextInput label, .stMarkdown {{
             color: white !important;
         }}

         /* ✅ Glassmorphism Input Box */
         .stTextInput > div > div > input {{
             background: rgba(255, 255, 255, 0.15) !important;
             color: black !important;
             border: none !important;
             border-radius: 12px !important;
             padding: 12px !important;
             backdrop-filter: blur(12px) !important;
             -webkit-backdrop-filter: blur(12px) !important;
             box-shadow: 0 4px 20px rgba(0,0,0,0.3) !important;
         }}
         .stTextInput > div > div > input:focus {{
             outline: none !important;
             border: 1px solid rgba(255,255,255,0.4) !important;
         }}

         /* ✅ Glassmorphism Button (for Streamlit buttons) */
         .stButton > button {{
             background: rgba(255, 255, 255, 0.15) !important;
             color: white !important;
             padding: 12px 25px;
             border: none !important;
             border-radius: 12px !important;
             font-size: 16px !important;
             font-weight: 600 !important;
             cursor: pointer !important;
             backdrop-filter: blur(12px) !important;
             -webkit-backdrop-filter: blur(12px) !important;
             box-shadow: 0 4px 20px rgba(0,0,0,0.3) !important;
             transition: all 0.3s ease !important;
         }}
         .stButton > button:hover {{
             background: rgba(255, 255, 255, 0.25) !important;
             transform: scale(1.05) !important;
             box-shadow: 0 6px 25px rgba(0,0,0,0.4) !important;
         }}

         /* ✅ Glassmorphism Website Link Button */
         .glass-link-btn, 
         .glass-link-btn:link, 
         .glass-link-btn:visited {{
             background: rgba(255, 255, 255, 0.15);
             color: white !important;
             padding: 12px 25px;
             border: none;
             border-radius: 12px;
             font-size: 16px;
             font-weight: 600;
             cursor: pointer;
             text-decoration: none !important;
             display: inline-block;
             backdrop-filter: blur(12px);
             -webkit-backdrop-filter: blur(12px);
             box-shadow: 0 4px 20px rgba(0,0,0,0.3);
             transition: all 0.3s ease;
         }}
         .glass-link-btn:hover {{
             background: rgba(255, 255, 255, 0.25);
             transform: scale(1.05);
             box-shadow: 0 6px 25px rgba(0,0,0,0.4);
             color: white !important;
         }}

         /* ✅ Glassmorphism Chatbot styling */
         .chatbox {{
             position: fixed;
             bottom: 20px;
             right: 20px;
             width: 280px;
             background: rgba(255, 255, 255, 0.15);
             backdrop-filter: blur(12px);
             -webkit-backdrop-filter: blur(12px);
             border-radius: 15px;
             padding: 15px;
             color: white;
             font-size: 14px;
             box-shadow: 0 4px 15px rgba(0,0,0,0.5);
             display: flex;
             align-items: flex-start;
             gap: 10px;
         }}
         .chatbox img {{
             width: 50px;
             height: 50px;
             border-radius: 50%;
         }}
         .chatbox .msg {{
             flex: 1;
         }}
         </style>
         """,
         unsafe_allow_html=True
     )

# ✅ Background wallpaper
add_bg_from_local("F:/3.Projects/ANIME RECOMMENDER/img/AnimeWall (2).jpeg")

# ✅ Chatbot avatar (Base64 encode fix)
goku_img = load_image_as_base64("F:/3.Projects/ANIME RECOMMENDER/img/Gokugif.gif")

@st.cache_resource
def init_pipeline():
    return AnimeRecommendationPipeline()

pipeline = init_pipeline()

st.title("Anime Recommender System")

# ✅ Glassform Input + Button
query = st.text_input("Enter your anime preferences eg. : light hearted anime with school settings")
process = st.button("Get Recommendations", key="recommend_btn")

# ✅ Chatbot states
if "chat_state" not in st.session_state:
    st.session_state.chat_state = "intro"

chat_message = ""
if st.session_state.chat_state == "intro":
    chat_message = "Hello, my name is Son Goku 👋"
    time.sleep(2)
    st.session_state.chat_state = "ask"

elif st.session_state.chat_state == "ask":
    chat_message = "Please type your anime preferences..."

if process and query:  
    with st.spinner("Fetching recommendations for you....."):
        response = pipeline.recommend(query)
        
        st.markdown("### Recommendations")
        st.write_stream(stream_data(response))

        # ✅ Anime website link button (Glassform styled, white text)
        st.markdown(
            f"<a href='https://hianimes.ro/' target='_blank' class='glass-link-btn'>🎬 Anime Website</a>",
            unsafe_allow_html=True
        )

        # ✅ Update chatbot state
        st.session_state.chat_state = "done"

if st.session_state.chat_state == "done":
    chat_message = "Great! I've also given you a website link — go ahead and enjoy 🎉"

# ✅ Show chatbot with Goku avatar (always updates content)
st.markdown(
    f"""
    <div class="chatbox">
        <img src="data:image/gif;base64,{goku_img}" alt="Goku">
        <div class="msg"><b>Son Goku:</b><br>{chat_message}</div>
    </div>
    """,
    unsafe_allow_html=True
)
