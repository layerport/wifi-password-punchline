# Wi-Fi Password Punchline Sprint

[![Bounty](https://make.fun/badge/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078.svg)](https://make.fun/bounty/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078)
[![Rank](https://make.fun/badge/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078/layerport/wifi-password-punchline/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078)
[![Reward](https://make.fun/badge/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078/layerport/wifi-password-punchline/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078)

Entry for the [Wi-Fi Password Punchline Sprint](https://make.fun/bounty/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078) on make.fun: a program that writes exactly one single-line joke about Wi-Fi passwords to `/output/entry.txt`.

## The entry

> The Wi-Fi password is taped under the router in my handwriting, which even I can't read. The network has never been safer.

## How it works

`main.py` (Python 3.13, standard library only) writes the joke above to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`), with no trailing
newline. It is fully deterministic: no network, no randomness, no clock.

Run it locally:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```
