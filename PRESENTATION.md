# Portfolio Presentation Script (8–10 minutes)

**Jatin Sharma | Roll No 2601060093 | BCA (AI & Data Science) | Session 2026-2029**
K.R. Mangalam University, Gurugram

---

## [0:00 – 1:00] Introduction

"Good morning/afternoon. I am **Jatin Sharma**, Roll No **2601060093**, a first-year
**BCA (AI & Data Science)** student, Session **2026-2029**, at K.R. Mangalam University,
Gurugram. I am particularly interested in **data science and machine learning**, and today
I will walk you through the work I have done in the CSE103 lab course."

## [1:00 – 3:00] Skills & Profile Overview

- Open GitHub profile: https://github.com/jatinsharma-source
- Show the profile README: BCA AI & DS, graduation 2029, skills and CSE103 project link.
- Open https://github.com/jatinsharma-source/DeveloperPortfolio and show `README.md`:
  repository index, BCA AI & DS line, roll number, session 2026-2029, skills and links.
- Mention HackerRank Python (Basic) is in progress; show profile link if available.
- Briefly show LinkedIn headline and education.

## [3:00 – 6:00] Live Project Demo (most important segment)

### Demo 1 — GitHub Repository (90 seconds)
- Open https://github.com/jatinsharma-source/cse103-lab-LAB3
- Point out README badges, skills table, topics and the `src/`, `tests/`, `docs/` structure.
- In terminal: `git log --oneline`
- Say: "Each message follows Conventional Commits — `feat`, `docs`, `chore`."
- Highlight `chore: reorganise into standard src/tests/docs layout` and
  `chore: update .gitignore with full Python and OS template`.

### Demo 2 — Shell Script Execution (90 seconds)
- In `DeveloperPortfolio`, run `./ShellScripts/sysinfo.sh`.
- Explain each section as it prints: CPU model/cores, memory, top processes.
- Then run `./ShellScripts/backup.sh ~/DeveloperPortfolio` twice: once with no
  argument to show the usage error, once with a real folder to show the archive.
- "I wrote both scripts in Bash using `awk`, `df`, `free`, `ps`, `tar` and `date`,
  with argument validation and a timestamped log."

### Demo 3 — API Interaction (60 seconds)
- Run: `curl -s https://api.github.com/users/jatinsharma-source | jq '{name:.name, repos:.public_repos, followers:.followers, joined:.created_at}'`
- "curl sends an HTTP GET request to the GitHub REST API; jq extracts fields from the JSON.
  This is how modern apps talk to backend services."
- Then run `python3 API/github_api.py` and show the same data plus the deliberate 404 test.

## [6:00 – 8:00] Learning Roadmap & Goals

- Open `Portfolio/learning_roadmap.md` on GitHub (rendered view).
- Walk through semesters briefly: Sem 1 foundations, Sem 2 DSA/OOP, Sem 3 databases and web,
  Sem 4 AI/ML basics, Sem 5 specialisation, Sem 6 industry ready.
- State chosen track: **Track B — Data Science & AI / ML**, because the programme is BCA AI & DS.
- Show the personal project idea: **Campus Event Recommender** (Pandas + Scikit-learn + Flask).
- Open `PROGRESS.md`: 3 HackerRank Python problems, 2 LeetCode Easy solved, 25 freeCodeCamp steps.
- Reflection on a difficulty: "I struggled with a Git merge conflict during LAB 3. I resolved it
  by reading the conflict markers, keeping both sets of changes and committing the merge."

## [8:00 – 9:00] Portfolio Website

- Open https://jatinsharma-source.github.io/DeveloperPortfolio/
- Show About, project cards, skills table, certifications, roadmap link and contact section.
- "I built this with plain HTML and CSS and deployed it for free using GitHub Pages."

## [9:00 – 10:00] Conclusion & Questions

- "The most challenging part was resolving the Git merge conflict, because I did not understand
  how branches combine changes. I resolved it by reading the conflict markers and testing the
  merged file before committing."
- "Thank you. I am happy to take any questions."
- If unsure: "I have not covered that yet, but it is on my Semester roadmap."

---

## Final Pre-Presentation Checklist

| Item | Status |
|---|---|
| GitHub profile has professional photo and complete bio | Pending |
| GitHub Profile README renders correctly | Done |
| cse103-lab-LAB3 is public with 6+ meaningful commits | Done |
| Repository has src/, tests/, docs/ structure | Done |
| README.md has badges, skills table and working links | Done |
| Shell scripts saved in repo and run without errors | Verify |

| Portfolio/learning_roadmap.md committed | Done |
| Resume PDF committed at Portfolio/resume.pdf | Done |
| Required folders Linux/, ShellScripts/, API/, Portfolio/, Screenshots/ present | Done |
| PROGRESS.md committed with platform URLs | Done |
| GitHub Pages website live at github.io URL | Done |
| LinkedIn profile has photo, headline and education | Verify |
| HackerRank and LeetCode profiles created | Done |
| Presentation practised at least twice with timer | Pending |
| All browser tabs and terminal prepared | Pending |

## Tabs to prepare on presentation day

1. GitHub profile
2. cse103-lab-LAB3 repository
3. DeveloperPortfolio → Portfolio/learning_roadmap.md
4. Live GitHub Pages website
5. LinkedIn profile

Terminal: LAB 2 scripts folder with `script6_sysreport.sh` ready to run.
