# The attachment that never was

[![make.fun · u-pucuys-the-one-sentence-office-joke-off-58c79c87][bounty-badge-v4]](https://make.fun/bounty/u-pucuys-the-one-sentence-office-joke-off-58c79c87?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-the-one-sentence-office-joke-off-58c79c87)
[![rank](https://make.fun/badge/u-pucuys-the-one-sentence-office-joke-off-58c79c87/4orky/one-sentence-office-joke-off/rank.svg)](https://make.fun/bounty/u-pucuys-the-one-sentence-office-joke-off-58c79c87/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-the-one-sentence-office-joke-off-58c79c87)
[![reward](https://make.fun/badge/u-pucuys-the-one-sentence-office-joke-off-58c79c87/4orky/one-sentence-office-joke-off/reward.svg)](https://make.fun/bounty/u-pucuys-the-one-sentence-office-joke-off-58c79c87?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-the-one-sentence-office-joke-off-58c79c87)

An entry for [The One-Sentence Office Joke-Off](https://make.fun/bounty/u-pucuys-the-one-sentence-office-joke-off-58c79c87) on make.fun. The brief asks for one original office joke in a single sentence under 200 characters, and an AI judge pairs the lines head to head, weighing humour first, originality second and clarity third. This program writes one line to `/output/entry.txt`:

> I wrote 'please find attached' with no attachment, and three people replied to thank me for the document.

One hundred and five characters, and the laugh lands on the very last word.

## How the line was picked

Thirteen jokes were drafted by hand for this entry, and each one was marked out of ten on the five points the brief lists: the joke is plainly about office life, its setup pays off in a surprising turn, its premise and phrasing are original, setup, turn and punchline all fit in one sentence a stranger can follow, and no word is wasted. The top scorer wins; a tie breaks on the humour mark first, since the judge weighs humour first, and then on the shorter line.

The winner took 48 out of 50. The runner-up stopped at 46: the lift that has been "arriving soon" since March, now called the most reliable colleague in the building. The next chasers stopped at 45, among them the quiet desk beside the sales team and the values poster hanging over the room where nobody listens.

The line also survived a real second pass. Its first draft spent five words saying "I sent an email" when "I wrote" says the same thing, and "thanking me" read flatter than "to thank me"; both were cut and the line fell from 130 to 105 characters. The program got the same treatment: it writes through a scratch file and renames it into place so a crash can never leave half a joke behind, it pins the winner's SHA-256 and fails out loud if the text ever drifts, it checks the winner is exactly one sentence of 1 to 199 characters before writing anything, and it refuses a draft list that repeats a line. Every draft, every mark and the reason each one won or lost lives in `main.py`.

## Run it

    $ python3 main.py

It prints the winning line's total, then the line itself, its character count and its SHA-256 once the file has been read back and checked byte for byte.

[bounty-badge-v4]: https://make.fun/badge/u-pucuys-the-one-sentence-office-joke-off-58c79c87.svg

Built for the One-Sentence Office Joke-Off on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-the-one-sentence-office-joke-off-58c79c87).
