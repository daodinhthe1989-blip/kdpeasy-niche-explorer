import io
import random
from typing import List, Dict

import pandas as pd
import streamlit as st

from niches_data import NICHES, CATEGORIES

# ═══════════════════════════════════════════════════════════════════
# 🔐 SECURITY SETTINGS
# ═══════════════════════════════════════════════════════════════════
APP_PASSWORD = "KDPGIFT2026"
BRAND_NAME = "KDPEasy Studio"
TOOL_NAME = "Niche Explorer"
WELCOME_MESSAGE = "Welcome, VIP Creator!"
# ═══════════════════════════════════════════════════════════════════

# ═══════════════════════════════════════════════════════════════════
# 💡 Niche Combinator options
# ═══════════════════════════════════════════════════════════════════
COMBO_CATEGORIES = {
    "🖼️ Picture Book":         "picture book",
    "🎨 Coloring Book":         "coloring book",
    "📕 Novel / Chapter Book":  "novel",
    "📓 Journal / Planner":     "journal",
    "📗 Activity Book":         "activity book",
    "📘 Non-fiction / How-to":  "how-to guide",
    "📚 Educational Workbook":  "educational workbook",
}

COMBO_AUDIENCES = {
    "👶 Preschool (3-5)":       "preschool",
    "🧒 Early elementary (6-8)":"early elementary kids",
    "👦 Middle grade (9-12)":   "middle grade kids",
    "🧑 Teens (13-17)":         "teens",
    "🧑‍🦰 Young adults (18-30)": "young adult",
    "👩 Adult women 30-50":     "adult women",
    "👨 Adult men 30-50":       "adult men",
    "👴 Seniors (50+)":         "seniors",
}

COMBO_THEMES = {
    "🌙 Cozy & bedtime":         "cozy bedtime",
    "🗡️ Adventure & quest":      "adventure",
    "💝 Emotional SEL":          "emotional social learning",
    "🧚 Fantasy & magical":       "fantasy magical",
    "🌿 Nature & botanical":     "nature botanical",
    "🐾 Animal characters":      "animal characters",
    "❤️ Romance":                "romance",
    "🔍 Mystery":                "mystery",
    "🎨 Whimsical & dreamy":     "whimsical",
    "📜 Vintage & classic":      "vintage",
    "🌟 Wellness & mindful":     "wellness mindful",
    "💰 Business & finance":     "business finance",
    "🍞 Cooking & baking":       "cooking",
    "💪 Fitness & health":       "fitness health",
}

COMBO_SEASONS = {
    "🗓️ Evergreen":             "evergreen",
    "🎄 Christmas & winter":     "Christmas winter",
    "🎃 Halloween & autumn":     "Halloween autumn",
    "🐣 Easter & spring":        "Easter spring",
    "☀️ Summer break":           "summer",
    "🍂 Back to school":         "back-to-school",
    "💕 Valentine's Day":        "Valentine's",
    "🦃 Thanksgiving":           "Thanksgiving",
}

st.set_page_config(
    page_title=f"{BRAND_NAME} — {TOOL_NAME}",
    page_icon="🔍",
    layout="wide",
)

