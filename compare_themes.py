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

    author1_themes = list(
        filter(lambda x: "orwell" not in x[0].lower(), themes[author1].items())
    )
    author2_themes = list(
        filter(lambda x: "steinbeck" not in x[0].lower(), themes[author2].items())
    )

    author1_total = sum(map(lambda x: x[1], author1_themes))
    author2_total = sum(map(lambda x: x[1], author2_themes))

    author1_top10 = sorted(author1_themes, key=lambda x: x[1], reverse=True)[:10]
    author2_top10 = sorted(author2_themes, key=lambda x: x[1], reverse=True)[:10]
    shared_top10 = sorted(
        filter(
            lambda x: x[0] in dict(author2_themes),
            author1_themes,
        ),
        key=lambda x: x[1] + dict(author2_themes)[x[0]],
        reverse=True,
    )[:10]

    print("Top 10 Orwell themes:")
    print("========================")
    for theme, cnt in author1_top10:
        print(f"{theme}: {cnt} ({cnt / author1_total:.2%})")

    print()

    print("Top 10 Steinbeck themes:")
    print("========================")
    for theme, cnt in author2_top10:
        print(f"{theme}: {cnt} ({cnt / author2_total:.2%})")

    print()

    print(f"Top {min(10, len(shared_top10))} Shared themes:")
    print("========================")
    for theme, cnt in shared_top10:
        cnt2 = dict(author2_themes)[theme]
        print(
            f"{theme}: {cnt} ({cnt / author1_total:.2%}) + {cnt2} ({cnt2 / author2_total:.2%})"
        )


if __name__ == "__main__":
    main()
