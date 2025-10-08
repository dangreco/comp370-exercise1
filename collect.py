import requests
import argparse
import json

from client import Client


def main():
    # usage: collect.py <author>
    parser = argparse.ArgumentParser()
    parser.add_argument("author", type=str, help="Author name to search for")
    args = parser.parse_args()

    client = Client()
    results = client.search_author(args.author)

    author = results["docs"][0]
    print(json.dumps(author, indent=2))


if __name__ == "__main__":
    main()
