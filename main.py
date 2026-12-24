import random

RULES = [
    "everyone loses their shadow at midnight",
    "nobody is allowed to sleep",
    "everyone becomes a toy at sunset",
    "every lie creates a clone",
    "everyone can see their future",
    "people disappear when they hear their name"
]

CHARACTERS = [
    "Alex", "Max", "Jake", "Liam", "Noah"
]

TWISTS = [
    "The mayor had invented the rule to hide a secret.",
    "The entire town was trapped inside a simulation.",
    "His best friend had known the truth all along.",
    "The rule was actually protecting everyone.",
    "The mysterious stranger was his future self."
]

ENDINGS = [
    "Then he woke up in another identical town.",
    "Suddenly, a new rule appeared in the sky.",
    "He escaped, but his reflection stayed behind.",
    "Everyone was free, except him."
]


def generate_story(duration=60):
    hero = random.choice(CHARACTERS)
    rule = random.choice(RULES)
    twist = random.choice(TWISTS)
    ending = random.choice(ENDINGS)

    scenes = [
        f"In this town, {rule}.",
        f"But one day, {hero} discovered something strange.",
        "A mysterious message appeared on his door.",
        "It warned him never to trust the town's rules.",
        twist,
        ending
    ]

    print("\n=== ROBLOX STORY GENERATOR ===")
    print(f"Duration: {duration} seconds")
    print(f"Main character: {hero}\n")

    for i, scene in enumerate(scenes):
        start = i * duration // len(scenes)
        end = (i + 1) * duration // len(scenes)

        print(f"[{start}-{end}s] {scene}")

        print(
            f"Video prompt: Roblox-style 3D animation, "
            f"{scene} Cinematic lighting, expressive "
            f"characters, vertical 9:16.\n"
        )


if __name__ == "__main__":
    choice = input("Choose duration (30/60): ")

    if choice not in ["30", "60"]:
        choice = "60"

    generate_story(int(choice))
