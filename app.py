import pandas as pd
import streamlit as st
from tavily import TavilyClient

from main import CarRecommendations, build_crew, get_secret

# Searches each visitor can run per browser session. Keeps public usage affordable.
MAX_SEARCHES_PER_VISIT = 5


@st.cache_data(ttl=60 * 60 * 24, show_spinner=False)
def get_car_photos(car_name: str, limit: int = 4):
    """Return up to `limit` photo URLs for a car (empty list if none found)."""
    api_key = get_secret("TAVILY_API_KEY")
    if not api_key:
        return []
    try:
        response = TavilyClient(api_key=api_key).search(
            query=f"{car_name} car photo",
            search_depth="basic",
            max_results=1,
            include_images=True,
        )
        urls = []
        for image in response.get("images", []):
            url = image.get("url") if isinstance(image, dict) else image
            if url and url not in urls:
                urls.append(url)
        return urls[:limit]
    except Exception:
        return []


@st.cache_data(ttl=60 * 60, show_spinner=False, max_entries=200)
def research_cars(needs: str) -> dict:
    """Run the advisor for one brief. Identical briefs reuse the answer for an hour, to save API quota."""
    result = build_crew(needs).kickoff()
    data = getattr(result, "pydantic", None)
    if data is not None:
        return {"data": data.model_dump()}
    return {"raw": str(getattr(result, "raw", result))}


# ==========================================
# PAGE SETUP
# ==========================================

st.set_page_config(
    page_title="Tech Savvy AI Car Advisor",
    page_icon="🚗",
    layout="wide",
    initial_sidebar_state="collapsed",
)


# ==========================================
# THEME
# ==========================================

st.markdown(
    """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] { font-family: 'Inter', sans-serif; }
header[data-testid="stHeader"] { background: transparent; }
.block-container { max-width: 1280px; padding-top: 1.5rem; padding-bottom: 3rem; }
.stApp { background: radial-gradient(1200px 600px at 10% -10%, #1e3a8a33, transparent), #070d1a; color: #e5e7eb; }

.brand { display: flex; align-items: center; gap: 12px; font-size: 20px; font-weight: 800; color: #f8fafc; letter-spacing: -0.3px; }
.brand-mark { width: 40px; height: 40px; border-radius: 12px; display: grid; place-items: center; font-size: 20px;
              background: linear-gradient(135deg, #2563eb, #7c3aed); box-shadow: 0 8px 24px -8px #2563eb; }
.brand small { display: block; font-size: 11px; font-weight: 600; color: #94a3b8; letter-spacing: 1.5px; text-transform: uppercase; }
.brand span { color: #60a5fa; }
.step-head { display: flex; align-items: center; gap: 12px; margin: 18px 0 10px 0; color: #f8fafc; font-weight: 700; font-size: 16px; }
.step-num { width: 28px; height: 28px; border-radius: 50%; display: grid; place-items: center; background: #1e3a8a; color: #dbeafe; font-size: 13px; font-weight: 800; }
.result-meta { color: #94a3b8; font-size: 13px; margin-top: 4px; }
.tagline { text-align: right; color: #94a3b8; font-size: 13px; letter-spacing: 1.5px; text-transform: uppercase; padding-top: 6px; }

.hero { padding: 56px 48px; border-radius: 24px; margin: 18px 0 28px 0;
        background: linear-gradient(135deg, #0f1f4a 0%, #1d4ed8 100%);
        border: 1px solid #1e40af; box-shadow: 0 20px 60px -20px #1d4ed8aa; }
.eyebrow { color: #93c5fd; font-size: 12px; font-weight: 700; letter-spacing: 2px; text-transform: uppercase; }
.hero h1 { color: #ffffff; font-size: 46px; font-weight: 800; line-height: 1.1; margin: 10px 0 14px 0; letter-spacing: -1px; }
.hero p { color: #dbeafe; font-size: 17px; line-height: 1.6; max-width: 680px; margin: 0; }
.pills { margin-top: 26px; display: flex; gap: 10px; flex-wrap: wrap; }
.pill { background: #ffffff1a; border: 1px solid #ffffff33; color: #e0f2fe; padding: 7px 14px; border-radius: 999px; font-size: 13px; font-weight: 600; }

.section-title { font-size: 26px; font-weight: 800; color: #f8fafc; margin: 8px 0 4px 0; }
.section-sub { color: #94a3b8; font-size: 14px; margin-bottom: 18px; }

div[data-testid="stForm"] { background: #0c1529; border: 1px solid #1e2d4a; border-radius: 20px; padding: 28px; }
label, div[data-testid="stWidgetLabel"] p { color: #cbd5e1 !important; font-weight: 600 !important; font-size: 14px !important; }

.stFormSubmitButton > button, .stButton > button {
    background: linear-gradient(90deg, #2563eb, #1d4ed8); color: #fff; border: none;
    border-radius: 12px; min-height: 52px; font-weight: 700; font-size: 16px; }
.stFormSubmitButton > button:hover, .stButton > button:hover { background: linear-gradient(90deg, #1d4ed8, #1e40af); color: #fff; border: none; }

div[data-testid="stVerticalBlockBorderWrapper"] { background: #0c1529; border-color: #1e2d4a !important; border-radius: 18px; }
.car-name { font-size: 20px; font-weight: 800; color: #f8fafc; margin-bottom: 2px; }
.car-tag { display: inline-block; background: #1e3a8a; color: #bfdbfe; font-size: 12px; font-weight: 700; padding: 4px 10px; border-radius: 999px; margin: 6px 6px 0 0; }

/* Long prices wrap onto a second line instead of being cut off with "..." */
div[data-testid="stMetricValue"] { font-size: 1.6rem !important; line-height: 1.3 !important; }
div[data-testid="stMetricValue"] div[data-testid="stMarkdownContainer"],
div[data-testid="stMetricValue"] p { white-space: normal !important; overflow: visible !important; text-overflow: clip !important; overflow-wrap: break-word; font-size: inherit !important; line-height: inherit !important; }

.summary-box { background: #0c1529; border: 1px solid #1e2d4a; border-left: 4px solid #3b82f6; border-radius: 14px; padding: 20px 24px; color: #e2e8f0; line-height: 1.7; }
.note-box { background: #1a1608; border: 1px solid #4a3f12; border-radius: 14px; padding: 16px 20px; color: #fde68a; font-size: 14px; }

.footer { text-align: center; color: #64748b; font-size: 13px; padding: 28px 0 8px 0; border-top: 1px solid #1e2d4a; margin-top: 40px; }
</style>
""",
    unsafe_allow_html=True,
)


