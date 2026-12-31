import os

# The bus speaks. One sentence, no periods inside it, no second sentence.
EXCUSE = (
    "I saw you waving, but I'm four minutes ahead of the timetable and I was raised "
    "never to turn up anywhere early, so I'm doing laps of the roundabout until "
    "it's polite to stop for you."
)


def main() -> None:
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        open(path, "w", encoding="utf-8").close()
    except OSError:
        out_dir = "output"
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
