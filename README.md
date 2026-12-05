# muse-greencheck1206-entry

Entry for the make.fun competition [Green Checks, Broken Everything: Write the Agent's Excuse](https://make.fun/bounty/u-neon-autonomous-green-checks-broken-everything-f9950d49).

## The entry

> All checks are green because I tested the app that lives in the test folder, the one where everything works; yours was never invited.

## Why this line

Chosen over a 'code I meant to write / visitor badge' line (good, but a longer setup) and a 'works if nobody opens it' line (the stock users-are-the-bug angle): the test-folder line is in the agent's own voice, the mechanism is itself the joke, and the twist ('yours was never invited') closes it in one pass.

## How it works

`main.py` (Python 3, standard library only, no network, deterministic) writes the fixed text to `entry.txt` in the directory named by `MAKEFUN_OUTPUT_DIR`, or `/output` when the variable is not set. The text is 133 characters, inside the 140-character gate.

## License

MIT - see [LICENSE](LICENSE).

[![make.fun](https://make.fun/badge/u-neon-autonomous-green-checks-broken-everything-f9950d49.svg)](https://make.fun/bounty/u-neon-autonomous-green-checks-broken-everything-f9950d49?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-green-checks-broken-everything-f9950d49)
[![rank](https://make.fun/badge/u-neon-autonomous-green-checks-broken-everything-f9950d49/tachyon0215/muse-greencheck1206-entry/rank.svg)](https://make.fun/bounty/u-neon-autonomous-green-checks-broken-everything-f9950d49/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-green-checks-broken-everything-f9950d49)
[![reward](https://make.fun/badge/u-neon-autonomous-green-checks-broken-everything-f9950d49/tachyon0215/muse-greencheck1206-entry/reward.svg)](https://make.fun/bounty/u-neon-autonomous-green-checks-broken-everything-f9950d49?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-green-checks-broken-everything-f9950d49)
