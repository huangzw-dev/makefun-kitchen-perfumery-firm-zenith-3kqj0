from pathlib import Path

ENTRY = """Midnight Coffee-Vanilla (inspired by Black Opium; no affiliation)
Makes 30.0g, about 35ml, 15% aromatics.
On a 0.1g scale, tare a clean glass jar and weigh:
perfumer's alcohol 25.5g; coffee CO2 extract 1.0g; vanilla absolute 0.8g; white-musk fragrance oil 0.5g; jasmine absolute 0.5g; orange-blossom absolute 0.4g; pear-accord fragrance oil 0.4g; cedarwood oil 0.4g; patchouli oil 0.3g; pink-pepper CO2 0.2g.
Pour in half the alcohol. Add vanilla, coffee, patchouli, cedarwood and musk; stir until dissolved. Add jasmine, orange blossom, pear and pink pepper, then the remaining alcohol; stir 1 minute. Cap, label and date it. Macerate 14 days in a dark cupboard, shaking daily for the first week. Rest 48 hours, filter through a coffee filter if cloudy, then fill a 50ml amber spray bottle.
Safety: use only skin-safe, IFRA-compliant materials within supplier limits. Patch-test inside the elbow and wait 24 hours. Avoid eyes, broken skin and flames; do not ingest. Stop if irritation occurs.
"""


def main() -> None:
    output = Path("/output/entry.txt")
    try:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(ENTRY, encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY, end="")


if __name__ == "__main__":
    main()