# ==========================================
# NAV
# ==========================================

left, right = st.columns([3, 2])
with left:
    st.markdown(
        '<div class="brand"><div class="brand-mark">🚗</div>'
        '<div>Tech Savvy <span>AI Car Advisor</span>'
        '<small>Independent · Sourced · Smart</small></div></div>',
        unsafe_allow_html=True,
    )
with right:
    st.markdown('<div class="tagline">Smart car advice for India</div>', unsafe_allow_html=True)


# ==========================================
# HERO
# ==========================================

st.markdown(
    '<div class="hero">'
    '<div class="eyebrow">Independent · AI-powered · Sourced</div>'
    '<h1>Find the right car for your budget and life.</h1>'
    '<p>Tell us what you need. Our AI advisor researches current Indian market prices, '
    'specifications and reviews, then recommends three cars with clear trade-offs and sources.</p>'
    '<div class="pills">'
    '<span class="pill">Ex-showroom &amp; on-road prices</span>'
    '<span class="pill">Mileage &amp; fuel comparison</span>'
    '<span class="pill">Pros, cons &amp; sources</span>'
    '</div>'
    '</div>',
    unsafe_allow_html=True,
)


# ==========================================
# SEARCH FORM
# ==========================================

CAR_TYPES = [
    "Any", "Hatchback", "Sedan", "SUV (any size)", "Compact SUV", "Mid-size SUV",
    "Full-size SUV", "MPV / 7-Seater", "Electric Vehicle",
]
FUELS = ["Petrol", "Diesel", "CNG", "Hybrid", "Electric"]
TRANSMISSIONS = ["Manual", "Automatic", "AMT", "CVT", "DCT"]
MILEAGES = ["Any", "12+ km/l", "15+ km/l", "18+ km/l", "20+ km/l", "25+ km/l"]
USAGES = [
    "City commute", "Highway / long distance", "Family trips",
    "Mixed city & highway", "Business / commercial", "Off-road",
]


