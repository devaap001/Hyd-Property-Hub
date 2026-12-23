import streamlit as st
from pathlib import Path

st.set_page_config(
    page_title="Hyderabad Property Hub",
    page_icon="🏙️",
    layout="wide",
    initial_sidebar_state="collapsed",
)

ROOT = Path(__file__).parent
IMG = ROOT / "images"

def local_image(filename):
    path = IMG / filename
    return str(path) if path.exists() else None

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&display=swap');
html, body, [class*="css"] { font-family: 'Manrope', sans-serif; }
.stApp { background:#f6f8fc; color:#102b50; }
.block-container { max-width: 1440px; padding: 1rem 1.4rem 2rem; }
header[data-testid="stHeader"] { background:transparent; }
.brand {font-size:25px;font-weight:800;color:#0c2d59;line-height:1.05}
.brand span {color:#e9ae00}
.topline {background:#fff;border:1px solid #e6ebf3;border-radius:14px;padding:10px 16px;margin-bottom:10px}
.hero {
  padding:36px 34px 22px; border-radius:16px; color:white; min-height:295px;
  background:linear-gradient(90deg,rgba(5,30,67,.94),rgba(5,30,67,.55)),
             url("images/hero_hyderabad.jpg") center 48%/cover;
}
.hero h1 {font-size:clamp(30px,4vw,48px);font-weight:800;line-height:1.12;color:#fff;margin:0 0 12px}
.hero h1 span {color:#ffc928}
.hero p {font-size:17px;color:#f4f7fc;margin:0 0 14px}
.trust {font-size:14px;font-weight:700;color:#fff}
.section-title {font-size:23px;font-weight:800;color:#102b50;margin:24px 0 12px}
div[data-testid="stVerticalBlockBorderWrapper"] {background:white;border-radius:13px;border-color:#e2e8f0}
.price {font-size:20px;font-weight:800;color:#07875d}
.small-muted {color:#68778b;font-size:13px}
.package {background:#fff8e5;border:1px solid #f4d78b;border-radius:13px;padding:16px;text-align:center;height:100%}
.package h2 {color:#0b3a77;font-size:28px;margin:4px 0}
.package .pkgname {font-weight:800;font-size:17px}
.footer {background:#09264c;color:white;padding:24px;border-radius:12px;text-align:center;margin-top:24px}
div.stButton > button {border-radius:9px;font-weight:700}
</style>
""", unsafe_allow_html=True)

# Header
h1, h2, h3 = st.columns([2.2, 1.5, 2.8])
with h1:
    st.markdown('<div class="brand">🏠 Hyderabad<br><span>Property Hub</span></div>', unsafe_allow_html=True)
with h2:
    st.markdown("**Find. Buy. Rent. Sell.**")
with h3:
    st.markdown("<div style='text-align:right;font-weight:800'>🟢 WhatsApp&nbsp; 93470 10222</div>", unsafe_allow_html=True)

# Hero banner
st.markdown("""
<div class="hero">
  <h1>Hyderabad’s One-Stop<br><span>Real Estate</span> Marketplace</h1>
  <p>Find Plots, Independent Houses, Apartments &amp; More<br>
  across Hyderabad and Surrounding Areas</p>
  <div class="trust">🟢 Verified Listings&nbsp;&nbsp;&nbsp; 🟢 Best Deals&nbsp;&nbsp;&nbsp; 🟢 Trusted Platform</div>
</div>
""", unsafe_allow_html=True)

# Search controls
st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)
s1, s2, s3, s4 = st.columns([1.3, 1.2, 1.0, 1.25])
areas = ["All Areas", "Gachibowli", "Kokapet", "Miyapur", "Kukatpally", "Kondapur",
         "Uppal", "LB Nagar", "Kompally", "Shamshabad", "Shadnagar",
         "Patancheru", "Sangareddy", "Sadasivapet", "Gandipet"]
types = ["All Types", "Open Plots", "HMDA/DTCP Plots", "Independent Houses",
         "Villas", "Apartment Flats", "Commercial Properties"]
with s1: area = st.selectbox("📍 Select Area", areas)
with s2: ptype = st.selectbox("⌂ Property Type", types)
with s3: budget = st.selectbox("₹ Budget", ["All Budgets", "Below ₹25 Lakhs", "₹25L–₹50L", "₹50L–₹1Cr", "₹1Cr–₹2Cr", "Above ₹2Cr"])
with s4:
    st.markdown("<div style='height:28px'></div>", unsafe_allow_html=True)
    search_clicked = st.button("🔎 Search Properties", type="primary", use_container_width=True)

# Categories
st.markdown('<div class="section-title">Explore Property Categories</div>', unsafe_allow_html=True)
categories = [
    ("Open Plots & HMDA/DTCP Plots", "open_plots.jpg", "Open Plots"),
    ("Independent Houses & Villas", "independent_houses.jpg", "Independent Houses"),
    ("Apartment Flats", "apartments.jpg", "Apartment Flats"),
    ("Commercial Properties", "commercial.jpg", "Commercial Properties"),
]
cat_cols = st.columns(4)
for col, (label, image, value) in zip(cat_cols, categories):
    with col:
        with st.container(border=True):
            path = local_image(image)
            if path: st.image(path, use_container_width=True)
            st.markdown(f"**{label}**")
            if st.button("Explore →", key=f"cat_{value}", use_container_width=True):
                st.session_state["selected_type"] = value
                st.toast(f"{value} selected")

# Featured listings: clearly marked sample/demo listings.
st.markdown('<div class="section-title">⭐ Featured Properties in Hyderabad</div>', unsafe_allow_html=True)
properties = [
    ("HMDA Plot – Shadnagar", "Shadnagar, Hyderabad", "200 Sq.Yds", "₹32,00,000", "For Sale", "featured_shadnagar_plot.jpg"),
    ("Luxury Villa – Gandipet", "Gandipet, Hyderabad", "300 Sq.Yds", "₹2,50,00,000", "For Sale", "featured_gandipet_villa.jpg"),
    ("3 BHK Flat – Kondapur", "Kondapur, Hyderabad", "1600 Sq.Ft", "₹45,000 /month", "For Rent", "featured_kondapur_flat.jpg"),
    ("DTCP Plot – Sadasivapet", "Sadasivapet, Hyderabad region", "300 Sq.Yds", "₹18,00,000", "For Sale", "featured_sadasivapet_plot.jpg"),
]
selected_type = st.session_state.get("selected_type", ptype)
visible = properties
if area != "All Areas":
    visible = [p for p in visible if area.lower() in p[1].lower()] or properties
if selected_type not in ("All Types", "All Properties"):
    # Demo cards remain visible if no sample listing matches the chosen type.
    visible = [p for p in visible if (("Plot" in p[0] and "Plot" in selected_type) or
              ("Villa" in p[0] and selected_type in ("Villas", "Independent Houses")) or
              ("Flat" in p[0] and selected_type == "Apartment Flats"))] or properties
if search_clicked:
    st.info(f"Showing demo listings for: {area} · {selected_type} · {budget}")

cards = st.columns(4)
for col, prop in zip(cards, visible):
    name, loc, size, price, status, photo = prop
    with col:
        with st.container(border=True):
            path = local_image(photo)
            if path: st.image(path, use_container_width=True)
            st.caption(status)
            st.markdown(f"**{name}**")
            st.markdown(f"<div class='small-muted'>📍 {loc}<br>▦ {size}</div>", unsafe_allow_html=True)
            st.markdown(f"<div class='price'>{price}</div>", unsafe_allow_html=True)
            st.button("View Details →", key=f"view_{name}", use_container_width=True)

# Post property + packages
st.markdown("<div style='height:10px'></div>", unsafe_allow_html=True)
left, right = st.columns([1.05, 1.95])
with left:
    with st.container(border=True):
        path = local_image("sell_property.jpg")
        if path: st.image(path, use_container_width=True)
        st.markdown("### List Your Property Today!")
        st.write("Reach thousands of buyers in Hyderabad with one simple step.")
        if st.button("＋ Post Property Now", type="primary", use_container_width=True):
            st.info("Demo action: connect a property submission form and database to accept live listings.")
with right:
    st.markdown('<div class="section-title" style="margin-top:0">Listing Packages</div>', unsafe_allow_html=True)
    pcols = st.columns(3)
    packages = [("Basic", "₹500", "Single Listing", "30 Days"),
                ("Growth", "₹2,000", "5 Listings", "90 Days"),
                ("Business", "₹3,500", "10 Listings", "180 Days")]
    for i, (col, pkg) in enumerate(zip(pcols, packages)):
        title, price, quantity, duration = pkg
        with col:
            st.markdown(f"""<div class="package">
              <div class="pkgname">{title}</div><h2>{price}</h2>
              <b>{quantity}</b><br><span class="small-muted">({duration})</span>
            </div>""", unsafe_allow_html=True)
            if st.button("Buy Now", key=f"buy_{i}", use_container_width=True):
                st.info("Demo only: payment gateway is not connected.")

# Why choose us
st.markdown('<div class="section-title">👍 Why Choose Hyderabad Property Hub?</div>', unsafe_allow_html=True)
why = st.columns(4)
for col, title, desc in zip(why,
    ["🛡️ Verified Listings", "📍 Search Across", "🤝 Easy & Secure", "🎧 Dedicated Support"],
    ["& Trusted Sellers", "Hyderabad & Surroundings", "Transactions", "(93470 10222)"]):
    with col:
        with st.container(border=True):
            st.markdown(f"**{title}**")
            st.caption(desc)

st.markdown("""
<div class="footer">
  <h3>🏠 Hyderabad Property Hub</h3>
  Your Real Estate Partner in Hyderabad<br><br>
  Home&nbsp; | &nbsp;Search Properties&nbsp; | &nbsp;Post Property&nbsp; | &nbsp;Packages&nbsp; | &nbsp;About&nbsp; | &nbsp;Contact
  <br><br>© 2026 Hyderabad Property Hub. All rights reserved.
</div>
""", unsafe_allow_html=True)

st.caption("Demo landing page. Sample property details are illustrative; listing submission, user accounts, admin approval and online payments are not connected.")
