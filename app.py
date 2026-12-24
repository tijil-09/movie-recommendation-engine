from html import escape

import streamlit as st

import recommender

st.set_page_config(page_title="NextPick | Recommendations", page_icon="🎬", layout="wide")

# Cover colour for each first-listed genre: (background, text)
COVERS = {
    "scifi": ("#1F2A7A", "#E4E8FF"), "comedy": ("#FFC94D", "#3A2600"),
    "drama": ("#7A2048", "#FFE3EE"), "thriller": ("#16323A", "#CDF3EE"),
    "action": ("#C8372D", "#FFF0EC"), "animation": ("#2E9FD8", "#04263A"),
    "horror": ("#2B1D3F", "#E9DCFF"), "fantasy": ("#1E6B4F", "#E0F8EC"),
    "crime": ("#3D2C2C", "#FBE9E4"), "music": ("#8A5CD6", "#FFFFFF"),
    "romance": ("#D6457A", "#FFF0F5"),
}
NAMES = {"scifi": "Sci-fi"}

CSS = """<style>
.block-container{max-width:1120px;padding-top:4.5rem}
.stApp{background:radial-gradient(900px 420px at 85% -5%,#E6E4FF 0,transparent 70%),#F8F9FD}
.brand{font-weight:800;font-size:1.05rem;color:#3B3FE4}
.head{font-size:clamp(2.1rem,5vw,3.6rem);line-height:1.04;font-weight:800;letter-spacing:-.035em;color:#15173A;margin:.6rem 0 .7rem}
.sub{color:#585C7E;font-size:1.08rem;max-width:56ch;margin-bottom:1rem}
.picked{display:flex;gap:20px;align-items:center;background:#fff;border:1px solid #E5E7F2;border-radius:22px;padding:18px;margin:14px 0 6px;box-shadow:0 18px 40px -28px #2A2D7A66}
.picked .cover{width:92px;flex:none;font-size:.85rem;padding:10px 10px 10px 14px}
.picked h3{margin:0;padding:0;color:#15173A;font-size:1.5rem}
.picked p{margin:4px 0 0;color:#585C7E}
.section{font-size:1.35rem;font-weight:700;color:#15173A;margin:22px 0 14px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(210px,44%),1fr));gap:26px 22px}
.cover{aspect-ratio:2/3;border-radius:6px 14px 14px 6px;padding:18px 16px 16px 24px;display:flex;flex-direction:column;justify-content:space-between;position:relative;overflow:hidden;box-shadow:0 20px 30px -20px #15173A99;font-weight:800;line-height:1.1}
.cover:before{content:"";position:absolute;left:8px;top:0;bottom:0;width:2px;background:currentColor;opacity:.25}
.cover:after{content:"";position:absolute;width:150%;aspect-ratio:1;border:22px solid currentColor;border-radius:50%;opacity:.09;right:-85%;bottom:-25%}
.grid .cover{font-size:clamp(1.05rem,3.6vw,1.45rem);overflow-wrap:anywhere}
.cover span{font-size:.8rem;font-weight:600;opacity:.8}
.meta{padding:12px 2px 0}
.row{display:flex;justify-content:space-between;font-size:.88rem;color:#585C7E}
.row b{color:#3B3FE4}
.bar{height:5px;border-radius:9px;background:#E6E7F3;margin:5px 0 10px}
.bar i{display:block;height:100%;border-radius:9px;background:#3B3FE4}
.why{font-size:.88rem;color:#41456A;line-height:1.45}
.foot{margin-top:42px;padding-top:16px;border-top:1px solid #E5E7F2;color:#6A6E8E;font-size:.88rem}
</style>"""


@st.cache_resource
def get_engine():
    return recommender.load()


def genre_name(g):
    return NAMES.get(g, g.capitalize())


def cover(title, genres):
    first = genres.split()[0]
    bg, fg = COVERS.get(first, ("#3B3FE4", "#FFFFFF"))
    return (f"<div class='cover' style='background:{bg};color:{fg}'>"
            f"<div>{escape(title)}</div><span>{escape(genre_name(first))}</span></div>")


def reason(picked, other):
    """Explain a match using the genres and keywords both titles share."""
    theirs = set(f"{other.genres} {other.keywords}".split())
    shared = [w for w in dict.fromkeys(f"{picked.genres} {picked.keywords}".split()) if w in theirs]
    if not shared:
        return "Shares related wording with your pick."
    return "Both have: " + ", ".join(genre_name(w).lower() for w in shared[:4])


st.html(CSS)
st.html("<div class='brand'>NextPick</div>"
        "<div class='head'>Find your next movie</div>"
        "<div class='sub'>Choose a movie you liked. NextPick finds the closest matches "
        "and shows what they have in common.</div>")

engine = get_engine()
a, b = st.columns([3, 1], gap="large")
title = a.selectbox("A movie you enjoyed", sorted(engine.df["title"]))
n = b.slider("Number of picks", 3, 8, 4)

picked = engine.df[engine.df["title"] == title].iloc[0]
tags = ", ".join(genre_name(g) for g in picked.genres.split())
st.html(f"<div class='picked'>{cover(picked.title, picked.genres)}<div>"
        f"<h3>{escape(picked.title)}</h3><p>{escape(tags)}</p>"
        f"<p>Themes: {escape(', '.join(picked.keywords.split()))}</p></div></div>")

results = engine.recommend(title, n)
if results.empty:
    st.info("No close matches for this title. Try another movie.")
else:
    cards = "".join(
        f"<div>{cover(r.title, r.genres)}<div class='meta'>"
        f"<div class='row'>Similarity<b>{r.score:.0%}</b></div>"
        f"<div class='bar'><i style='width:{r.score:.0%}'></i></div>"
        f"<div class='why'>{escape(reason(picked, r))}</div></div></div>"
        for r in results.itertuples())
    st.html(f"<div class='section'>Because you liked {escape(title)}</div><div class='grid'>{cards}</div>")

st.html("<div class='foot'>Built by Tijil Choudhary with Python, scikit-learn (TF-IDF and cosine "
        "similarity) and Streamlit.</div>")
