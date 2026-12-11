# Restart Required to Update: The Honest One-Line Popup

[![make.fun competition](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![rank](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/liuyue449-spec/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/rank.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![reward](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/liuyue449-spec/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/reward.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7)

An entry for the make.fun competition
[Restart Required to Update: The Honest One-Line Popup](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7):
one brutally honest "Restart Required to Install Updates" popup line,
at most 199 characters, that lands at the worst possible moment.

The popup confesses instead of nagging: it waited for the unsaved
deck, the 47 tabs, and the client asking for the screen share — and
admits the update fixes nothing you will ever notice. The buttons say
the rest: `[Restart now]` or `[Snooze and pray]`.

## Run it

```sh
python3 main.py            # writes the line to /output/entry.txt
python3 main.py --print    # preview the line and its character count
```

`MAKEFUN_OUTPUT_DIR` moves the output directory for local runs. The
program validates its own line against the competition gate (UTF-8,
1–199 characters, a single line, not only whitespace) before writing.

## License

MIT — see [LICENSE](LICENSE).
