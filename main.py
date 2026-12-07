"""Best AI Video Formula for Animation -- write the entry to /output/entry.txt.

v2: the formula is a template plus the locks, and every scene prompt is the
template itself with its slots filled in, so a creator can see exactly how
the same template, character, voice and look produce each scene of Milo the
Orange Cat and the Rain Lantern. Locks are data, scenes are data, and the
entry is rendered from them in a fixed order.

    $ python3 main.py && wc -c /output/entry.txt
"""

from pathlib import Path

# The three locks, named once and reused by every scene prompt.
SEED = 424242
REF_IMAGE = "milo-ref.png"
CHAR_SHEET = "Milo=small orange tabby, big green eyes, blue knit scarf, cream belly"
VOICE = 'ElevenLabs "Warm Kitten", stability 45'

TEMPLATE = (
    '"Pixar-style 3D, [CHAR], [ACTION], [PLACE], warm soft light, '
    f"seed {SEED}, 9:16, 24fps\""
)

# Each scene is the template with its slots filled: action, place, story beat.
SCENES = [
    ("walks alone in gentle rain", "wet lane", "lantern unlit"),
    ("watches lantern glow warm gold", "same lane", "rain turns to sparkles"),
    ("shares light with friends", "under one big umbrella", "all smile"),
]


def scene_prompt(number, action, place, beat):
    """Instantiate the template for one scene of the example story."""
    return f"S{number}: TEMPLATE + {action} + {place} + {beat}"


def lock_lines():
    """The named locks, in the order a creator applies them."""
    return [
        f"TEMPLATE: {TEMPLATE}",
        (
            "CHAR LOCK: "
            f"{CHAR_SHEET}; sheet+ref {REF_IMAGE}+seed {SEED}, "
            "same words every scene"
        ),
        "TOOLS: Midjourney stills -> Runway Gen-4 video "
        "-> ElevenLabs voice -> CapCut edit",
        (
            "WORKFLOW: 1 sheet+seed+ref 2 still/scene 3 image-to-video "
            "4 voice+SFX+music 5 assemble 6 check vs ref, reshoot drift"
        ),
        (
            "SOUND LOCK: "
            f"Milo={VOICE}, same voice ID every scene; "
            "rain -18dB; piano 60bpm -24dB; same meow take"
        ),
        (
            "QUALITY LOCK: 1080x1920, 24fps, one Pixar 3D style, "
            "motion 4/10, 2s ease in/out, no in-scene cuts"
        ),
    ]


def build_entry():
    """Render locks, then one template-instantiated prompt per scene."""
    lines = lock_lines()
    lines.extend(scene_prompt(n, *scene) for n, scene in enumerate(SCENES, 1))
    lines.append(
        "CARRY-OVER: end on a still; next starts there + same "
        f"seed/ref/voice; drift? re-seed {SEED}, re-attach ref"
    )
    return "\n".join(lines)


ENTRY = build_entry()

# The gate allows 1 to 1000 characters: refuse to ship an invalid entry.
assert 1 <= len(ENTRY) <= 1000, f"entry must be 1-1000 characters, got {len(ENTRY)}"

out = Path("/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(ENTRY, encoding="utf-8")
print(f"wrote {out} ({len(ENTRY)} chars)")
