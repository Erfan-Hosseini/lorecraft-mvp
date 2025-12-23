import streamlit as st
import requests
import os

st.set_page_config(page_title="LoreCraft Ecosystem", page_icon="🎮", layout="wide")

current_dir = os.path.dirname(os.path.abspath(__file__))

def render_image(filename):
    """
    Safely renders an image. If the file is missing, it shows a warning
    instead of crashing the entire app.
    """
    img_path = os.path.join(current_dir, "images", filename)
    
    if os.path.exists(img_path):
        st.image(img_path, use_container_width=True)
    else:
        st.warning(f"⚠️ Image placeholder: {filename} (File not found in images/)")

play_img   = "play.jpg"
studio_img = "studio.jpg"
market_img = "market.jpg"

API_URL = "http://127.0.0.1:8000"

if 'token' not in st.session_state:
    st.session_state['token'] = None
if 'role' not in st.session_state:
    st.session_state['role'] = None
if 'username' not in st.session_state:
    st.session_state['username'] = None
if 'current_page' not in st.session_state:
    st.session_state['current_page'] = "Home"
if 'signup_success' not in st.session_state:
    st.session_state['signup_success'] = False

def go_to_page(page_name):
    st.session_state['current_page'] = page_name
    st.rerun()

st.sidebar.title("LoreCraft 🎮")

if st.session_state['token']:
    menu_options = ["Home", "Dashboard", "Play", "Studio", "Market", "Logout"]
else:
    menu_options = ["Home", "Login", "Sign Up", "Play", "Studio", "Market"]

try:
    current_index = menu_options.index(st.session_state['current_page'])
except ValueError:
    current_index = 0

selection = st.sidebar.radio("Navigation", menu_options, index=current_index)

if selection != st.session_state['current_page']:
    st.session_state['current_page'] = selection
    st.rerun()

def login_user(username, password):
    try:
        res = requests.post(f"{API_URL}/login", json={"username": username, "password": password})
        if res.status_code == 200:
            data = res.json()
            st.session_state['token'] = data['token']
            st.session_state['role'] = data['role']
            st.session_state['username'] = data['username']
            st.success(f"Welcome back, {username}!")
            go_to_page("Dashboard")
        else:
            st.error("Invalid username or password")
    except requests.exceptions.ConnectionError:
        st.error("Cannot connect to API. Is 'uvicorn main_api:app' running?")

def signup_user(username, password, role):
    try:
        res = requests.post(f"{API_URL}/signup", json={"username": username, "password": password, "role": role})
        if res.status_code == 200:
            st.session_state['signup_success'] = True
            go_to_page("Login")
        else:
            st.error("Username already exists")
    except requests.exceptions.ConnectionError:
        st.error("Cannot connect to API.")

page = st.session_state['current_page']

if page == "Home":
    st.title("Welcome to LoreCraft")
    st.subheader("Play • Create • Earn")
    st.markdown("### Choose your path:")
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.info("### 🎮 LoreCraft Play")
        st.write("Subscription access to platform-exclusive games.")
        if st.button("Go to Play ➔"):
            go_to_page("Play")
    with col2:
        st.info("### 🛠️ LoreCraft Studio")
        st.write("AI 'Game Director' that generates playable prototypes.")
        if st.button("Go to Studio ➔"):
            go_to_page("Studio")
    with col3:
        st.info("### 🛒 LoreCraft Market")
        st.write("Sell/buy 3D models and narrative packs.")
        if st.button("Go to Market ➔"):
            go_to_page("Market")

elif page == "Play":
    st.title("🎮 LoreCraft Play")
    render_image(play_img)
    st.write("### Discover Exclusive Worlds")
    
    if not st.session_state['token']:
        st.warning("You must be logged in to play games.")
        if st.button("Login to Play"):
            go_to_page("Login")
    else:
        st.success("You are logged in! Head to your Dashboard to launch games.")
        if st.button("Go to Dashboard"):
            go_to_page("Dashboard")

elif page == "Studio":
    st.title("🛠️ LoreCraft Studio")
    render_image(studio_img)
    st.write("### Create Your Dream Game")
    
    col_a, col_b = st.columns(2)
    with col_a:
        st.markdown("- **Templates:** Quest Hub, Dungeon Crawler")
        st.markdown("- **AI Director:** Text-to-Game generation")
    with col_b:
        st.markdown("- **Assets:** Instant 3D mesh generation")
        st.markdown("- **Logic:** No-code narrative engine")

    if not st.session_state['token']:
        st.info("Creators need an account to save projects.")
        if st.button("Join as Creator"):
            go_to_page("Sign Up")

elif page == "Market":
    st.title("🛒 LoreCraft Market")
    render_image(market_img)
    st.write("### Buy & Sell Assets")
    
    c1, c2, c3 = st.columns(3)
    with c1:
        st.write("🗡️ **Fantasy Weapons**")
        st.caption("€5.00 | ArtMaster")
        st.button("View", key="m1")
    with c2:
        st.write("🏰 **Castle Kit**")
        st.caption("€12.50 | BuilderJoe")
        st.button("View", key="m2")
    with c3:
        st.write("👽 **Sci-Fi Voices**")
        st.caption("€3.00 | SoundLab")
        st.button("View", key="m3")