CUSTOM_CSS = """
<style>
    .main > div { padding-top: 2rem; }
    .stApp { background: linear-gradient(135deg, #f5f7fa 0%, #e8ecf3 100%); }
    .block-container { max-width: 1300px; }
    h1 { color: #1f2937; font-weight: 700; }
    h2, h3 { color: #1f2937; }
    .stButton>button {
        background-color: #4f46e5;
        color: white;
        border: none;
        border-radius: 8px;
        padding: 0.5rem 1rem;
        font-weight: 600;
    }
    .stButton>button:hover { background-color: #4338ca; color: white; }
    .stDownloadButton>button {
        background-color: #10b981;
        color: white;
        border: none;
        border-radius: 8px;
        padding: 0.6rem 1.4rem;
        font-weight: 700;
    }
    .stDownloadButton>button:hover { background-color: #059669; color: white; }
    .niche-card {
        background: white;
        border: 1px solid #e5e7eb;
        border-radius: 10px;
        padding: 1rem 1.2rem;
        margin-bottom: 0.7rem;
        box-shadow: 0 1px 3px rgba(0,0,0,0.04);
    }
    .niche-card h4 { margin: 0 0 0.4rem 0; font-size: 1rem; color: #1f2937; }
    .niche-card .cat  { color: #4f46e5; font-size: 0.8rem; font-weight: 600; }
    .niche-card .sub  { color: #6b7280; font-size: 0.85rem; margin-bottom: 0.4rem; }
    .niche-card .why  { color: #374151; font-size: 0.9rem; font-style: italic; margin-top: 0.4rem; }
    .niche-card .comp { color: #9ca3af; font-size: 0.85rem; margin-top: 0.4rem; }
    .badge {
        display: inline-block;
        padding: 2px 8px;
        border-radius: 6px;
        font-size: 0.8rem;
        font-weight: 600;
        margin-right: 5px;
    }
    .info-card {
        background: white;
        padding: 1rem 1.2rem;
        border-radius: 10px;
        border-left: 4px solid #4f46e5;
        margin-bottom: 1rem;
    }
    .gift-card {
        background: linear-gradient(135deg, #fef3c7 0%, #fde68a 100%);
        padding: 1rem 1.2rem;
        border-radius: 10px;
        border-left: 4px solid #f59e0b;
        margin-bottom: 1rem;
        color: #78350f;
    }
    .warn-card {
        background: linear-gradient(135deg, #fee2e2 0%, #fecaca 100%);
        padding: 1rem 1.2rem;
        border-radius: 10px;
        border-left: 4px solid #dc2626;
        margin-bottom: 1rem;
        color: #7f1d1d;
    }
    .login-card {
        background: white;
        padding: 2.5rem 2rem;
        border-radius: 16px;
        box-shadow: 0 10px 40px rgba(0,0,0,0.08);
        max-width: 480px;
        margin: 3rem auto;
        text-align: center;
    }
    .login-card h2 { color: #1f2937; margin-bottom: 0.5rem; }
    .login-card .brand {
        color: #4f46e5;
        font-weight: 700;
        letter-spacing: 0.5px;
        text-transform: uppercase;
        font-size: 0.85rem;
        margin-bottom: 1rem;
    }
</style>
"""
st.markdown(CUSTOM_CSS, unsafe_allow_html=True)


