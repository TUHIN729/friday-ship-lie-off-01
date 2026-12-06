# friday-ship-lie-off-01

[![make.fun · u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be](https://make.fun/badge/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be/TUHIN729/friday-ship-lie-off-01/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be/TUHIN729/friday-ship-lie-off-01/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be)

One line, 120 characters: the most convincing lie a developer tells themselves right before shipping on a Friday. It's 4:58, the pipeline is green, the one red test is "flaky" — and the rollback plan is just the same tired developer, awake, all weekend.

> It's Friday 4:58, the pipeline's green, the one red test is flaky, and the rollback plan is just me, awake, all weekend.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` writes the line to `/output/entry.txt` (UTF-8, 120 characters, no trailing newline). It clears only the contents of `/output`, never the directory itself.

Built for the [Friday Ship Lie-Off](https://make.fun/bounty/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be) bounty on [make.fun](https://make.fun).