elif page == "Sign Up":
    st.header("Join the Ecosystem")
    with st.form("signup_form"):
        new_user = st.text_input("Username")
        new_pass = st.text_input("Password", type='password')
        role = st.selectbox("I am a...", ["Player", "Creator"])
        submitted = st.form_submit_button("Create Account")
        
        if submitted:
            if new_user and new_pass:
                signup_user(new_user, new_pass, role)
            else:
                st.warning("Please fill in all fields.")

elif page == "Login":
    st.header("Login")
    
    
    if st.session_state['signup_success']:
        st.success("✅ Account created! Please login.")
        st.session_state['signup_success'] = False 

    with st.form("login_form"):
        username = st.text_input("Username")
        password = st.text_input("Password", type='password')
        submitted = st.form_submit_button("Login")
        
        if submitted:
            login_user(username, password)

elif selection == "Logout":
    st.session_state['token'] = None
    st.session_state['role'] = None
    st.session_state['current_page'] = "Home"
    st.rerun()

elif page == "Dashboard":
    if not st.session_state['token']:
        st.error("Please login first.")
        if st.button("Go to Login"):
            go_to_page("Login")
    else:
        if st.session_state['role'] == "Player":
            st.title(f"🎮 Player Dashboard: {st.session_state['username']}")
            try:
                data = requests.get(f"{API_URL}/player/dashboard", params={"username": st.session_state['username']}).json()
                
                if not data.get('is_subscribed'):
                    st.warning("You do not have an active subscription.")
                    st.subheader("Choose a Plan")
                    p1, p2 = st.columns(2)
                    with p1:
                        st.write("### Player Base (€12.99)")
                        if st.button("Subscribe Base"):
                            requests.post(f"{API_URL}/subscribe", json={"username": st.session_state['username'], "plan_name": "Player Base", "price": 12.99})
                            st.rerun()
                    with p2:
                        st.write("### Student (€9.09)")
                        if st.button("Subscribe Student"):
                            requests.post(f"{API_URL}/subscribe", json={"username": st.session_state['username'], "plan_name": "Player Student", "price": 9.09})
                            st.rerun()
                else:
                    st.success(f"Active Plan: {data['subscription']['plan_name']}")
                    st.subheader("🎲 Your Library")
                    for idx, game in enumerate(data['games']):
                        st.write(f"**{game['title']}** ({game['genre']})")
                        st.button(f"Play {game['title']}", key=f"play_{idx}")
            except Exception as e:
                st.error(f"Error fetching dashboard: {e}")

        elif st.session_state['role'] == "Creator":
            st.title(f"🛠️ Creator Studio: {st.session_state['username']}")
            try:
                data = requests.get(f"{API_URL}/creator/dashboard", params={"username": st.session_state['username']}).json()
                
                if not data.get('subscription'):
                    st.warning("Unlock the Studio with a subscription.")
                    c1, c2 = st.columns(2)
                    with c1:
                        st.write("### Basic (€19.99)")
                        if st.button("Get Basic"):
                            requests.post(f"{API_URL}/subscribe", json={"username": st.session_state['username'], "plan_name": "Creator Basic", "price": 19.99})
                            st.rerun()
                    with c2:
                        st.write("### Pro (€49.99)")
                        if st.button("Get Pro"):
                            requests.post(f"{API_URL}/subscribe", json={"username": st.session_state['username'], "plan_name": "Creator Pro", "price": 49.99})
                            st.rerun()
                else:
                    st.sidebar.markdown("### 📊 Stats")
                    st.sidebar.markdown(f"**Credits:** {data['credits']} ⚡")
                    st.sidebar.markdown(f"**Earnings:** €{data['market_earnings']} 💰")
                    
                    
                    tab1, tab2, tab3 = st.tabs(["🤖 AI Director", "📜 Templates", "🛒 My Market"])

                    with tab1:
                        st.write("### Generate New Prototypes")
                        prompt = st.text_area("Describe your game idea:")
                        if st.button("Generate"):
                            with st.spinner("AI is thinking..."):
                                res = requests.post(f"{API_URL}/creator/generate_ai", params={"prompt": prompt}).json()
                                st.success(res['result'])
                                st.json(res['assets_created'])

                    with tab2:
                        st.write("### Available Templates")
                        for t in data['templates']:
                            with st.expander(f"Template: {t['name']}"):
                                st.write(f"Complexity: {t['complexity']}")
                                st.button(f"Load {t['name']}", key=t['id'])

                    with tab3:
                        st.write("### 💰 Marketplace Management")
                        
                        col1, col2 = st.columns(2)
                        with col1:
                            st.metric(label="Total Lifetime Sales", value=f"€{data['market_earnings']}")
                        with col2:
                            st.metric(label="Active Listings", value="3")
                        
                        st.markdown("---")
                        st.write("#### Upload New Asset")
                        with st.form("upload_asset"):
                            asset_name = st.text_input("Asset Name")
                            price = st.number_input("Price (€)", min_value=1.0)
                            file = st.file_uploader("Upload .obj, .fbx, or .zip")
                            
                            if st.form_submit_button("Publish to Market"):
                                st.success(f"Successfully published '{asset_name}' for €{price}!")

            except Exception as e:
                st.error(f"Error fetching dashboard: {e}")