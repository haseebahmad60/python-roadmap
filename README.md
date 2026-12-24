# Python Roadmap

[![CI](https://github.com/haseebahmad60/python-roadmap/actions/workflows/ci.yml/badge.svg)](https://github.com/haseebahmad60/python-roadmap/actions/workflows/ci.yml)

A week-by-week record of my Python learning, built around small command-line projects rather than isolated syntax exercises. The repository shows my progression from functions and JSON persistence to automation, object-oriented design, networking, and HTTP APIs.

This is a learning portfolio, not a production-ready package. Each project keeps its original source code and includes notes about the concepts I practiced and the limitations I still need to address.

## Project index

| Week | Project | What it demonstrates |
| --- | --- | --- |
| 1 | [Student Manager](week1%28student_manager%29/) | Modules, functions, input validation, and JSON persistence |
| 2 | [Automation and Scripting](week2%28automation%2Cscripting%29/) | File organization, backups, `pathlib`, `shutil`, logging, and `argparse` |
| 3 | [CLI To-Do Manager](week3%28To_Do_manager%28CLI%29/) | Command-line flags, custom exceptions, filtering, and JSON storage |
| 4 | [Bank Manager](week4%28oops%2Cbank_manager%29/) | Classes, inheritance, composition, transactions, and object serialization |
| 5 | [Networking and Security Exercises](week5%28cyber%29/) | DNS resolution, IP validation, TCP sockets, hashing, and password-strength rules |
| 6 | [HTTP and API Clients](week6%28web%29/) | HTTP requests, query parameters, JSON parsing, timeouts, and API error handling |

## Strongest examples

### Bank Manager

The most substantial object-oriented project in the roadmap. It models users, accounts, account types, transfers, and transaction history, then saves and rebuilds the object graph with JSON.

### Automation utilities

The file organizer and backup utility use practical command-line options, dry-run modes, filesystem operations, logs, and reports. They are small, but they solve concrete automation tasks.

### Networking and API exercises

The later weeks move beyond local files into DNS, TCP connections, and public HTTP APIs. These projects demonstrate careful handling of invalid input and common network failures.

## Requirements

- Python 3.12 or newer. The Week 5 password hasher uses f-string syntax that older versions reject.
- Most projects use only the Python standard library.
- The Week 6 API clients require `requests`; install dependencies from each project's `requirements.txt`.

Run a project from its own directory so its relative data paths resolve correctly. For example:

```powershell
cd "week4(oops,bank_manager)"
python main.py
```

Every project directory contains its own usage instructions.

Run the tests from the repository root with `pip install pytest` and `python -m pytest`.

## Concepts covered

- Python functions, modules, collections, and exceptions
- File handling with `pathlib`, JSON, and generated reports
- Command-line interfaces with `argparse`
- Object-oriented design, inheritance, composition, and properties
- Network programming with `socket` and `ipaddress`
- HTTP requests, status codes, timeouts, and JSON APIs
- Basic security concepts including salts, hashing, and password-strength checks

## Current limitations

- Only the Week 4 bank manager has automated tests so far.
- Several command-line interfaces are interactive and are not packaged for installation.
- JSON files are used as lightweight learning storage rather than as concurrent databases.
- The networking and security tools are educational and should only be used on systems where testing is authorized.

## Next steps

- Extend the tests to the other projects.
- Improve packaging and consistent project entry points.
- Add a small backend API project with validation, persistence, and integration tests.
- Continue documenting debugging decisions and tradeoffs as projects become more complex.

## Repository organization

Generated logs, reports, bytecode caches, virtual environments, and backup output are excluded through `.gitignore`. Sample JSON and fixture files remain where they help demonstrate a project.