# ═══════════════════════════════════════════════════════════════════
# 🔐 Password gate
# ═══════════════════════════════════════════════════════════════════
def check_password() -> bool:
    if st.session_state.get("auth_ok"):
        return True

    st.markdown(
        f"""
        <div class="login-card">
            <div class="brand">{BRAND_NAME} · 🎁 Free VIP Gift</div>
            <h2>🔍 {TOOL_NAME}</h2>
            <p style="color:#6b7280;margin-bottom:1.5rem;">
                Enter your VIP password to continue.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    with st.form("login_form"):
        pw = st.text_input("Password", type="password",
                           label_visibility="collapsed",
                           placeholder="Enter password…")
        ok = st.form_submit_button("🔓 Unlock", use_container_width=True)

    if ok:
        if pw == APP_PASSWORD:
            st.session_state.auth_ok = True
            st.rerun()
        else:
            st.error("❌ Wrong password. Please try again.")
    return False


if not check_password():
    st.stop()


# ═══════════════════════════════════════════════════════════════════
# Header + logout
# ═══════════════════════════════════════════════════════════════════
hl, hr = st.columns([5, 1])
with hl:
    st.markdown(
        f"<h1>🔍 {TOOL_NAME}  "
        f"<span style='color:#f59e0b;font-size:1rem;'>🎁 VIP gift</span></h1>"
        f"<p style='color:#6b7280;margin-top:-0.5rem;'>"
        f"{BRAND_NAME} — {WELCOME_MESSAGE}  •  {len(NICHES)} curated niches "
        f"across {len(CATEGORIES)} categories</p>",
        unsafe_allow_html=True,
    )
with hr:
    st.write("")
    if st.button("Logout", use_container_width=True):
        for k in list(st.session_state.keys()):
            del st.session_state[k]
        st.rerun()


# ═══════════════════════════════════════════════════════════════════
# Honest positioning banner (shown once per session)
# ═══════════════════════════════════════════════════════════════════
if not st.session_state.get("intro_dismissed"):
    st.markdown(
        '<div class="info-card">'
        "💡 <b>How to use this tool honestly:</b> the 300 niches inside are "
        "hand-curated as of July 2026 — think of them as a <b>starting point</b>, "
        "not real-time Amazon data. Always double-check the current "
        "competition on Amazon before publishing. See Tab 4 for the exact "
        "verification workflow."
        "</div>",
        unsafe_allow_html=True,
    )


# ═══════════════════════════════════════════════════════════════════
# Session state
# ═══════════════════════════════════════════════════════════════════
if "favorites" not in st.session_state:
    st.session_state.favorites: List[str] = []


def toggle_favorite(niche_name: str):
    favs = st.session_state.favorites
    if niche_name in favs:
        favs.remove(niche_name)
    else:
        favs.append(niche_name)


def badge_html(kind: str, value: str) -> str:
    color_map = {
        "🟢 LOW":  ("#dcfce7", "#166534"),
        "🟡 MED":  ("#fef3c7", "#854d0e"),
        "🔴 HIGH": ("#fee2e2", "#991b1b"),
    }
    label = f"{'🟢' if value == 'LOW' else '🟡' if value == 'MED' else '🔴'} {value}"
    bg, fg = color_map.get(label, ("#e5e7eb", "#374151"))
    prefix = "Comp:" if kind == "comp" else "Demand:"
    return f'<span class="badge" style="background:{bg};color:{fg};">{prefix} {label}</span>'


def render_niche_card(niche: Dict, key_prefix: str):
    niche_name = niche["name"]
    is_fav = niche_name in st.session_state.favorites

    with st.container():
        c1, c2 = st.columns([5, 1])
        with c1:
            st.markdown(
                f'<div class="niche-card">'
                f'<div class="cat">{niche["category"]} · {niche["sub_niche"]}</div>'
                f'<h4>{niche["emoji"]} {niche_name}</h4>'
                f'{badge_html("comp", niche["competition"])}'
                f'{badge_html("demand", niche["demand"])}'
                f'<span class="badge" style="background:#eef2ff;color:#4f46e5;">'
                f'💰 {niche["price"]}</span>'
                f'<div class="why">💡 {niche["why_it_sells"]}</div>'
                f'<div class="comp">📚 Top comp on Amazon: <b>{niche["top_comp"]}</b></div>'
                f'</div>',
                unsafe_allow_html=True,
            )
        with c2:
            label = "⭐ Saved" if is_fav else "☆ Save"
            if st.button(label, key=f"{key_prefix}_{niche_name}",
                          use_container_width=True):
                toggle_favorite(niche_name)
                st.rerun()


# ═══════════════════════════════════════════════════════════════════
# UI — 4 tabs
# ═══════════════════════════════════════════════════════════════════
tab1, tab2, tab3, tab4 = st.tabs([
    "🔍 Browse & Filter",
    "💡 Niche Combinator",
    "⭐ My Favorites",
    "📖 How to Research",
])


# ═══════════════════════════════════════════════════════════════════
# TAB 1 — Browse & Filter
# ═══════════════════════════════════════════════════════════════════
with tab1:
    with st.sidebar:
        st.markdown("### 🔍 Filters")
        f_category = st.multiselect("Category", CATEGORIES,
                                     default=[], key="f_cat")
        f_comp = st.multiselect(
            "Competition", ["🟢 LOW", "🟡 MED", "🔴 HIGH"],
            default=[], key="f_comp",
        )
        f_demand = st.multiselect(
            "Demand", ["🟢 LOW", "🟡 MED", "🔴 HIGH"],
            default=[], key="f_demand",
        )
        f_search = st.text_input(
            "Search keywords",
            placeholder="e.g. bedtime, dragon, cozy…",
            key="f_search",
        )

        st.markdown("---")
        st.caption(f"**{len(NICHES)}** niches in library.")

    def matches(niche: Dict) -> bool:
        if f_category and niche["category"] not in f_category:
            return False
        comp_label = f"{'🟢' if niche['competition'] == 'LOW' else '🟡' if niche['competition'] == 'MED' else '🔴'} {niche['competition']}"
        if f_comp and comp_label not in f_comp:
            return False
        demand_label = f"{'🟢' if niche['demand'] == 'LOW' else '🟡' if niche['demand'] == 'MED' else '🔴'} {niche['demand']}"
        if f_demand and demand_label not in f_demand:
            return False
        if f_search:
            q = f_search.lower()
            hay = " ".join([
                niche["name"].lower(),
                niche["sub_niche"].lower(),
                niche["category"].lower(),
                niche["keywords"].lower(),
                niche["why_it_sells"].lower(),
            ])
            if q not in hay:
                return False
        return True

    filtered = [n for n in NICHES if matches(n)]

    st.markdown(f"### Showing **{len(filtered)}** niche{'s' if len(filtered) != 1 else ''}")

    if not filtered:
        st.info("👈 No niches match your filters. Try relaxing the filters in the sidebar.")
    else:
        # Sort by demand HIGH → MED → LOW, then competition LOW → MED → HIGH (hidden gems first)
        demand_order = {"HIGH": 0, "MED": 1, "LOW": 2}
        comp_order = {"LOW": 0, "MED": 1, "HIGH": 2}
        filtered_sorted = sorted(
            filtered,
            key=lambda n: (demand_order[n["demand"]], comp_order[n["competition"]]),
        )

        for i, n in enumerate(filtered_sorted[:50]):
            render_niche_card(n, f"browse_{i}")

        if len(filtered_sorted) > 50:
            st.caption(f"Showing first 50 of {len(filtered_sorted)}. Refine filters for narrower results.")


# ═══════════════════════════════════════════════════════════════════
# TAB 2 — Niche Combinator
# ═══════════════════════════════════════════════════════════════════
with tab2:
    st.markdown("### Generate fresh niche ideas from your criteria")
    st.caption("Not from the library — smart template-based ideas. Perfect for brainstorming a new angle.")

    cc1, cc2 = st.columns(2)
    with cc1:
        cb_cat = st.selectbox("Book category", list(COMBO_CATEGORIES.keys()),
                              index=0, key="cb_cat")
        cb_aud = st.selectbox("Target audience", list(COMBO_AUDIENCES.keys()),
                              index=2, key="cb_aud")
    with cc2:
        cb_theme = st.selectbox("Theme / vibe", list(COMBO_THEMES.keys()),
                                 index=0, key="cb_theme")
        cb_season = st.selectbox("Season", list(COMBO_SEASONS.keys()),
                                  index=0, key="cb_season")

    if st.button("💡 Generate 12 niche ideas", use_container_width=True):
        cat_frag = COMBO_CATEGORIES[cb_cat]
        aud_frag = COMBO_AUDIENCES[cb_aud]
        theme_frag = COMBO_THEMES[cb_theme]
        season_frag = COMBO_SEASONS[cb_season]

        random.seed(hash((cat_frag, aud_frag, theme_frag, season_frag)))

        title_seeds = [
            "The Little", "Adventures of", "Beyond the",
            "Whispers of", "Journey to", "The Secret of",
            "Under the", "Through the", "Ember and the",
            "The Tiny", "Where the", "Once Upon a",
        ]

        object_seeds = [
            "Lantern", "Moon", "Forest", "Garden",
            "Sky", "River", "Mountain", "Cottage",
            "Meadow", "Kingdom", "Library", "Village",
            "Cloud", "Star", "Dream", "Whisper",
        ]

        modifier_seeds = [
            "Enchanted", "Cozy", "Sleepy", "Brave",
            "Kind", "Wandering", "Magical", "Golden",
            "Silver", "Whispering", "Glowing", "Hidden",
        ]

        ideas = []
        for _ in range(12):
            seed_choice = random.random()
            title_start = random.choice(title_seeds)
            modifier = random.choice(modifier_seeds)
            obj = random.choice(object_seeds)

            if seed_choice < 0.33:
                title = f"{title_start} {modifier} {obj}"
            elif seed_choice < 0.66:
                title = f"The {modifier} {obj} and the {random.choice(object_seeds)}"
            else:
                title = f"{modifier} {obj}: A {theme_frag.title()} {cat_frag.title()} for {aud_frag.title()}"

            note = f"{theme_frag.capitalize()} {cat_frag} for {aud_frag}"
            if season_frag != "evergreen":
                note += f" · {season_frag} angle"

            ideas.append({"title": title, "note": note})

        st.markdown("#### 💡 Fresh Ideas")
        for i, idea in enumerate(ideas, 1):
            st.markdown(
                f'<div class="niche-card">'
                f'<div class="cat">Idea #{i}</div>'
                f'<h4>{idea["title"]}</h4>'
                f'<div class="sub">{idea["note"]}</div>'
                f'</div>',
                unsafe_allow_html=True,
            )

        st.markdown(
            '<div class="warn-card" style="margin-top:1rem;">'
            "⚠️ <b>These are AI-style suggestions</b>, not verified niches. "
            "Before you publish, always check current Amazon competition + "
            "demand for the exact keyword you'd use in your book title."
            "</div>",
            unsafe_allow_html=True,
        )
    else:
        st.info("👆 Pick your options, then click Generate to get 12 fresh niche ideas.")


# ═══════════════════════════════════════════════════════════════════
# TAB 3 — My Favorites
# ═══════════════════════════════════════════════════════════════════
with tab3:
    favs = st.session_state.favorites
    st.markdown(f"### ⭐ Your saved niches — {len(favs)}")

    if not favs:
        st.info("You haven't saved any niches yet. Click ⭐ Save on any card in Browse & Filter.")
    else:
        # Build DataFrame for export
        rows = []
        for n in NICHES:
            if n["name"] in favs:
                rows.append({
                    "Category": n["category"],
                    "Niche": n["name"],
                    "Sub-niche": n["sub_niche"],
                    "Competition": n["competition"],
                    "Demand": n["demand"],
                    "Suggested Price": n["price"],
                    "Top Amazon Comp": n["top_comp"],
                    "Why It Sells": n["why_it_sells"],
                })
        df = pd.DataFrame(rows)

        c1, c2 = st.columns([1, 3])
        with c1:
            csv = df.to_csv(index=False).encode("utf-8")
            st.download_button(
                "⬇️ Download CSV",
                data=csv,
                file_name="my-kdp-niches.csv",
                mime="text/csv",
                use_container_width=True,
            )
        with c2:
            st.caption("Export your favorites → use as a publishing roadmap or research list.")

        st.dataframe(df, use_container_width=True, hide_index=True)

        st.markdown("---")
        st.markdown("#### Individual cards (click ⭐ Saved to un-save)")
        for i, name in enumerate(favs):
            match = [n for n in NICHES if n["name"] == name]
            if match:
                render_niche_card(match[0], f"fav_{i}")


# ═══════════════════════════════════════════════════════════════════
# TAB 4 — How to Research
# ═══════════════════════════════════════════════════════════════════
with tab4:
    st.markdown("### 5-step Amazon verification workflow")
    st.caption("Every niche in this library was hand-curated as of July 2026 — but the Amazon market shifts weekly. Always run this 5-step check before you commit to a book.")

    steps = [
        {
            "title": "1️⃣ Search the exact niche keyword on Amazon",
            "body": "Go to amazon.com, type the niche keyword into the Books department. "
                    "Example: for **'Sleepy Forest Animals Bedtime'**, search: "
                    "*sleepy forest animals bedtime*. This shows you the direct competition.",
        },
        {
            "title": "2️⃣ Count the number of results",
            "body": "Scroll to the top of results. Look for **'over X,000 results'**. "
                    "Rule of thumb:\n\n"
                    "- **Under 1,000 results** → very low competition (hidden gem)\n"
                    "- **1,000–5,000** → workable niche for a new book\n"
                    "- **5,000–20,000** → competitive, need unique angle\n"
                    "- **20,000+** → saturated, skip unless strong brand",
        },
        {
            "title": "3️⃣ Check the top 3 books' BSR (Best Seller Rank)",
            "body": "Click each of the top 3 books. Scroll to **Product Details** → "
                    "look for **Best Sellers Rank**. Guide:\n\n"
                    "- **Under 50,000 BSR** → strong demand, hot niche\n"
                    "- **50,000–200,000** → moderate demand, workable\n"
                    "- **Over 500,000** → low demand, likely not worth it",
        },
        {
            "title": "4️⃣ Analyze cover styles + review counts",
            "body": "Are the top 3 covers **professional or DIY**? "
                    "Do they have **50+ reviews** or almost none?\n\n"
                    "- Pro covers + many reviews = **strong existing readers** = high demand\n"
                    "- DIY covers + few reviews = **market wide open** for a professional entry",
        },
        {
            "title": "5️⃣ Decide go / no-go",
            "body": "**Go criteria:**\n"
                    "- Under 5,000 results\n"
                    "- Top 3 BSR under 200,000\n"
                    "- Top comp titles have DIY covers or fewer than 30 reviews\n\n"
                    "**No-go criteria:**\n"
                    "- Over 20,000 results\n"
                    "- Top 3 BSR over 500,000\n"
                    "- Top comp titles are traditional publishers (Random House, Scholastic)",
        },
    ]

    for step in steps:
        st.markdown(
            f'<div class="niche-card" style="padding:1.2rem 1.4rem;">'
            f'<h4>{step["title"]}</h4>'
            f'<div style="color:#374151;font-size:0.95rem;line-height:1.5;">'
            f'{step["body"].replace(chr(10), "<br>")}'
            f'</div>'
            f'</div>',
            unsafe_allow_html=True,
        )

    st.markdown(
        '<div class="gift-card" style="margin-top:1.5rem;">'
        "💡 <b>Pro tip:</b> Use this library to shortlist 10-20 candidate niches, "
        "then run the 5-step check on your top 3. That way you invest research "
        "time only in niches worth exploring. Save the ones that pass as favourites!"
        "</div>",
        unsafe_allow_html=True,
    )


# ═══════════════════════════════════════════════════════════════════
# Footer
# ═══════════════════════════════════════════════════════════════════
st.markdown("---")
st.markdown(
    f"<div style='text-align:center;color:#9ca3af;font-size:0.85rem;'>"
    f"{BRAND_NAME} — {TOOL_NAME} 🎁  •  "
    f"Made with ❤️ for KDP creators  •  Data curated July 2026"
    f"</div>",
    unsafe_allow_html=True,
)
