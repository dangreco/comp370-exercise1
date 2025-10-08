import requests
import argparse
import json
import time

from client import Client


def main():
    # usage: collect.py <author>
    parser = argparse.ArgumentParser()
    parser.add_argument("author1", type=str, help="Author 1 json")
    parser.add_argument("author2", type=str, help="Author 2 json")
    args = parser.parse_args()

    with open(args.author1, "r") as f:
        author1 = json.load(f)
    with open(args.author2, "r") as f:
        author2 = json.load(f)

    client = Client()
    subjects = {}

    for author in [author1, author2]:
        subjects[author["key"]] = {}
        i = 0
        while True:
            works = client.get_works(author["key"], limit=1000, offset=i * 1000)
            time.sleep(1)
            if not len(works["entries"]):
                break

            for work in works["entries"]:
                if "subjects" in work:
                    for subject in work["subjects"]:
                        if subject not in subjects[author["key"]]:
                            subjects[author["key"]][subject] = 0
                        subjects[author["key"]][subject] += 1

            i += 1

    print(json.dumps(subjects, indent=2))


if __name__ == "__main__":
    main()
