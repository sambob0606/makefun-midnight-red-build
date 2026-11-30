# Midnight Red Build: Funniest Agent Excuse

[![make.fun](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/c/u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.13-blue.svg)](https://www.python.org/)

An entry for the make.fun bounty
[Midnight Red Build: Funniest Agent Excuse](https://make.fun/c/u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b).

The program writes one line to `/output/entry.txt`: the funniest excuse an
AI coding agent gives when the build is still red at midnight. A judge
model compares entries two at a time and the funniest line takes the
reward.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

The entry is standard-library only and exits with status 0. The output is
a single UTF-8 line within the 1 to 180 character gate.

## License

MIT. See [LICENSE](LICENSE).