def _from_link(name):
    """Return a value passed in the link from the website, or None."""
    value = st.query_params.get(name)
    if isinstance(value, str) and value.strip():
        return value.strip()
    return None


def _index(name, options, default):
    value = _from_link(name)
    return options.index(value) if value in options else default


def _picks(name, options, default):
    value = _from_link(name)
    if value == "Any":
        return list(options)
    if value:
        picked = [item.strip() for item in value.split(",") if item.strip() in options]
        if picked:
            return picked
    return default


def _budget(default):
    value = _from_link("budget")
    if value is None:
        return default
    try:
        top = float(value)
    except ValueError:
        return default
    top = round(min(max(top, 3.0), 200.0) * 2) / 2
    return (3.0, top)


linked = _from_link("car_type") is not None

st.markdown('<div class="section-title">Tell us what you need</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="section-sub">Answer a few questions. Defaults are fine if you are unsure.</div>',
    unsafe_allow_html=True,
)

if linked:
    st.info("Your brief from the website is filled in. Check it, then click Get my recommendations.")

with st.form("car_search"):

    st.markdown('<div class="step-head"><span class="step-num">1</span>Vehicle and budget</div>', unsafe_allow_html=True)
    row1 = st.columns(3)
    with row1[0]:
        car_type = st.selectbox("Car type", CAR_TYPES, index=_index("car_type", CAR_TYPES, 0))
    with row1[1]:
        budget = st.slider(
            "Budget (₹ lakh, on-road)",
            min_value=3.0, max_value=200.0, value=_budget((8.0, 20.0)), step=0.5,
        )
    with row1[2]:
        condition = st.selectbox("Condition", ["New", "Used", "Both"])

    st.markdown('<div class="step-head"><span class="step-num">2</span>Engine and performance</div>', unsafe_allow_html=True)
    row2 = st.columns(3)
    with row2[0]:
        fuel = st.multiselect("Fuel types", FUELS, default=_picks("fuel", FUELS, ["Petrol"]))
    with row2[1]:
        transmission = st.multiselect(
            "Transmission",
            TRANSMISSIONS,
            default=_picks("transmission", TRANSMISSIONS, ["Automatic"]),
        )
    with row2[2]:
        mileage = st.selectbox("Minimum mileage", MILEAGES, index=_index("mileage", MILEAGES, 2))

    st.markdown('<div class="step-head"><span class="step-num">3</span>How you will use it</div>', unsafe_allow_html=True)
    row3 = st.columns(3)
    with row3[0]:
        usage = st.selectbox("Main usage", USAGES, index=_index("usage", USAGES, 0))
    with row3[1]:
        priority = st.selectbox(
            "Top priority",
            ["Balanced", "Best mileage", "Safety", "Comfort", "Performance",
             "Low maintenance", "Resale value", "Features & technology"],
        )
    with row3[2]:
        location = st.text_input("City", value="Hyderabad")

    st.markdown('<div class="step-head"><span class="step-num">4</span>Anything else</div>', unsafe_allow_html=True)
    notes = st.text_area(
        "Anything else? (optional)",
        placeholder="e.g. 7 seats, sunroof, good ground clearance, low service cost",
        height=90,
    )

    submitted = st.form_submit_button("Get my recommendations", type="primary", use_container_width=True)


# ==========================================
# RESEARCH
# ==========================================

