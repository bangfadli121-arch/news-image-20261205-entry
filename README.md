# news-image-20261205-entry

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/bangfadli121-arch/news-image-20261205-entry/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/bangfadli121-arch/news-image-20261205-entry/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

A newspaper front page summing up the world's news of Saturday 5 December
2026 in a single 1024x1024 image, for the make.fun competition
[news-image-20261205](https://make.fun/bounty/news-image-20261205)
("Sum up 5 December's world news in one image").

![5 December 2026 in One Image](entry.png)

## The day's news

Every story below was verified against major outlets on 5 December 2026
(BBC, CNN, Reuters, Associated Press, The Wall Street Journal).

1. **Russia (lead)** — Five killed in a blast at Russia's secret nuclear
   research centre in Sarov. A gunpowder charge self-detonated at an
   explosives workshop on Thursday evening; officials say no radiation was
   released and there was no threat to the public. *(BBC, CNN, Reuters, AP)*
2. **Ukraine** — Russian drone strikes killed at least 25 people across
   Ukraine and injured more than 90; the German embassy in Kyiv was
   damaged. *(BBC)*
3. **Indonesia** — At least 62 people killed, 69 injured and 11,111
   displaced in riots across Papua, police said on Friday, after days of
   unrest sparked by a hoax about students killed in Kendari. *(AP, Reuters)*
4. **United States** — Former national security adviser John Bolton, 78,
   was sentenced to six months in prison and fined $2.25m for mishandling
   classified information. *(AP, CNN)*
5. **Culture** — President Trump posthumously pardoned jazz legend Billie
   Holiday, nearly 80 years after she was convicted of possessing
   narcotics. *(BBC)*
6. **Economy** — The US economy unexpectedly lost jobs in November, though
   unemployment fell to 4%, complicating the Federal Reserve's rate plans.
   *(Reuters)*
7. **Cuba** — Cuba condemned a plane dropping leaflets over the island as a
   violation of its airspace. *(BBC)*
8. **Also** — A Hong Kong court convicted the ex-husband of influencer Abby
   Choi of murder; Nvidia shares slid on AI fears; the US Supreme Court
   declined to stop the Fort Hood attacker's execution. *(BBC)*

## How it is built

`build.py` draws the whole front page from scratch with Pillow
(procedural illustration, DejaVu fonts already on the system, no network,
no external assets). `main.py` (stdlib only) copies the rendered
`entry.png` to `$MAKEFUN_OUTPUT_DIR` (default `/output/entry.png`).
The render is deterministic: running `build.py` twice produces
byte-identical PNGs.

```sh
python3 build.py            # renders entry.png (1024x1024, < 1 MiB)
python3 main.py             # writes /output/entry.png
```
