import os

RECIPE = """Midnight Cafe, inspired by Black Opium's public notes - 50.0g EDP (~55ml).
Concentrate 10.0g (grams/% of concentrate): vanilla absolute 2.8/28, coffee CO2 extract 2.2/22, jasmine absolute 1.4/14, orange blossom absolute 1.0/10, patchouli oil 0.9/9, cedarwood oil 0.7/7, pear ester (10% dilution) 0.6/6, pink pepper oil 0.4/4. Plus perfumer's alcohol 95%: 40.0g = 20% strength. Top: pear, pink pepper. Heart: jasmine, orange blossom. Base: coffee, vanilla, patchouli, cedar.
Method: 1) Tare a glass bottle on a 0.1g scale; add vanilla and coffee, then 10g of the alcohol. Warm-water bath (not hot) 5 min, swirl till dissolved. 2) Add the rest, taring between each; top up with the remaining 30g alcohol. Cap, shake 30 seconds. 3) Macerate 3 weeks in the dark, shaking daily week one. If cloudy, coffee-filter into a spray bottle.
Safety: patch-test inner elbow, wait 24h; stop if it itches/reddens. Avoid eyes, broken skin, flames; check supplier IFRA limits if pregnant/allergy-prone."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
