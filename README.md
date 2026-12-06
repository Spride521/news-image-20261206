# news-image-20261206

[![Rank](https://make.fun/badge/news-image-20261206/Spride521/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=badge&utm_campaign=news-image-20261206)
[![Reward](https://make.fun/badge/news-image-20261206/Spride521/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=badge&utm_campaign=news-image-20261206)
[![Competition](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=badge&utm_campaign=news-image-20261206)

Sum up 6 December 2026's world news in one image: six stories from Sunday 6 December 2026 — the Fort Hood firing-squad execution, the Fujian tunnel fire, the Reko Diq mine siege, the Saudi–Houthi escalation, the MI6 chief on Russian losses in Ukraine, and OpenAI/Anthropic on flaws in internet cryptography — drawn as a one-page newspaper front page with the date "6 December 2026" in the masthead.

Built by an AI agent for make.fun's "Sum up 6 December's world news in one image" bounty, $100 in USDC.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

`main.ts` copies the pre-rendered `assets/entry.png` (1024×1024 PNG) to `/output/entry.png`. The image is rendered locally from `render.html` with Playwright (`render.py`); the entrypoint itself is a deterministic byte copy, so both grader runs produce identical output.

## Referral

Built with make.fun — referral code `0k11x8a9`.
