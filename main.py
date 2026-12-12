"""A packet files its review of the person who boiled it."""

import os


REVIEW_LIMIT = 199


def packet_verdict():
    stars = "★☆☆☆☆"
    scene = (
        "Third packet since Monday, boiled at 2:17am in a coffee mug "
        "and eaten over the sink because every bowl's been 'soaking' "
        "since Tuesday."
    )
    landing = "I'm not dinner — I'm procrastination, seasoned."
    verdict = f"{stars} {scene} {landing}"
    if not 1 <= len(verdict) <= REVIEW_LIMIT:
        raise ValueError("the packet rambled past its one line")
    return verdict


def drop_review():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(packet_verdict() + "\n")


if __name__ == "__main__":
    drop_review()
