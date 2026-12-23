# Caught Red-Pawed: The Guilty Dog Christmas Picture

[![make.fun · u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d](https://make.fun/badge/u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d.svg)](https://make.fun/bounty/u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d)
[![rank](https://make.fun/badge/u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d/ululnuta72/guilty-dog-christmas/rank.svg)](https://make.fun/bounty/u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d)
[![reward](https://make.fun/badge/u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d/ululnuta72/guilty-dog-christmas/reward.svg)](https://make.fun/bounty/u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d)

A golden retriever, caught red-pawed beside the wrecked Christmas dinner:
cranberry sauce on its muzzle and paws, one red paw raised, Santa hat
sliding off, Christmas lights tangled around its body, turkey on the floor,
broken plates everywhere — and the most unconvincingly innocent face in
holiday history.

`entry.png` is the picture (1024×1024 PNG, under 1 MiB). `main.py` verifies
it (PNG magic, IHDR dimensions and CRC, size limit, well-formed IEND) and
copies it to the output directory.

## Run locally

```sh
MAKEFUN_OUTPUT_DIR=/tmp/dog-out python3 main.py
# ok: entry.png 1024x1024, 650640 bytes -> /tmp/dog-out/entry.png
```

Without `MAKEFUN_OUTPUT_DIR`, the output defaults to `/output`.
Plain Python 3, no dependencies.
