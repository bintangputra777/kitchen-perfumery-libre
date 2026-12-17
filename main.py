import os

TEXT = """Libre-inspired kitchen perfume, 30 g bottle (original interpretation of public notes, not the proprietary formula)
Weigh into a glass beaker: perfumer's alcohol 25.00 g; lavender oil 1.20 g; mandarin oil 0.60 g; blackcurrant bud absolute 0.15 g; petitgrain oil 0.30 g; orange blossom absolute 0.45 g; jasmine absolute 0.30 g; synthetic musk 0.90 g; vanilla absolute 0.60 g; cedarwood oil 0.45 g; ambergris accord 0.05 g. Total 30.00 g.
1) Add base, then heart, then top notes to alcohol; swirl 1 minute.
2) Cap, rest dark and cool 14 days, swirling daily; chill 24 h, filter if cloudy, bottle.
Safety: patch-test on inner elbow 24 h before wearing; stop if irritated; keep from flames."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
