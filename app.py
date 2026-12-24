import streamlit as st
import random
from main import RULES, CHARACTERS, TWISTS, ENDINGS

st.set_page_config(
    page_title="Roblox Story Generator",
    page_icon="🎬",
    layout="wide"
)

st.title("🎬 Roblox Story Generator")
st.caption("Open Source | Version 2.0")

idea = st.text_input("Your story idea (optional)")

duration = st.selectbox(
    "Video duration",
    [30, 60],
    index=1
)

def timestamp(seconds):
    h, rem = divmod(seconds, 3600)
    m, s = divmod(rem, 60)
    return f"{h:02}:{m:02}:{s:02},000"

if st.button("✨ Generate Story", type="primary"):
    hero = random.choice(CHARACTERS)
    rule = random.choice(RULES)

    scenes = [
        idea.strip() or f"In this town, {rule}.",
        f"But one day, {hero} discovered a secret.",
        "A mysterious message appeared on his door.",
        "It warned him never to trust the town.",
        random.choice(TWISTS),
        random.choice(ENDINGS)
    ]

    st.session_state.scenes = scenes
    st.session_state.duration = duration

if "scenes" in st.session_state:
    scenes = st.session_state.scenes
    total = st.session_state.duration

    script = []
    prompts = []
    subtitles = []

    for i, scene in enumerate(scenes):
        start = i * total // len(scenes)
        end = (i + 1) * total // len(scenes)

        script.append(f"[{start}-{end}s] {scene}")

        prompts.append(
            f"Scene {i+1}: {scene} "
            "Roblox-style 3D animation, cinematic "
            "lighting, expressive faces, vertical 9:16."
        )

        subtitles.append(
            f"{i+1}\n"
            f"{timestamp(start)} --> {timestamp(end)}\n"
            f"{scene}\n"
        )

    tabs = st.tabs([
        "📖 Story",
        "🎙️ Voiceover",
        "🎥 Video Prompts",
        "💬 Subtitles"
    ])

    outputs = [
        ("\n\n".join(script), "story.txt"),
        ("\n".join(scenes), "voiceover.txt"),
        ("\n\n".join(prompts), "prompts.txt"),
        ("\n".join(subtitles), "subtitles.srt")
    ]

    for tab, (content, filename) in zip(tabs, outputs):
        with tab:
            st.text_area(
                filename,
                content,
                height=300,
                key=filename
            )
            st.download_button(
                "⬇ Download",
                content,
                filename,
                key=f"download_{filename}"
            )