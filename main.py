import os

RECIPE = (
    "Midnight Honey-Butter Toast \u2014 Take one thick slice of white bread. "
    "Melt a knob of salted butter in a pan, lay the bread in, and fry until "
    "both sides are deep gold and crisp at the edges. Lift it out, drizzle "
    "with honey, dust with cinnamon, and finish with a pinch of flaky salt. "
    "The twist: the salt makes the honey taste twice as sweet, and the hot "
    "buttered crust crackles like cr\u00e8me br\u00fbl\u00e9e. Eat it standing up, "
    "over the sink, at midnight."
)

os.makedirs("/output", exist_ok=True)

if not 1 <= len(RECIPE) <= 600:
    raise SystemExit("recipe must be 1-600 characters")

with open("/output/entry.txt", "w", encoding="utf-8") as handle:
    handle.write(RECIPE)
