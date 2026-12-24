import streamlit as st
import random
import io
import zipfile

st.set_page_config(
    page_title="Roblox Story Generator 3.0",
    page_icon="🎬",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #0f172a, #1e1b4b);
    color: white;
}
.stButton > button {
    background: #7c3aed;
    color: white;
    border: none;
    border-radius: 12px;
    width: 100%;
    padding: 12px;
}
</style>
""", unsafe_allow_html=True)

STORIES = {
    "Fantasy": [
        (
            "In this town, every mirror is a portal.",
            "Max sees his reflection moving alone.",
            "His reflection points toward a hidden door.",
            "Behind it, another version of Max is trapped.",
            "The mirror world is replacing the real town.",
            "Max breaks the mirror, but his reflection smiles."
        ),
        (
            "In this town, everyone can stop time once.",
            "Max discovers someone has frozen the entire school.",
            "A mysterious girl moves through the frozen halls.",
            "She reveals that time is running out forever.",
            "Max sacrifices his power to restart the clock.",
            "The clock restarts, but everyone has forgotten him."
        )
    ],
    "Mystery": [
        (
            "In this town, one house disappears every night.",
            "Max discovers his house is next.",
            "He finds a map beneath his bedroom floor.",
            "The missing houses are hidden underground.",
            "His father has been secretly protecting them.",
            "Max returns home and discovers a different family."
        )
    ],
    "Horror": [
        (
            "In this town, nobody answers a phone after midnight.",
            "Max receives a call from his own number.",
            "The voice warns him not to open the door.",
            "He discovers the caller is his future self.",
            "The entire town suddenly becomes silent.",
            "His phone rings again from inside the closet."
        )
    ],
    "Comedy": [
        (
            "In this town, every lie turns you into a chicken.",
            "Max accidentally lies to his teacher.",
            "The entire classroom starts transforming.",
            "The principal reveals a secret chicken army.",
            "Max tells the truth and saves the school.",
            "The principal lays a golden egg."
        )
    ]
}

CHARACTERS = [
    "Blocky Roblox boy, square head, spiky brown hair, "
    "red hoodie, blue jeans, white sneakers, green backpack",

    "Blocky Roblox boy, black hair, blue hoodie, "
    "black trousers, white sneakers",

    "Blocky Roblox boy, blonde hair, purple jacket, "
    "blue trousers, red sneakers"
]

EXTRA_BEATS = [
    "Max notices a strange symbol connected to the mystery.",
    "He follows the clue, but the streets suddenly change.",
    "His closest friend reveals a hidden warning.",
    "Max realizes that his first assumption was wrong."
]

def timestamp(seconds):
    h, rem = divmod(seconds, 3600)
    m, s = divmod(rem, 60)
    return f"{h:02}:{m:02}:{s:02},000"

def generate(genre, duration):
    story = list(random.choice(STORIES[genre]))
    character = random.choice(CHARACTERS)

    count = max(6, round(duration / 6))
    extras = random.sample(
        EXTRA_BEATS,
        min(count - 6, len(EXTRA_BEATS))
    )

    story = story[:3] + extras + story[3:]

    script = []
    prompts = []
    subtitles = []

    for i, scene in enumerate(story):
        start = i * duration // len(story)
        end = (i + 1) * duration // len(story)

        script.append(
            f"[{start}-{end}s] {scene}"
        )

        prompts.append(
            f"SCENE {i+1} | {start}-{end}s\n"
            f"Character: {character}\n"
            f"Action: {scene}\n"
            "Roblox-style 3D animation, cinematic lighting, "
            "expressive emotions, dynamic camera movement, "
            "consistent character design, vertical 9:16, "
            "1080x1920, no text."
        )

        subtitles.append(
            f"{i+1}\n"
            f"{timestamp(start)} --> {timestamp(end)}\n"
            f"{scene}\n"
        )

    return {
        "story.txt": "\n\n".join(script),
        "voiceover.txt": "\n".join(story),
        "prompts.txt": "\n\n".join(prompts),
        "subtitles.srt": "\n".join(subtitles),
        "character.txt": character
    }

st.title("🎬 Roblox Story Generator")
st.caption("VERSION 3.0 | OPEN SOURCE | API FREE")

st.sidebar.header("⚙ Story Settings")

genre = st.sidebar.selectbox(
    "Genre",
    list(STORIES.keys())
)

duration = st.sidebar.selectbox(
    "Duration",
    [30, 35, 45, 60],
    index=3
)

col1, col2, col3 = st.columns(3)

col1.metric("Duration", f"{duration}s")
col2.metric("Format", "9:16")
col3.metric("API Cost", "$0")

if st.button("✨ GENERATE NEW STORY"):
    st.session_state.outputs = generate(
        genre, duration
    )
    st.session_state.result_genre = genre
    st.session_state.result_duration = duration

if "outputs" in st.session_state:

    outputs = st.session_state.outputs

    st.success(
        f"Story generated: "
        f"{st.session_state.result_genre}, "
        f"{st.session_state.result_duration}s"
    )

    tabs = st.tabs([
        "📖 Story",
        "🎙 Voiceover",
        "🎥 Prompts",
        "💬 Subtitles",
        "👤 Character"
    ])

    for tab, (filename, content) in zip(
        tabs, outputs.items()
    ):
        with tab:
            st.code(content, language="text")

            st.download_button(
                f"Download {filename}",
                content,
                filename,
                key=f"download_{filename}"
            )

    buffer = io.BytesIO()

    with zipfile.ZipFile(
        buffer, "w", zipfile.ZIP_DEFLATED
    ) as archive:
        for filename, content in outputs.items():
            archive.writestr(filename, content)

    st.download_button(
        "📦 DOWNLOAD COMPLETE PROJECT",
        buffer.getvalue(),
        "roblox_shorts_project.zip",
        mime="application/zip"
    )

st.divider()
st.caption(
    "Roblox Story Generator — "
    "MIT License | Community Project"
)