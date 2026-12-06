"""Best AI Video Formula for Animation -- write the entry to /output/entry.txt.

The entry is a compact, repeatable formula for AI animation video: a prompt
template, a workflow, a tool chain and exact settings that lock one character,
one sound and one look across every scene. It is applied scene by scene to
the example story, Milo the Orange Cat and the Rain Lantern.

Each section of the formula is one labelled line, so a creator can lift a
single lock (character, sound, quality) without losing the rest. The lines
are joined in a fixed order; the order is part of the formula, because the
template comes first and the carry-over rule comes last.

    $ python3 main.py && wc -c /output/entry.txt
"""

from pathlib import Path

# Fixed locks, named once and reused by every scene prompt.
SEED = 424242
CHARACTER = "Milo=small orange tabby, big green eyes, blue knit scarf"
REFERENCE_IMAGE = "milo-ref.png"

# One line per section: label, then the rule. Keep each line self-contained
# so the formula still reads in full when a scene prompt quotes one line.
SECTIONS = [
    ("", "AI VIDEO FORMULA: LOCK CHARACTER, SOUND & QUALITY"),
    (
        "TEMPLATE",
        "'Pixar-style 3D, [CHARACTER], [ACTION], [PLACE], [LIGHT], "
        f"seed {SEED}, 9:16 24fps'",
    ),
    (
        "CHARACTER LOCK",
        f"{CHARACTER}. Same words, seed {SEED}, {REFERENCE_IMAGE} "
        "in EVERY scene; never reword.",
    ),
    (
        "TOOLS",
        "Midjourney stills \u2192 Runway Gen-4 video \u2192 ElevenLabs voice "
        "\u2192 CapCut edit",
    ),
    (
        "WORKFLOW",
        "1 lock sheet+seed+ref 2 still/scene 3 image-to-video "
        "4 voice+SFX+music 5 assemble 6 check vs ref",
    ),
    (
        "SOUND LOCK",
        "Milo=ElevenLabs 'Warm Kitten', stability 45, same voice ID "
        "all scenes; rain -18dB; piano 60bpm C major -24dB",
    ),
    (
        "QUALITY LOCK",
        "1080x1920, 24fps, one style, warm soft light, motion 4/10, "
        "no in-scene cuts",
    ),
    (
        "SCENES \u2014 MILO & THE RAIN LANTERN",
        "1 Milo walks in rain, lantern unlit. 2 Lantern glows warm gold, "
        "rain turns to sparkles. 3 Milo shares light with friends under "
        "one umbrella.",
    ),
    (
        "CARRY-OVER",
        "end each scene on a still; next starts from it + same "
        "seed/ref/voice. Drift? Re-seed 424242, re-attach ref.",
    ),
]


def build_entry(sections):
    """Assemble the formula in its fixed order, one line per section."""
    lines = []
    for label, body in sections:
        lines.append(f"{label}: {body}" if label else body)
    return "\n".join(lines)


ENTRY = build_entry(SECTIONS)

# The gate allows 1 to 1000 characters: refuse to ship an invalid entry.
assert 1 <= len(ENTRY) <= 1000, f"entry must be 1-1000 characters, got {len(ENTRY)}"

out = Path("/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(ENTRY, encoding="utf-8")
print(f"wrote {out} ({len(ENTRY)} chars)")
