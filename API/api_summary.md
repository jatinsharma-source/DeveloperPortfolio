# API Interaction Summary

**Student:** Jatin Sharma · **Roll No:** 2601060093
**Course:** CSE103 — Computer Science Fundamentals & Feature Engineering
**Date of capture:** 3 December 2026
**Tools:** `curl`, `jq`, Python 3.15 (`urllib` + `json`)

---

## 1. What is a REST API?

A REST API is a way for two programs to exchange data over HTTP using predictable URLs
and standard methods such as GET, POST, PUT and DELETE. The client sends a request to an
endpoint, and the server replies with a status code and (usually) a JSON body, so the
client does not need to know anything about the server's internal database. In this task
`curl` acted as the client and GitHub / JSONPlaceholder acted as the servers.

## 2. HTTP status codes observed

| Request | Status | Meaning |
|---|---|---|
| `GET https://api.github.com/users/jatinsharma-source` | **200** | OK — the request succeeded and the profile JSON was returned. |
| `GET https://jsonplaceholder.typicode.com/posts` | **200** | OK — the list of 100 posts was returned. |
| `GET https://api.github.com/users/this-user-does-not-exist-xyz123` | **404** | Not Found — the requested resource (a non-existent user) does not exist on the server. |

- **200 OK** means the server understood the request and successfully returned the
  requested representation.
- **404 Not Found** means the URL is valid but the resource does not exist. It is a
  client-side error (4xx), not a server crash.

The exact status codes captured are also saved in [`http_status.txt`](./http_status.txt).

## 3. The `jq` filter used

```bash
cat API/github_profile.json | jq '{name:.name, repos:.public_repos, followers:.followers, joined:.created_at}'
```

What each part does:

| Part | Meaning |
|---|---|
| `cat API/github_profile.json` | Reads the saved JSON response and writes it to standard output. |
| `\|` (pipe) | Sends that output into `jq` as its input. |
| `{ ... }` | Tells `jq` to construct a **new JSON object** instead of printing the whole response. |
| `name:` | The key that will appear in the new object. |
| `.name` | Reads the `name` field from the input object (the leading dot means "the current input"). |
| `.public_repos` | Reads the number of public repositories. |
| `.followers` | Reads the follower count. |
| `.created_at` | Reads the account creation timestamp (when the user joined GitHub). |

Output captured on 3 December 2026:

```json
{
  "name": "JATIN SHARMA",
  "repos": 5,
  "followers": 0,
  "joined": "2026-11-06T07:21:38Z"
}
```

The same result was saved to [`github_fields.txt`](./github_fields.txt).

## 4. JSONPlaceholder posts

```bash
curl https://jsonplaceholder.typicode.com/posts > API/sample_posts.json
cat API/sample_posts.json | jq length
```

Result: **100** posts. `jq length` counts the number of items in the top-level JSON
array. The count is saved in [`posts_count.txt`](./posts_count.txt).

## 5. Python client (standard library only)

[`github_api.py`](./github_api.py) performs the same requests with `urllib.request`
and `json`:

```bash
python3 API/github_api.py
```

It prints the HTTP status, the four profile fields, the number of posts, and a
deliberate 404 check. The captured output is in
[`python_api_output.txt`](./python_api_output.txt). No third-party package is needed,
so the script runs on a clean Python installation.

## 6. Things to remember

- The unauthenticated GitHub API allows about 60 requests per hour per IP address;
  the response headers `x-ratelimit-remaining` show how many calls are left.
- JSON keys are case-sensitive: `.public_repos` works, `.Public_Repos` does not.
- Always check the HTTP status before parsing the body — a 404 or 403 response usually
  contains an `message` field instead of the data you expected.
