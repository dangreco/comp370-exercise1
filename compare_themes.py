import json
import argparse


def main():
    # usage: collect.py <author1.json> <author2.json>
    parser = argparse.ArgumentParser()
    parser.add_argument("themes", type=str, help="themes json")
    args = parser.parse_args()

    with open(args.themes, "r") as f:
        themes = json.load(f)

    author1 = list(themes.keys())[0]
    author2 = list(themes.keys())[1]
    author1_total = sum(themes[author1].values())
    author2_total = sum(themes[author2].values())

    diffs = []

    all_themes = set()
    for author in [author1, author2]:
        all_themes.update(themes[author].keys())

    for theme in all_themes:
        if "orwell" in theme.lower():
            continue

        if "steinbeck" in theme.lower():
            continue

        author1_pct = themes[author1].get(theme, 0) / author1_total
        author2_pct = themes[author2].get(theme, 0) / author2_total
        diff = abs(author1_pct - author2_pct)
        diffs.append((theme, diff))

    for theme, diff in sorted(diffs, key=lambda x: x[1]):
        print(f"{theme},{diff}")


if __name__ == "__main__":
    main()
