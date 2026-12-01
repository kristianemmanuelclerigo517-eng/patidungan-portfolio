
import streamlit as st
from pathlib import Path

st.set_page_config(
    page_title="Leo Anne G. Patidungan",
    page_icon="✦",
    layout="wide"
)

BASE_DIR = Path(__file__).resolve().parent
IMAGE_DIR = BASE_DIR / "images"

# ---------------- DESIGN ----------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;500;600;700&family=Cormorant+Garamond:wght@500;600;700&display=swap');

.stApp {
    background: #111116;
    color: #EAE7F0;
    font-family: 'Space Grotesk', sans-serif;
}

header, footer {visibility:hidden;}

.block-container {
    max-width: 1250px;
    padding-top: 2rem;
    padding-bottom: 4rem;
}

h1, h2, h3 {
    color: #F1EDF7 !important;
    font-family: 'Cormorant Garamond', serif !important;
}

p {
    color: #AAA6B5;
    line-height: 1.85;
}

[data-testid="stSidebar"] {
    background: #191820;
    border-right: 1px solid #302C3A;
}

[data-testid="stSidebar"] * {
    color: #EAE7F0;
}

[data-testid="stRadio"] > div {
    gap: 8px;
}

[data-testid="stRadio"] label {
    background: #1C1A24;
    border: 1px solid #343040;
    padding: 10px 15px;
    border-radius: 5px;
}

