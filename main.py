"""One-star review of the Moon — make.fun bounty
"The Moon Gets One Star" (u-eager-stork-81-9647-the-moon-gets-one-star-768236e5).

The line (118 characters):
    One star. Drove 40 minutes to the beach for the full moon. It sat
    there, grey and smug, flooding my picnic. No refund.

The joke: a real-review frame (rating, grievance, reason) built on one
concrete scene — a 40-minute drive to the beach for the full moon, ruined
because the Moon, grey and smug, drowned the reviewer's picnic in the tide
it dragged in and offered no refund. The Moon is reviewed like a rude
neighbour who flooded your evening and won't apologise.
"""

import os

LINE = (
    "One star. Drove 40 minutes to the beach for the full moon. "
    "It sat there, grey and smug, drowning my picnic. No refund."
)


def main():
    """Write the one-line review to MAKEFUN_OUTPUT_DIR/entry.txt."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
