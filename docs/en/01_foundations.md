# 🐍 1. Foundations - Python, algorithms, CS

[Chapter 1 of 11](../../README.en.md#sections) / [FAQ](notebooks.md) / [Русский](../ru/01_foundations.md)

> **Exercise**  |  [Check a store event log for duplicates](#checkpoint-project)

> Start with functions, dictionaries, files, Git and tests. Return to concurrency and OS internals when building a service.

---

## What an ML Engineer should know

### Python (Advanced)
- [ ] Data types, mutable/immutable, copy/deepcopy
- [ ] OOP: classes, inheritance, mixins, dataclasses, `__slots__`
- [ ] Decorators, context managers, generators, iterators
- [ ] Typing (`typing`, `mypy`), `pydantic`
- [ ] Async: `asyncio`, `async/await`
- [ ] Multithreading vs multiprocessing, GIL
- [ ] Tests: `pytest`, fixtures, mocks, coverage
- [ ] Virtual environments, `pyproject.toml` and a lockfile such as `uv.lock` or `poetry.lock`
- [ ] Linters/formatters: `ruff` (lint + format, replaced black/isort/flake8), `pre-commit`, type checker `mypy` / `pyright`

### Computer Science
- [ ] Data structures: list, dict, set, deque, heap, trie
- [ ] Algorithms: sorting, BFS/DFS, DP, two pointers, sliding window
- [ ] Time and memory complexity (Big-O)
- [ ] OS basics: processes, threads, memory, IPC
- [ ] Networking: HTTP/HTTPS, TCP/UDP, REST, gRPC, WebSockets

### Developer tools
- [ ] Git: branching, rebase, conflict resolution, git hooks
- [ ] Linux: bash, grep/sed/awk, systemd, ssh, screen/tmux
- [ ] IDE: PyCharm / VS Code + plugins
- [ ] Docker basics; deeper dive in MLOps

---

## Resources

| Type | Resource | Level |
|---|---|:---:|
| 📖 Book | "Fluent Python" by Luciano Ramalho, 2nd ed. | ⭐⭐⭐ |
| 🎥 Course | [Generation Python (Stepik)](https://stepik.org/course/58852) | ⭐ |
| 🎥 Course | [Algorithms: Theory and Practice - Computer Science Center](https://stepik.org/course/217) | ⭐⭐ |
| 🎥 Course | [Yandex School of Data Analysis - Algorithms and Data Structures](https://contest.yandex.ru/tracks/algorithms/) | ⭐⭐⭐ |
| 💻 Practice | [LeetCode](https://leetcode.com) - 100–150 Easy/Medium problems | ⭐⭐ |
| 💻 Practice | [Codeforces](https://codeforces.com) | ⭐⭐ |
| 🎥 Linux | [Introduction to Linux (Stepik)](https://stepik.org/course/73) | ⭐ |
| 🎥 Git | [Git for beginners - Khiryanov](https://www.youtube.com/watch?v=zZBiln_2FhM) | ⭐ |

---

## Checkpoint project

Write a Python **CLI utility** that:
- parses CSV/JSON,
- calculates simple statistics,
- is covered with `pytest` tests (≥80% coverage),
- is packaged with `uv` (`pyproject.toml` + `uv.lock`),
- has a `Dockerfile`,
- is published on GitHub with README + GitHub Actions (lint + tests).

---

### Year project. Event log

Generate fictional store events. Store `event_id`, `user_id`, `event_type`, event time `event_at` and arrival time `received_at` in UTC. Include two records with the same ID and one late purchase.

Check that reloading the file leaves purchase counts unchanged. Report the rejected rows and reasons.

---

> [!TIP]
> **[Go to chapter 2. Math for ML](02_math.md)**

[All chapters](../../README.en.md#sections)