.hero {
    background: linear-gradient(120deg, #292335, #17151E 70%);
    border: 1px solid #494054;
    padding: 55px;
    border-radius: 9px;
    margin-bottom: 30px;
}

.hero .overline {
    color: #B9A2E2;
    font-size: 10px;
    letter-spacing: 4px;
    font-weight: 700;
}

.hero h1 {
    font-family: 'Cormorant Garamond', serif !important;
    font-size: clamp(42px, 6vw, 76px) !important;
    line-height: 1;
    margin: 20px 0;
}

.hero p {
    max-width: 650px;
    color: #C3BDCC;
}

.hero-symbol {
    font-size: 65px;
    text-align: right;
    color: #B9A2E2;
}

.eyebrow {
    color: #B9A2E2;
    letter-spacing: 3px;
    font-size: 10px;
    font-weight: 700;
    text-transform: uppercase;
}

.section-title {
    font-family: 'Cormorant Garamond', serif;
    font-size: 43px;
    color: #F1EDF7;
    margin: 8px 0 15px 0;
}

.panel {
    background: #1C1A24;
    border: 1px solid #343040;
    border-radius: 8px;
    padding: 25px;
    margin-bottom: 17px;
    min-height: 170px;
}

.panel h3 {
    font-size: 26px;
    margin-bottom: 10px;
}

.panel p {
    font-size: 13px;
}

.number {
    color: #B9A2E2;
    font-size: 11px;
    letter-spacing: 2px;
}

.quote {
    background: #30283D;
    border-left: 4px solid #B9A2E2;
    padding: 30px;
    margin: 30px 0;
    color: #F0EAF8;
    font-family: 'Cormorant Garamond', serif;
    font-size: 28px;
}

.quote small {
    display: block;
    font-family: 'Space Grotesk', sans-serif;
    color: #B9A2E2;
    font-size: 10px;
    letter-spacing: 3px;
    margin-top: 15px;
}

.tag {
    display: inline-block;
    background: #30283D;
    color: #D3C2F0;
    border: 1px solid #55476B;
    border-radius: 20px;
    padding: 7px 13px;
    margin: 4px;
    font-size: 11px;
}

.footer {
    border-top: 1px solid #343040;
    padding-top: 20px;
    margin-top: 60px;
    font-size: 10px;
    letter-spacing: 3px;
    color: #777180;
}

div.stButton > button {
    background: #766092;
    border: 1px solid #766092;
    color: white;
    border-radius: 5px;
}

div.stButton > button:hover {
    background: #B9A2E2;
    color: #111116;
}

hr {
    border-color: #343040 !important;
}
</style>
""", unsafe_allow_html=True)


# ---------------- IMAGE FUNCTION ----------------
def show_image(filename, caption=None):
    path = IMAGE_DIR / filename

    if path.exists():
        st.image(str(path), use_container_width=True)
        if caption:
            st.caption(caption)
    else:
        st.markdown(f"""
        <div style="
            min-height:190px;
            background:#25212F;
            border:1px solid #494054;
            border-radius:8px;
            display:flex;
            align-items:center;
            justify-content:center;
            text-align:center;
            padding:20px;
            color:#B9A2E2;">
            <div>
                <div style="font-size:38px;">✦</div>
                <b>{caption or filename}</b><br>
                <small style="color:#AAA6B5;">
                Upload {filename} inside the images folder.
                </small>
            </div>
        </div>
        """, unsafe_allow_html=True)


# ---------------- HEADER ----------------
st.markdown("""
<div style="display:flex;justify-content:space-between;
align-items:center;padding-bottom:18px;
border-bottom:1px solid #343040;margin-bottom:25px;">
    <div style="font-size:20px;font-weight:700;color:#B9A2E2;">
        L / P
    </div>
    <div style="font-size:10px;letter-spacing:3px;color:#777180;">
        PERSONAL DIGITAL ARCHIVE · 2026
    </div>
</div>
""", unsafe_allow_html=True)


# ---------------- SIDEBAR ----------------
with st.sidebar:
    st.markdown("""
    <div style="padding:15px 0 25px 0;">
        <div style="font-size:11px;letter-spacing:4px;color:#B9A2E2;">
        THE ARCHIVE
        </div>
        <h2 style="font-family:'Cormorant Garamond';
        font-size:35px;color:#F1EDF7;">
        Leo Anne
        </h2>
        <p style="font-size:12px;color:#AAA6B5;">
        Stories, interests, and ambitions.
        </p>
    </div>
    """, unsafe_allow_html=True)

    page = st.radio(
        "EXPLORE",
        [
            "HOME",
            "ABOUT ME",
            "EDUCATION",
            "ANIME",
            "MANHWA",
            "ENGINEERING"
        ],
        label_visibility="collapsed"
    )

    st.markdown("---")
    st.markdown("""
    <div style="font-size:10px;color:#777180;line-height:2;">
        ARCHIVE NO. 001<br>
        LEO ANNE G. PATIDUNGAN<br>
        NEMSU
    </div>
    """, unsafe_allow_html=True)


# ================= HOME =================
if page == "HOME":

    st.markdown("""
    <div class="hero">
        <div class="overline">WELCOME TO MY DIGITAL WORLD / 001</div>
        <h1>Leo Anne G.<br>Patidungan</h1>
        <p>
            A collection of the stories I enjoy, the interests
            that inspire me, and the knowledge I continue to build.
            This is a glimpse into my own world.
        </p>
        <div class="hero-symbol">✦ ◈ ✧</div>
    </div>
    """, unsafe_allow_html=True)

    a, b = st.columns([1.15, 0.85], gap="large")

    with a:
        st.markdown('<div class="eyebrow">PROFILE / INTRODUCTION</div>',
                    unsafe_allow_html=True)
        st.markdown('<div class="section-title">A world of imagination.</div>',
                    unsafe_allow_html=True)

        st.write("""
        I am Leo Anne G. Patidungan, someone who enjoys discovering
        stories through anime and manhwa. I appreciate the creativity,
        illustrations, characters, and different worlds that make
        every story unique.

        I also value learning and personal growth. As I continue my
        academic journey at North Eastern Mindanao State University,
        I look forward to gaining knowledge, developing new skills,
        and discovering more opportunities for the future.
        """)

        st.markdown("""
        <span class="tag">ANIME</span>
        <span class="tag">MANHWA</span>
        <span class="tag">STUDENT LIFE</span>
        <span class="tag">ENGINEERING</span>
        """, unsafe_allow_html=True)

    with b:
        show_image("profile.jpg", "Leo Anne G. Patidungan")

    st.markdown('<div class="section-title">Featured collections</div>',
                unsafe_allow_html=True)

    a, b = st.columns(2)

    with a:
        show_image("anime.jpg", "01 — Anime collection")
        st.markdown("""
        <div class="panel">
            <div class="number">COLLECTION 01</div>
            <h3>Anime Universe</h3>
            <p>Stories, animation, characters, and imaginative worlds.</p>
        </div>
        """, unsafe_allow_html=True)

    with b:
        show_image("manhwa.jpg", "02 — Manhwa collection")
        st.markdown("""
        <div class="panel">
            <div class="number">COLLECTION 02</div>
            <h3>Manhwa Library</h3>
            <p>Illustrated storytelling, creative artwork, and interesting plots.</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("""
    <div class="quote">
        "Every story opens a different world.
        Every new lesson opens another possibility."
        <small>LEO ANNE G. PATIDUNGAN</small>
    </div>
    """, unsafe_allow_html=True)


# ================= ABOUT =================
elif page == "ABOUT ME":

    st.markdown('<div class="eyebrow">PROFILE FILE / 001</div>',
                unsafe_allow_html=True)
    st.markdown('<div class="section-title">Behind the archive.</div>',
                unsafe_allow_html=True)

    a, b = st.columns([0.8, 1.2], gap="large")

    with a:
        show_image("profile.jpg", "Personal profile")

    with b:
        st.markdown("### A little about myself")

        st.write("""
        I enjoy spending my time exploring fictional worlds through
        anime and manhwa. I find it interesting how stories can
        introduce different perspectives, imaginative settings,
        and characters with unique experiences.

        Beyond entertainment, I believe that education and
        continuous learning are important parts of becoming
        a better version of myself. I want to keep improving,
        discovering new interests, and building a future filled
        with meaningful opportunities.
        """)

        st.markdown("""
        <div class="panel">
            <div class="number">PERSONAL INFORMATION</div>
            <p><b>Full Name</b><br>Leo Anne G. Patidungan</p>
            <p><b>Senior High School</b><br>Maharlika National High School</p>
            <p><b>College</b><br>North Eastern Mindanao State University (NEMSU)</p>
            <p><b>Hobbies</b><br>Watching anime and reading manhwas</p>
            <p><b>Interests</b><br>Exploring stories, creativity, and learning</p>
        </div>
        """, unsafe_allow_html=True)


# ================= EDUCATION =================
elif page == "EDUCATION":

    st.markdown('<div class="eyebrow">ACADEMIC RECORD / 002</div>',
                unsafe_allow_html=True)
    st.markdown('<div class="section-title">The learning chapters.</div>',
                unsafe_allow_html=True)

    st.write("""
    Education is a continuous process of discovering knowledge,
    improving abilities, and preparing for future opportunities.
    Each academic stage contributes to personal development and
    helps build a stronger foundation for what lies ahead.
    """)

    st.markdown("### 01 / Senior High School")

    a, b = st.columns([1, 1], gap="large")

    with a:
        show_image("school.jpg", "Maharlika National High School")

    with b:
        st.markdown("""
        <div class="panel">
            <div class="number">SECONDARY EDUCATION</div>
            <h3>Maharlika National High School</h3>
            <p>
                My senior high school journey is an important part
                of my educational background. This stage gives me
                opportunities to strengthen my academic foundation,
                develop useful skills, and gain experiences that
                contribute to my growth as a student.
            </p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("### 02 / College")

    a, b = st.columns([1, 1], gap="large")

    with a:
        st.markdown("""
        <div class="panel">
            <div class="number">HIGHER EDUCATION</div>
            <h3>North Eastern Mindanao State University</h3>
            <p>
                North Eastern Mindanao State University (NEMSU)
                is where I continue my academic journey. College
                gives me opportunities to expand my knowledge,
                become more independent, and develop skills that
                can help prepare me for future responsibilities.
                It represents a new chapter filled with learning,
                challenges, and opportunities for personal growth.
            </p>
        </div>
        """, unsafe_allow_html=True)

    with b:
        show_image("college.jpg", "North Eastern Mindanao State University")

    st.markdown("""
    <div class="quote">
        "The best investment is the knowledge
        and experience we gain along the way."
        <small>ACADEMIC JOURNEY</small>
    </div>
    """, unsafe_allow_html=True)


# ================= ANIME =================
elif page == "ANIME":

    st.markdown('<div class="eyebrow">COLLECTION 01 / ANIMATION</div>',
                unsafe_allow_html=True)
    st.markdown('<div class="section-title">The anime universe.</div>',
                unsafe_allow_html=True)

    a, b = st.columns([1.1, 0.9], gap="large")

    with a:
        st.write("""
        Anime is one of the forms of entertainment I enjoy because
        of its creative storytelling, memorable characters, and
        imaginative worlds. Different series offer different
        experiences, from exciting adventures and emotional moments
        to stories that explore friendship, determination, and growth.

        What makes anime interesting is the way animation, music,
        visual details, and storytelling come together to create
        something memorable.
        """)

        st.markdown("""
        <div class="panel">
            <div class="number">WHY I ENJOY IT</div>
            <h3>More than animation</h3>
            <p>Anime offers a variety of genres and storytelling styles
            that make every viewing experience different.</p>
        </div>
        """, unsafe_allow_html=True)

    with b:
        show_image("anime.jpg", "Anime-inspired artwork")

    st.markdown("### What makes anime special")

    a, b, c = st.columns(3)

    with a:
        st.markdown("""
        <div class="panel">
            <div class="number">01</div>
            <h3>Storytelling</h3>
            <p>Interesting plots and meaningful stories that keep viewers engaged.</p>
        </div>
        """, unsafe_allow_html=True)

    with b:
        st.markdown("""
        <div class="panel">
            <div class="number">02</div>
            <h3>Characters</h3>
            <p>Unique personalities, character development, and memorable journeys.</p>
        </div>
        """, unsafe_allow_html=True)

    with c:
        st.markdown("""
        <div class="panel">
            <div class="number">03</div>
            <h3>Creativity</h3>
            <p>Distinct art styles, imaginative settings, and visual expression.</p>
        </div>
        """, unsafe_allow_html=True)


# ================= MANHWA =================
elif page == "MANHWA":

    st.markdown('<div class="eyebrow">COLLECTION 02 / ILLUSTRATED STORIES</div>',
                unsafe_allow_html=True)
    st.markdown('<div class="section-title">Inside the manhwa library.</div>',
                unsafe_allow_html=True)

    with st.container():
        show_image("manhwa.jpg", "Manhwa and illustrated storytelling")

    st.write("""
    Reading manhwas is another hobby I enjoy because it combines
    visual artwork with engaging storytelling. The illustrations,
    character designs, and story progression make every chapter
    something to look forward to.

    Manhwa stories explore different genres, including fantasy,
    romance, action, comedy, and adventure. I enjoy how each
    series can introduce a different setting and give readers
    something new to discover.
    """)

    st.markdown("### The details I appreciate")

    a, b, c = st.columns(3)

    with a:
        st.markdown("""
        <div class="panel">
            <div class="number">01 / ART</div>
            <h3>Illustrations</h3>
            <p>Creative artwork, character designs, and detailed visual scenes.</p>
        </div>
        """, unsafe_allow_html=True)

    with b:
        st.markdown("""
        <div class="panel">
            <div class="number">02 / PLOT</div>
            <h3>Storylines</h3>
            <p>Unexpected events, interesting conflicts, and engaging chapters.</p>
        </div>
        """, unsafe_allow_html=True)

    with c:
        st.markdown("""
        <div class="panel">
            <div class="number">03 / GENRES</div>
            <h3>Variety</h3>
            <p>Different themes and fictional worlds to explore through reading.</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("""
    <div class="quote">
        "One chapter can turn into an entire journey."
        <small>THE MANHWA READING EXPERIENCE</small>
    </div>
    """, unsafe_allow_html=True)


# ================= ENGINEERING =================
elif page == "ENGINEERING":

    st.markdown('<div class="eyebrow">KNOWLEDGE FILE / 003</div>',
                unsafe_allow_html=True)
    st.markdown('<div class="section-title">The world of engineering.</div>',
                unsafe_allow_html=True)

    a, b = st.columns([1, 1], gap="large")

    with a:
        show_image("engineering.jpg", "Engineering and technology")

    with b:
        st.markdown("### Exploring Mechanical Engineering")

        st.write("""
        Mechanical Engineering is a field that combines mathematics,
        science, and technology to design, analyze, and improve
        machines and mechanical systems.

        It plays an important role in modern society through
        transportation, manufacturing, energy systems, and
        technological development.

        It demonstrates how knowledge and creativity can be
        combined to understand problems and develop practical
        solutions that improve everyday life.
        """)

    st.markdown("### Areas of Mechanical Engineering")

    a, b, c = st.columns(3)

    with a:
        st.markdown("""
        <div class="panel">
            <div class="number">01 / DESIGN</div>
            <h3>Machine Design</h3>
            <p>Understanding how machines and their components are planned and developed.</p>
        </div>
        """, unsafe_allow_html=True)

    with b:
        st.markdown("""
        <div class="panel">
            <div class="number">02 / SCIENCE</div>
            <h3>Thermodynamics</h3>
            <p>Studying heat, energy, and how they influence mechanical systems.</p>
        </div>
        """, unsafe_allow_html=True)

    with c:
        st.markdown("""
        <div class="panel">
            <div class="number">03 / TECHNOLOGY</div>
            <h3>Innovation</h3>
            <p>Exploring new technologies and engineering solutions for practical challenges.</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("""
    <div class="quote">
        "Innovation begins with curiosity
        and grows through knowledge."
        <small>ENGINEERING & TECHNOLOGY</small>
    </div>
    """, unsafe_allow_html=True)


# ---------------- FOOTER ----------------
st.markdown("""
<div class="footer">
    LEO ANNE G. PATIDUNGAN
    <span style="float:right;">PERSONAL DIGITAL ARCHIVE · 2026</span>
</div>
""", unsafe_allow_html=True)
