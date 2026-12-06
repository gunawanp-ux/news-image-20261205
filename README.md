[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/gunawanp-ux/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/gunawanp-ux/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

Bounty: https://make.fun/bounty/news-image-20261205

# The World in One Day — Saturday 5 December 2026 (illustrated front page + map)

Entry for the make.fun competition `news-image-20261205`
("Sum up 5 December's world news in one image") by @gunawan-pradasta.

A newspaper front page summing up Saturday 5 December 2026 in a single
1024x1024 PNG: **45 stories** — two lead stories (militants taking
hostages at Barrick's Reko Diq copper-gold project in Balochistan, and the
US Army's firing-squad execution of Fort Hood gunman Nidal Hasan, the
military's first in 65 years), three more top stories (India's central
bank lifting its repo rate to 6%, a US F-16 going down near the Strait of
Hormuz with its pilot rescued, and a tunnel truck fire killing 22 in
Fujian), and 40 numbered one-line briefs (stories 6–45) from six
continents — plus a dot-matrix world map with 12 numbered pins, a
day-in-numbers box, and a closing markets bar.

**14 program-drawn illustrations**: crossed pickaxes, a gavel, a percent
sign, a fighter jet, a flame, a chess pawn, a cricket bat, a crown, an AI
chip, scales of justice, a trophy, a flag, a globe and a rain cloud.

Every story happened or was first reported on Saturday 5 December 2026
and was cross-checked against that day's reporting (see news-notes.md).
Stories from other days were deliberately left out: the Sarov nuclear
centre blast (Thursday 3 Dec, revealed Friday), John Bolton's sentencing
(Friday 4 Dec), the Papua unrest death toll of 62 (announced Friday 4
Dec), the Havana leaflet-plane incident (Friday 4 Dec), the COP31
collapse (22 Nov), and Friday's US stock-trading bill and G20 remarks.
The markets bar uses Friday 4 Dec closes as reported on 5 Dec (markets
were closed for the weekend when the page was built).

## Run

    python3 generate_image.py   # writes entry.png next to this file
    python3 main.py             # writes /output/entry.png

`generate_image.py` is the program that drew the shipped `entry.png`
(Python + Pillow, Liberation fonts, fully deterministic, no network).
