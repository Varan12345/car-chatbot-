# chatbotty_dark.py
# AI Car Showroom Dashboard – Dark Mode Edition
# Place this file at: C:\Users\AMD\Documents\chatbotty_dark.py
# Images folder: C:\Users\AMD\Documents\Images\

import streamlit as st
import pyttsx3
import requests
import os
from PIL import Image


st.set_page_config(
    page_title="AI Car Showroom Dashboard",
    page_icon="🚗",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
    <style>
        body {
            background-color: #0E1117;
            color: white;
        }
        [data-testid="stAppViewContainer"] {
            background: radial-gradient(circle at top left, #111827, #000000);
            color: #fff;
        }
        [data-testid="stSidebar"] {
            background: linear-gradient(180deg, #0F172A, #1E293B);
            color: white;
        }
        .car-card {
            background: rgba(255,255,255,0.05);
            border-radius: 15px;
            padding: 20px;
            box-shadow: 0 4px 20px rgba(0,0,0,0.4);
            transition: all 0.3s ease-in-out;
        }
        .car-card:hover {
            transform: scale(1.02);
            box-shadow: 0 8px 30px rgba(0,0,0,0.6);
            background: rgba(255,255,255,0.08);
        }
        h1,h2,h3 {
            color: #00FFFF;
        }
        .stButton>button {
            background: linear-gradient(90deg,#00FFFF,#0077FF);
            color: black;
            border: none;
            padding: 10px 20px;
            border-radius: 10px;
            font-weight: bold;
        }
        .stButton>button:hover {
            background: linear-gradient(90deg,#0077FF,#00FFFF);
            color: white;
        }
    </style>
""", unsafe_allow_html=True)

# ----------------------------
# CONFIG & HELPERS
# ----------------------------
IMAGE_FOLDER = "C:/Users/AMD/Documents/Images"
NEWSAPI_KEY = "94d824cc849b477997f9c4aeba6c037d"

def find_image_file(base_name):
    exts = [".jpg", ".jpeg", ".png", ".JPG", ".JPEG", ".PNG"]
    base = os.path.splitext(base_name)[0]
    for e in exts:
        path = os.path.join(IMAGE_FOLDER, base + e)
        if os.path.exists(path):
            return path
    return None

def speak_text(text):
    try:
        engine = pyttsx3.init()
        engine.say(text)
        engine.runAndWait()
        engine.stop()
    except:
        st.warning("⚠️ Voice output not available on this system.")

cars = {
    "Tesla Model S": {
        "price": "$94,990",
        "range": "405 miles",
        "top_speed": "200 mph",
        "acceleration": "0-60 mph in 1.99s",
        "image": "tesla_model_s.jpg",
        "description": "Luxury long-range electric sedan with futuristic tech and incredible performance."
    },
    "BMW i8": {
        "price": "₹2.62 Crore",
        "range": "530 km",
        "top_speed": "250 km/h",
        "acceleration": "0-100 km/h in 4.4s",
        "image": "bmw_i8.jpg",
        "description": "Plug-in hybrid sports car that combines performance, design, and sustainability."
    },
    "Audi A4": {
        "price": "₹45.95 Lakh",
        "range": "17.4 km/l",
        "top_speed": "241 km/h",
        "acceleration": "0-100 km/h in 7.3s",
        "image": "audi_a4.jpg",
        "description": "Executive sedan offering luxury, power, and refined German engineering."
    },
    "Mahindra Thar": {
        "price": "₹15.49 Lakh",
        "range": "650 km",
        "top_speed": "155 km/h",
        "acceleration": "0-100 km/h in 10.2s",
        "image": "Mahindra Thar.jpg",
        "description": "Iconic Indian off-roader built for adventure and tough terrains."
    },
    "Ferrari 488": {
        "price": "₹3.90 Crore",
        "range": "8.77 km/l",
        "top_speed": "330 km/h",
        "acceleration": "0-100 km/h in 3.0s",
        "image": "ferrari_488.jpg",
        "description": "A breathtaking Italian supercar with aerodynamic design and raw power."
    },
    "Lamborghini Aventador": {
        "price": "₹6.25 Crore",
        "range": "7.69 km/l",
        "top_speed": "350 km/h",
        "acceleration": "0-100 km/h in 2.8s",
        "image": "lamborghini_aventador.jpg",
        "description": "Legendary supercar that defines speed, sound, and style."
    },
    "Mercedes-Benz C-Class": {
        "price": "₹61.85 Lakh",
        "range": "17 km/l",
        "top_speed": "240 km/h",
        "acceleration": "0-100 km/h in 6.9s",
        "image": "mercedes_c_class.jpg",
        "description": "Elegant compact luxury sedan blending comfort, performance, and innovation."
    },
    "Range Rover Sport": {
        "price": "₹1.64 Crore",
        "range": "750 km",
        "top_speed": "225 km/h",
        "acceleration": "0-100 km/h in 5.9s",
        "image": "range_rover_sport.jpg",
        "description": "Powerful SUV combining luxury, technology, and off-road capability."
    },
    "Rolls Royce Ghost": {
        "price": "₹6.95 Crore",
        "range": "570 km",
        "top_speed": "250 km/h",
        "acceleration": "0-100 km/h in 4.9s",
        "image": "rolls_royce_ghost.jpg",
        "description": "Symbol of pure luxury and craftsmanship — the ultimate statement of elegance."
    },
    "Toyota Fortuner": {
        "price": "₹33.43 Lakh",
        "range": "10.0 km/l",
        "top_speed": "176 km/h",
        "acceleration": "0-100 km/h in 12.5s",
        "image": "toyota_fortuner.jpg",
        "description": "Reliable SUV built for Indian roads with bold design and durability."
    },
    "Jaguar XF": {
        "price": "₹71.60 Lakh",
        "range": "14 km/l",
        "top_speed": "250 km/h",
        "acceleration": "0-100 km/h in 6.8s",
        "image": "jaguar_xf.jpg",
        "description": "British luxury sedan offering dynamic performance and timeless elegance."
    },
    "Kia EV6": {
        "price": "₹60.95 Lakh",
        "range": "708 km (ARAI)",
        "top_speed": "192 km/h",
        "acceleration": "0-100 km/h in 5.2s",
        "image": "kia_ev6.jpg",
        "description": "Electric crossover offering modern design, fast charging, and smart features."
    },
    "Hyundai Creta": {
        "price": "₹11.00 Lakh",
        "range": "17 km/l",
        "top_speed": "195 km/h",
        "acceleration": "0-100 km/h in 10.5s",
        "image": "hyundai_creta.jpg",
        "description": "Popular compact SUV combining comfort, performance, and practicality."
    },
    "Porsche 911": {
        "price": "₹1.86 Crore",
        "range": "9 km/l",
        "top_speed": "308 km/h",
        "acceleration": "0-100 km/h in 3.5s",
        "image": "porsche_911.jpg",
        "description": "Iconic sports car delivering thrilling performance and timeless design."
    },
    "Volvo XC90": {
        "price": "₹1.00 Crore",
        "range": "42 km/l (hybrid)",
        "top_speed": "180 km/h",
        "acceleration": "0-100 km/h in 6.5s",
        "image": "volvo_xc90.jpg",
        "description": "Luxury hybrid SUV offering safety, comfort, and Scandinavian design."
    }
}
st.sidebar.title("🚘 Navigation")
page = st.sidebar.radio("Go to", ["🏠 Car Info", "📰 Car News", "ℹ️ About"])


if page == "🏠 Car Info":
    st.title("🚗 AI Car Showroom Dashboard")

    col1, col2 = st.columns([2, 1])
    with col1:
        st.subheader("🔍 Search Car")
        option = st.selectbox("Choose a car:", ["-- Select --"] + list(cars.keys()))
        query = st.text_input("Or type car name:").strip()
        selected_car = None

        if query:
            for c in cars:
                if query.lower() == c.lower():
                    selected_car = c
                    break
        elif option != "-- Select --":
            selected_car = option

        if selected_car:
            car = cars[selected_car]
            img = find_image_file(car["image"]) or find_image_file(selected_car)
            st.markdown(f"<div class='car-card'><h2>{selected_car}</h2>", unsafe_allow_html=True)
            if img:
                st.image(img, width=450)
            st.write(f"**Price:** {car['price']}")
            st.write(f"**Range:** {car['range']}")
            st.write(f"**Top Speed:** {car['top_speed']}")
            st.write(f"**Acceleration:** {car['acceleration']}")
            st.write(f"**Description:** {car['description']}")
            st.markdown("</div>", unsafe_allow_html=True)
            if st.button("🔊 Speak Car Details"):
                speak_text(f"{selected_car}. {car['description']}. Price {car['price']}. Range {car['range']}. Top speed {car['top_speed']}.")

# ----------------------------
# PAGE 2: NEWS
# ----------------------------
elif page == "📰 Car News":
    st.title("📰 Latest Car News")
    q_brand = st.selectbox("Filter by brand:", ["car industry", "Tesla", "BMW", "Mahindra", "Ferrari", "Toyota", "Audi"])
    if st.button("🗞️ Fetch News"):
        q = q_brand if q_brand != "car industry" else "car"
        url = f"https://newsapi.org/v2/everything?q={q}&language=en&pageSize=5&apiKey={NEWSAPI_KEY}"
        try:
            resp = requests.get(url, timeout=10)
            data = resp.json()
            if resp.status_code == 200 and data.get("status") == "ok":
                articles = data.get("articles", [])[:5]
                for a in articles:
                    st.markdown(f"<div class='car-card'><h3>{a.get('title','No title')}</h3>", unsafe_allow_html=True)
                    st.write(a.get("description", ""))
                    if a.get("url"):
                        st.markdown(f"[Read more]({a['url']})")
                    st.markdown("</div>", unsafe_allow_html=True)
            else:
                st.error("❌ Failed to fetch news.")
        except Exception as e:
            st.error(f"⚠️ Error: {e}")


elif page == "ℹ️ About":
    st.title("ℹ️ About the Project")
    st.markdown("""
        **AI Car Showroom Dashboard**  
        combines car data, voice output, and live news  
        into a sleek, dark-mode interface.  
        Built with ❤️ using **Streamlit**, **Python**, and **NewsAPI**.
        
        👨‍💻 Developer: *Varan Singh*  
        🔊 Features: Car details, TTS, Dark Mode, News Integration  
        🌐 Version: 2.0 – “Dark Glass Edition”
    """)

st.caption("⚙️ Developed by Varan Singh | Powered by Streamlit & Python")
