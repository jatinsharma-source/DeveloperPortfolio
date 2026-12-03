# DeveloperPortfolio — CSE103 Capstone

**Jatin Sharma** · Roll No **2601060093** · BCA (AI & Data Science), Section C
K.R. Mangalam University, Gurugram · Session **2026–2029**

[![Live site](https://img.shields.io/badge/Live%20Site-GitHub%20Pages-2E75B6?style=flat-square)](https://jatinsharma-source.github.io/DeveloperPortfolio/)
[![Resume](https://img.shields.io/badge/Resume-PDF-1F3864?style=flat-square)](Portfolio/resume.pdf)
[![Roadmap](https://img.shields.io/badge/Roadmap-6%20Semesters-1F3864?style=flat-square)](Portfolio/learning_roadmap.md)

A single public repository that collects the four CSE103 lab deliverables: Linux system
profiling, Bash automation, REST API interaction, and the professional layer (resume,
learning roadmap, GitHub/LinkedIn presence and a deployed portfolio website).

**Live website:** <https://jatinsharma-source.github.io/DeveloperPortfolio/>

---

## Table of contents

- [Repository structure](#repository-structure)
- [Question 1 — Linux environment](#question-1--linux-environment)
- [Question 2 — Shell scripting](#question-2--shell-scripting)
- [Question 3 — REST API interaction](#question-3--rest-api-interaction)
- [Question 4 — Professional portfolio](#question-4--professional-portfolio)
- [Screenshots](#screenshots)
- [How to run everything](#how-to-run-everything)
- [Commit history](#commit-history)
- [Integrity note](#integrity-note)

---

## Repository structure

```text
DeveloperPortfolio/
├── Linux/
│   ├── system_profile.md          # Q1 — hardware/OS table + binary conversions
│   └── commands_output.txt        # Q1 — raw output of 4 required commands
├── ShellScripts/
│   ├── sysinfo.sh                 # Q2 — system information report
│   ├── sysinfo_output.txt         # Q2 — captured run
│   ├── backup.sh                  # Q2 — timestamped tar.gz backup + log
│   └── backup_test_output.txt     # Q2 — success and failure test runs
├── API/
│   ├── github_api.py              # Q3 — Python REST client (stdlib only)
│   ├── github_profile.json        # Q3 — saved GitHub API response
│   ├── github_fields.txt          # Q3 — jq field extraction output
│   ├── sample_posts.json          # Q3 — 100 JSONPlaceholder posts
│   ├── posts_count.txt            # Q3 — jq length output
│   ├── http_status.txt            # Q3 — 200 / 200 / 404 evidence
│   ├── python_api_output.txt      # Q3 — captured Python client output
│   └── api_summary.md             # Q3 — written explanation
├── Portfolio/
│   ├── resume.pdf                 # Q4 — one-page technical resume
│   ├── build_resume.py            # Q4 — reproducible resume source (ReportLab)
│   └── learning_roadmap.md        # Q4 — six-semester plan
├── Screenshots/
│   ├── raw/                       # 14 original screenshots (Windows + Bazzite)
│   ├── lab_pdfs/                  # page renders from submitted lab PDFs
│   ├── linux_system_profile.png   # live Linux terminal evidence
│   ├── binary_check.png           # 75 → binary and 110101 → decimal
│   ├── sysinfo_demo.png           # sysinfo.sh running
│   ├── backup_demo.png            # backup.sh success + failure paths
│   ├── api_terminal.png           # curl + jq + Python client
│   └── resume_preview.png         # page 1 of resume.pdf
├── index.html                     # Q4 — deployed portfolio website
├── README.md
├── PRESENTATION.md
└── PROGRESS.md
```

---

## Question 1 — Linux environment

**Files:** [`Linux/system_profile.md`](Linux/system_profile.md) ·
[`Linux/commands_output.txt`](Linux/commands_output.txt)

`system_profile.md` contains a two-column **Component / Specification** table read
directly from the machine, plus the binary-number section:

| Conversion | Working | Result |
|---|---|---|
| Decimal **75** → binary | repeated division by 2, remainders read bottom-up | `1001011` |
| Binary **110101** → decimal | positional weights 32 + 16 + 4 + 1 | `53` |

Commands captured in `commands_output.txt`:

```bash
ls -la ~
ps aux | head -10
df -h
free -h
```

Machine at capture time (3 December 2026):

| Component | Specification |
|---|---|
| CPU | 13th Gen Intel Core i5-13450HX — 10 cores / 16 threads |
| RAM | 15 GiB |
| Storage | 953.9 GB Samsung NVMe SSD (`ROTA = 0`) |
| OS | Bazzite 45 (Fedora 45 base), kernel `7.3.4-ogc8.1.fc45.x86_64` |

**Evidence:** [`Screenshots/linux_system_profile.png`](Screenshots/linux_system_profile.png),
[`Screenshots/binary_check.png`](Screenshots/binary_check.png)

---

## Question 2 — Shell scripting

**Files:** [`ShellScripts/sysinfo.sh`](ShellScripts/sysinfo.sh) ·
[`ShellScripts/backup.sh`](ShellScripts/backup.sh)

Both scripts are executable (`chmod +x`) and use only standard Linux tools.

### `sysinfo.sh`

Prints a formatted report: student identity, CPU model and core counts, total/used/
available memory, and the top three processes by CPU usage.

```bash
./ShellScripts/sysinfo.sh
```

Captured output: [`ShellScripts/sysinfo_output.txt`](ShellScripts/sysinfo_output.txt)

### `backup.sh`

Creates a timestamped `.tar.gz` archive of a folder inside
`~/DeveloperPortfolio_Backups`, prints a summary, and appends one line to
`backup.log`. It validates its arguments and exits non-zero on error.

```bash
./ShellScripts/backup.sh ~/DeveloperPortfolio
```

```text
Backup created successfully.
Folder : /var/home/Jatin/DeveloperPortfolio
File   : backup_2026-12-03_10-16-10.tar.gz
Path   : /var/home/Jatin/DeveloperPortfolio_Backups/backup_2026-12-03_10-16-10.tar.gz
Size   : 44K
```

Tested failure paths (captured in
[`ShellScripts/backup_test_output.txt`](ShellScripts/backup_test_output.txt)):

| Test | Result | Exit code |
|---|---|---|
| No argument | prints usage | 1 |
| Folder does not exist | prints error | 1 |
| Valid folder | creates archive and log entry | 0 |

**Evidence:** [`Screenshots/sysinfo_demo.png`](Screenshots/sysinfo_demo.png),
[`Screenshots/backup_demo.png`](Screenshots/backup_demo.png)

---

## Question 3 — REST API interaction

**Files:** [`API/api_summary.md`](API/api_summary.md) ·
[`API/github_api.py`](API/github_api.py)

### Requests and HTTP status codes

| Request | Status | Meaning |
|---|---|---|
| `GET https://api.github.com/users/jatinsharma-source` | **200** | profile returned |
| `GET https://jsonplaceholder.typicode.com/posts` | **200** | 100 posts returned |
| `GET https://api.github.com/users/this-user-does-not-exist-xyz123` | **404** | resource not found |

### `jq` field extraction

```bash
cat API/github_profile.json | jq '{name:.name, repos:.public_repos, followers:.followers, joined:.created_at}'
```

```json
{
  "name": "JATIN SHARMA",
  "repos": 5,
  "followers": 0,
  "joined": "2026-11-06T07:21:38Z"
}
```

### JSONPlaceholder count

```bash
curl -s https://jsonplaceholder.typicode.com/posts | jq length
# 100
```

### Python client

`github_api.py` repeats the same requests with `urllib` and `json` only — no
third-party packages:

```bash
python3 API/github_api.py
```

It reports each status code, the profile fields, the post count and a deliberate 404.

**Evidence:** [`Screenshots/api_terminal.png`](Screenshots/api_terminal.png)

---

## Question 4 — Professional portfolio

### Resume — [`Portfolio/resume.pdf`](Portfolio/resume.pdf)

One A4 page. Includes LinkedIn and GitHub URLs, education, technical skills, the
DeveloperPortfolio project link and certifications. The phone number is deliberately
omitted because this repository is public. The PDF is generated reproducibly by
[`Portfolio/build_resume.py`](Portfolio/build_resume.py) (ReportLab).

### Learning roadmap — [`Portfolio/learning_roadmap.md`](Portfolio/learning_roadmap.md)

A six-semester plan from Semester 1 foundations to Semester 6 specialisation, with
subjects, skills, projects, certifications and platforms for each semester.

### GitHub and LinkedIn presence

- GitHub profile: <https://github.com/jatinsharma-source>
- Profile README repository: <https://github.com/jatinsharma-source/jatinsharma-source>
- LinkedIn: <https://www.linkedin.com/in/jatin-sharma-2a42a237a/>

Profile screenshots are included as page renders of the submitted Lab 4 reports in
[`Screenshots/lab_pdfs/`](Screenshots/lab_pdfs) (see
`LAB4_Q4_1_page1.jpg`, `LAB4_Q4_1_page2_linkedin.jpg` and
`LAB4_Q4_5_page1.jpg`).

### Portfolio website — [`index.html`](index.html)

A single-file responsive site (no build step, no framework) with sections for About,
Skills, Projects, Education/Documents and Contact. It links the live repository, the
resume PDF and the learning roadmap, and is deployed with GitHub Pages:

**<https://jatinsharma-source.github.io/DeveloperPortfolio/>**

---

## Screenshots

### Live Linux evidence (captured on this machine, 3 December 2026)

| Screenshot | What it shows |
|---|---|
| [`linux_system_profile.png`](Screenshots/linux_system_profile.png) | `lscpu`, `free -h`, `lsblk` and `uname -a` in Konsole |
| [`binary_check.png`](Screenshots/binary_check.png) | Python confirming `75 → 0b1001011` and `110101 → 53` |
| [`sysinfo_demo.png`](Screenshots/sysinfo_demo.png) | `sysinfo.sh` producing the full report |
| [`backup_demo.png`](Screenshots/backup_demo.png) | `backup.sh` usage error, missing-folder error and successful archive |
| [`api_terminal.png`](Screenshots/api_terminal.png) | `curl`, `jq`, HTTP 404 test and the Python client |
| [`resume_preview.png`](Screenshots/resume_preview.png) | Page 1 of `Portfolio/resume.pdf` |
| [`website_preview.png`](Screenshots/website_preview.png) | Rendered preview of the deployed homepage |

### Original Windows screenshots — [`Screenshots/raw/`](Screenshots/raw)

| File | What it shows |
|---|---|
| `01_windows_device_info.png` | Windows device specifications |
| `02_task_manager_cpu.png` | Task Manager — CPU tab |
| `03_task_manager_memory.png` | Task Manager — Memory tab |
| `04_task_manager_disk_nvme.png` | Task Manager — NVMe disk activity |
| `05_disk_management_partitions.png` | Disk Management partitions |
| `06_python_bin_25.png` | Python `bin(25)` |
| `07_python_int_11001.png` | Python `int('11001', 2)` |
| `08_python_int_1010.png` | Python `int('1010', 2)` |
| `09_python_binary_decimal_script.png` | Binary/decimal conversion script |
| `10_task_manager_processes.png` | Task Manager — Processes tab |
| `11_task_manager_memory_usage.png` | Task Manager — memory usage detail |
| `12_resource_monitor_memory.png` | Resource Monitor — memory |
| `13_gcc_version_bazzite.png` | `gcc --version` on Bazzite |
| `14_gcc_hello_world_bazzite.png` | Compiling and running a C "Hello, World!" program |

### Submitted lab reports — [`Screenshots/lab_pdfs/`](Screenshots/lab_pdfs)

Page-1 renders of the graded lab PDFs, used as supporting evidence for the API, Git,
profile, resume and website tasks:

- `LAB2_Q2_2`, `LAB2_Q2_3`, `LAB2_Q2_6` — Linux/shell lab work
- `LAB3_Q3_1` … `LAB3_Q3_6` — Git workflow, branches, merge conflict, remotes, API
- `LAB4_Q4_1`, `LAB4_Q4_3` … `LAB4_Q4_6` — GitHub/LinkedIn profiles, repository
  organisation, coding platforms, portfolio website

---

## How to run everything

```bash
git clone https://github.com/jatinsharma-source/DeveloperPortfolio.git
cd DeveloperPortfolio

# Q1
cat Linux/system_profile.md
less Linux/commands_output.txt

# Q2
chmod +x ShellScripts/*.sh
./ShellScripts/sysinfo.sh
./ShellScripts/backup.sh ~/DeveloperPortfolio

# Q3
python3 API/github_api.py
jq '{name:.name, repos:.public_repos}' API/github_profile.json
jq length API/sample_posts.json

# Q4
xdg-open Portfolio/resume.pdf
xdg-open index.html
```

Requirements: Linux, Bash 4+, Python 3.8+, `curl`, `jq`, and ReportLab only if you
want to rebuild the resume (`pip install reportlab`).

---

## Commit history

The repository follows [Conventional Commits](https://www.conventionalcommits.org/)
and was built question by question:

```text
chore: add gitignore and required folder structure
docs: add system profile and Linux command outputs
feat(scripts): add sysinfo and backup automation scripts
data: add GitHub and JSONPlaceholder API responses and summary
docs: add technical resume PDF
docs: add personalised learning roadmap
feat: add GitHub Pages portfolio website
docs: add screenshots and rewrite README
docs: add website preview screenshot
```

---

## Integrity note

- Every command output, JSON file and terminal screenshot in this repository was
  produced on the author's own machine on 3 December 2026.
- Screenshots that showed another person's user account (`C:\Users\rahul`,
  `ubuntu@Rahul`) were **excluded** rather than submitted as the author's own work.
- No output, metric or certification in the resume or README is invented.
- The phone number is omitted from the public resume on purpose.

---

© 2026 Jatin Sharma · Built for CSE103 — Computer Science Fundamentals & Feature Engineering
