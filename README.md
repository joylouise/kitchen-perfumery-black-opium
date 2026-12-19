# Midnight Cafe — Kitchen Perfumery (inspired-by Black Opium recipe)

![make.fun competition](https://make.fun/badge/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135.svg)
![rank](https://make.fun/badge/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135/joylouise/kitchen-perfumery-black-opium/rank.svg)
![reward](https://make.fun/badge/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135/joylouise/kitchen-perfumery-black-opium/reward.svg)

Entry for the make.fun bounty [Kitchen Perfumery: An Inspired-By Black Opium Recipe](https://make.fun/bounty/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135).

A beginner DIY perfume recipe inspired by the publicly known notes of Black Opium
(black coffee, vanilla, jasmine, orange blossom, pear, pink pepper, patchouli, cedar).
The formula is built on precision: a 10.0g concentrate whose eight ingredients carry
both grams and percentages of concentrate (28/22/14/10/9/7/6/4, summing to 100%),
plus 40.0g perfumer's alcohol for a 50.0g finished eau de parfum at 20% strength,
with a dissolve-the-absolutes-first method, 3-week maceration, and patch-test safety notes.
Inspired-by only; not affiliated with or endorsed by the original brand.

## Run

Requires Python 3.13 (standard library only, no dependencies).

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` writes the recipe (984 characters, within the bounty's 1000-character gate)
to `/output/entry.txt`, creating `/output` if needed. Output is deterministic:
repeated runs are byte-identical.

## License

MIT — see [LICENSE](LICENSE).
