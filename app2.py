import streamlit as st

# -------------------- PAGE CONFIG --------------------
st.set_page_config(
    page_title="Aura Scents | Luxury Perfumery",
    page_icon="🖤",
    layout="wide"
)

# -------------------- CUSTOM CSS --------------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@400;700&family=Inter:wght@300;400;600&display=swap');

:root {
    --charcoal: #0F0F0F;
    --ivory: #F7F5F2;
    --gold: #C6A664;
    --glass: rgba(255, 255, 255, 0.03);
}

.stApp {
    background-color: var(--charcoal);
    color: var(--ivory);
}

h1, h2, h3 {
    font-family: 'Playfair Display', serif !important;
    letter-spacing: 1px;
}
            /* Announcement Bar */
.announcement-bar {
    background: linear-gradient(90deg, #0F0F0F, #C6A664, #0F0F0F);
    color: black;
    text-align: center;
    padding: 5px 0;
    font-size: 12px;
    font-weight: 600;
    letter-spacing: 2px;
    text-transform: uppercase;
}

/* Flair for the Title Space */
.main-title-container {
    padding-top: 20px;
    text-align: center;
    border-bottom: 1px solid rgba(198, 166, 100, 0.3);
    margin-bottom: 20px;
}

.gold-text {
    color: var(--gold);
    font-family: 'Playfair Display', serif;
    font-size: 50px;
    margin-bottom: 0px;
}

/* Make images look premium */
img {
    border-radius: 10px;
    margin-bottom: 10px;
}

/* Metric styling for Scent Profile */
[data-testid="stMetricValue"] {
    font-size: 1.2rem !important;
    color: var(--gold) !important;
}
</style>
""", unsafe_allow_html=True)

# -------------------- DATA --------------------
PRODUCTS = {
    "Midnight in Karachi": {
        "price": "4,500 PKR", 
        "top": "Saffron", "heart": "Jasmine", "base": "Oud",
        "img": "assets/Midnight.png", 
        "desc": "A heavy, nocturnal blend that captures the energy of a Karachi night."
    },
    "Parisian Mist": {
        "price": "5,200 PKR", 
        "top": "Bergamot", "heart": "Rose", "base": "White Musk",
        "img": "assets/Parisian.png", 
        "desc": "A light, airy floral tribute to the gardens of France."
    },
    "The Silk Road": {
        "price": "4,800 PKR", 
        "top": "Cardamom", "heart": "Amber", "base": "Sandalwood",
        "img": "assets/TheSilkRoad.png", 
        "desc": "A warm, spice-forward journey through ancient trade routes."
    },
    "Oceanic Breeze": {
        "price": "4,500 PKR", 
        "top": "Sea Salt", "heart": "Sage", "base": "Driftwood",
        "img": "assets/Oceanic.png", 
        "desc": "Fresh, crisp, and clean—like the Arabian Sea at dawn."
    }
}

# -------------------- SIDEBAR (NEW) --------------------
with st.sidebar:
    st.image("assets/hero.png", width=100)
    st.title("Aura Scents")
    st.write("📍 Karachi, Pakistan")
    st.write("📧 info@aurascents.pk")
    st.divider()
    st.markdown("### 🕒 Store Hours")
    st.caption("Mon - Sat: 11:00 AM - 9:00 PM")

    # -------------------- BRANDED HEADER --------------------
# This adds a slim scrolling-style bar at the very top
st.markdown("""
    <div class="announcement-bar">
        ✨ Free Delivery across Pakistan on orders above 10,000 PKR ✨
    </div>
""", unsafe_allow_html=True)

# This adds a centered, stylish Logo/Title in the "empty" space
st.markdown("""
    <div class="main-title-container">
        <h1 class="gold-text">A U R A</h1>
        <p style="letter-spacing: 5px; color: #666; font-size: 12px;">PARFUMS DE LUXE</p>
    </div>
""", unsafe_allow_html=True)

# -------------------- NAVIGATION --------------------
tabs = st.tabs(["HOME", "COLLECTION", "THE ART OF SCENT", "THE TEAM"])

# -------------------- HOME --------------------
with tabs[0]:
    col_h1, col_h2 = st.columns([1.5, 1])
    with col_h1:
        st.image("assets/hero.png", use_container_width=True)
    with col_h2:
        st.markdown("<br><br>", unsafe_allow_html=True)
        st.title("Aura Scents")
        st.subheader("Global Soul, Karachi Heart")
        st.write("We bridge the gap between world-class French perfumery and the rich, indigenous ingredients of Pakistan.")
        st.button("Discover Our Process")

# -------------------- COLLECTION --------------------
with tabs[1]:
    st.markdown("## Our Signature Collection")
    
    # Display products in a 2x2 grid
    rows = [st.columns(2), st.columns(2)]
    items = list(PRODUCTS.items())
    
    for i in range(4):
        col = rows[i // 2][i % 2]
        name, info = items[i]
        with col:
            with st.container(border=True):
                st.image(info['img'], use_container_width=True)
                st.subheader(name)
                st.write(info['desc'])
                
                # Scent Profile (The Informative Part)
                c1, c2, c3 = st.columns(3)
                c1.metric("Top", info['top'])
                c2.metric("Heart", info['heart'])
                c3.metric("Base", info['base'])
                
                st.markdown(f"### {info['price']}")
                if st.button(f"Inquire about {name}", key=name):
                    st.success("Our concierge will contact you regarding availability.")

# -------------------- ART OF SCENT (NEW INFORMATIVE SECTION) --------------------
with tabs[2]:
    st.title("The Science of Sillage")
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("How to apply")
        st.write("""
        1. **Pulse Points:** Apply to wrists, neck, and behind ears.
        2. **Don't Rub:** Rubbing wrists together breaks down the scent molecules.
        3. **Moisturize:** Scent lasts longer on hydrated skin.
        """)
    with col2:
        st.subheader("Our Philosophy")
        st.write("""
        We use a 25% oil concentration (Extrait de Parfum), ensuring your 
        scent remains present from morning until long after the sun sets.
        """)
    st.image("assets/hero.png", caption="The Crafting Process", use_container_width=True)

# -------------------- TEAM --------------------
with tabs[3]:
    st.header("The Visionaries")
    t1, t2, t3 = st.columns(3)
    with t1:
        st.image("assets/mustufa.png", caption="Muhammad Mustafa Naeem")
        st.caption("Lead Creator")
    with t2:
        st.image("assets/zain.png", caption="Zain Siddiqui")
        st.caption("Strategy")
    with t3:
        st.image("assets/saud.png", caption="Saud Naeem")
        st.caption("Operations")

# -------------------- FOOTER --------------------
st.markdown("---")
st.markdown("<p style='text-align: center; color: #666;'>Aura Scents © Karachi | Crafted for the Discerning.</p>", unsafe_allow_html=True)