if submitted:

    if not fuel:
        st.error("Please choose at least one fuel type.")
    elif not transmission:
        st.error("Please choose at least one transmission type.")
    elif not location.strip():
        st.error("Please enter your city.")
    else:
        needs = f"""
        MARKET: India (on-road prices in {location.strip()})

        CAR TYPE: {car_type}
        BUDGET (ON-ROAD): ₹{budget[0]} lakh to ₹{budget[1]} lakh
        CONDITION: {condition}
        FUEL TYPES: {', '.join(fuel)}
        TRANSMISSION: {', '.join(transmission)}
        MINIMUM MILEAGE: {mileage}
        MAIN USAGE: {usage}
        TOP PRIORITY: {priority}
        ADDITIONAL NOTES: {notes or 'None'}

        Research vehicles available in the Indian market.
        Do not invent prices or specifications.
        """

        if st.session_state.get("searches", 0) >= MAX_SEARCHES_PER_VISIT:
            st.warning(
                f"You have used your {MAX_SEARCHES_PER_VISIT} searches for this visit. "
                "Please come back later."
            )
        else:
            st.session_state.pop("car_data", None)
            st.session_state.pop("raw_result", None)

            try:
                with st.spinner("Researching current prices and specifications..."):
                    payload = research_cars(needs)

                st.session_state["searches"] = st.session_state.get("searches", 0) + 1
                if "data" in payload:
                    st.session_state["car_data"] = CarRecommendations.model_validate(payload["data"])
                else:
                    st.session_state["raw_result"] = payload["raw"]

            except Exception as error:
                message = str(error)
                print("Search failed:", message)  # full detail stays in the server log, not on the page
                if "503" in message:
                    st.error("The AI service is busy right now. Please try again in a few minutes.")
                elif "429" in message:
                    st.error("Usage limit reached for now. Please try again later.")
                else:
                    st.error("We could not complete the search. Please try again.")


# ==========================================
# RESULTS
# ==========================================

if "car_data" in st.session_state:

    data = st.session_state["car_data"]
    cars = data.recommendations

    st.divider()
    st.markdown('<div class="section-title">Your recommendations</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="summary-box">{data.summary}</div>', unsafe_allow_html=True)
    st.markdown(
        f'<div class="result-meta">Showing {len(cars)} recommendation(s) for {location.strip() or "your city"}. '
        'Prices are estimates; confirm with the dealer before buying.</div>',
        unsafe_allow_html=True,
    )
    st.write("")

    if cars:
        columns = st.columns(min(3, len(cars)))
        for index, car in enumerate(cars):
            with columns[index]:
                with st.container(border=True):
                    photos = get_car_photos(car.car_name)
                    if photos:
                        st.image(photos[0], use_container_width=True)
                    st.markdown(f'<div class="car-name">{car.car_name}</div>', unsafe_allow_html=True)
                    st.markdown(
                        f'<span class="car-tag">{car.fuel_type}</span>'
                        f'<span class="car-tag">{car.transmission}</span>',
                        unsafe_allow_html=True,
                    )
                    st.metric("Ex-showroom", car.ex_showroom_price)
                    st.metric("Estimated on-road", car.on_road_price)
                    st.markdown(f"**Mileage:** {car.mileage}")
                    st.markdown(f"**Best for:** {car.best_for}")

                    if len(photos) > 1:
                        with st.expander(f"More photos ({len(photos) - 1})"):
                            gallery = st.columns(2)
                            for position, url in enumerate(photos[1:]):
                                with gallery[position % 2]:
                                    st.image(url, use_container_width=True)

                    with st.expander("Pros"):
                        for item in car.pros:
                            st.markdown(f"- {item}")
                    with st.expander("Cons"):
                        for item in car.cons:
                            st.markdown(f"- {item}")
                    with st.expander("Sources"):
                        for url in car.source_urls:
                            st.markdown(f"- [{url}]({url})")

        st.markdown('<div class="section-title" style="margin-top:28px;">Side-by-side</div>', unsafe_allow_html=True)
        comparison = pd.DataFrame([
            {
                "Car": car.car_name,
                "Ex-showroom": car.ex_showroom_price,
                "On-road": car.on_road_price,
                "Mileage": car.mileage,
                "Fuel": car.fuel_type,
                "Transmission": car.transmission,
            }
            for car in cars
        ])
        st.dataframe(comparison, use_container_width=True, hide_index=True)

    if data.verification_note:
        st.markdown(f'<div class="note-box">⚠️ {data.verification_note}</div>', unsafe_allow_html=True)

elif "raw_result" in st.session_state:

    st.divider()
    st.markdown('<div class="section-title">Your recommendations</div>', unsafe_allow_html=True)
    st.markdown(st.session_state["raw_result"])


# ==========================================
# FOOTER
# ==========================================

st.markdown(
    '<div class="footer">'
    'Tech Savvy AI Car Advisor provides guidance based on publicly available information. '
    'Prices vary by city, dealer and time. Verify details with the dealer before buying.'
    '</div>',
    unsafe_allow_html=True,
)
