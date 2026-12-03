#!/usr/bin/env python3
"""github_api.py — small REST API client for the DeveloperPortfolio capstone.

Author : Jatin Sharma (Roll No 2601060093)
Course : CSE103 — Computer Science Fundamentals & Feature Engineering
Date   : 3 December 2026

Uses only the Python standard library (urllib + json), so it runs on any
machine without installing extra packages.

Usage:
    python3 API/github_api.py
"""

import json
import urllib.error
import urllib.request

GITHUB_USER = "jatinsharma-source"
PROFILE_URL = f"https://api.github.com/users/{GITHUB_USER}"
POSTS_URL = "https://jsonplaceholder.typicode.com/posts"
HEADERS = {
    "Accept": "application/vnd.github+json",
    "User-Agent": "DeveloperPortfolio-Capstone",
}


def get_json(url: str):
    """Send a GET request and return (status_code, parsed_json)."""
    request = urllib.request.Request(url, headers=HEADERS)
    try:
        with urllib.request.urlopen(request, timeout=20) as response:
            return response.status, json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as error:
        return error.code, None
    except urllib.error.URLError as error:
        print(f"Network error for {url}: {error.reason}")
        return None, None


def main() -> None:
    print("=" * 62)
    print(" REST API CLIENT — GitHub profile and JSONPlaceholder posts")
    print("=" * 62)

    status, profile = get_json(PROFILE_URL)
    print(f"\nGET {PROFILE_URL}")
    print(f"HTTP status: {status}")

    if profile:
        print(f"Name      : {profile.get('name')}")
        print(f"Username  : {profile.get('login')}")
        print(f"Repos     : {profile.get('public_repos')}")
        print(f"Followers : {profile.get('followers')}")
        print(f"Joined    : {profile.get('created_at')}")
        print(f"Profile   : {profile.get('html_url')}")

    status, posts = get_json(POSTS_URL)
    print(f"\nGET {POSTS_URL}")
    print(f"HTTP status: {status}")
    if isinstance(posts, list):
        print(f"Posts returned: {len(posts)}")
        if posts:
            first = posts[0]
            print(f"First post id : {first.get('id')}")
            print(f"First post    : {first.get('title')}")

    # Deliberate 404 check: this user does not exist.
    missing_url = "https://api.github.com/users/this-user-does-not-exist-xyz123"
    status, _ = get_json(missing_url)
    print(f"\nGET {missing_url}")
    print(f"HTTP status: {status} (404 means the resource was not found)")

    print("\nAPI client finished successfully.")


if __name__ == "__main__":
    main()
