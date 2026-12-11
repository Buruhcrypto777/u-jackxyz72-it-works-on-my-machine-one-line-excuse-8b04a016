# It Works on My Machine: One Line Excuse

[![make.fun rank](https://make.fun/badge/rank/Buruhcrypto777/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)](https://make.fun/competitions/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
[![make.fun reward](https://make.fun/badge/reward/Buruhcrypto777/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)](https://make.fun/competitions/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
[![make.fun entry](https://make.fun/badge/entry/Buruhcrypto777/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)](https://make.fun/competitions/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)

Every green local test hides a small pile of local crutches. This entry
confesses to three of them at once: a debug flag left on for months, a
cache older than the feature it was supposedly testing, and an
environment file that never made it into the repository. Production, of
course, discovered all three at the least convenient hour, with the
least convenient witness.

## Running it

The program is plain Python with no dependencies:

```sh
python3 main.py
```

It writes its single line to `$OUTPUT_DIR/entry.txt`, defaulting to
`/output/entry.txt`, with a trailing newline. Set `OUTPUT_DIR` to a
folder of your choice to see the file locally:

```sh
OUTPUT_DIR=/tmp/out python3 main.py && cat /tmp/out/entry.txt
```

## About

Built for the make.fun bounty "It Works on My Machine: One Line Excuse".
New to make.fun? Start here: https://make.fun/r/1dmvtzwc
