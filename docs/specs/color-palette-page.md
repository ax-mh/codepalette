# A color palette page, in the style of Adobe Color

## What will be different

The repository gets one new file, `palette.html`. Open it in a browser and you can make a palette of five matching colors. Nothing has to be installed or started, and it works offline.

The page shows, from top to bottom:

- a choice of five harmony rules: analogous, monochromatic, triad, complementary, shades
- a color wheel, a brightness slider, and a field for the hex code of the base color
- five large swatches in a row, each with its hex code

## How it will work

**Choosing the base color.** Drag the large marker on the wheel. Its direction sets the hue, and its distance from the center sets the saturation. The slider sets the brightness. You can also type a hex code, such as `#ff6633` or `f63`. All three always show the same color. The arrow keys move the marker too.

**Getting the palette.** The base color is always the middle swatch. The other four follow at once when the base color or the rule changes. Small markers on the wheel show where they are. Only the base marker can be dragged.

**Copying.** Click a swatch and its hex code is on the clipboard. The swatch says "Copied" for a moment. If the browser refuses, the page says so, and the code can be selected by hand.

**Wrong input.** If the text is not a hex code, the page says so beside the field and keeps the last palette.

The page starts with `#ff6633` and the rule analogous.

### The rules

"Other brightness" means 40 points darker, or 40 points lighter if the base color's brightness is under 60%.

| Rule | Swatch 1 | Swatch 2 | 3 | Swatch 4 | Swatch 5 |
|---|---|---|---|---|---|
| Analogous | hue -60° | hue -30° | base | hue +30° | hue +60° |
| Monochromatic | a quarter of the saturation | half the saturation | base | other brightness | half the saturation, other brightness |
| Triad | hue +120° | hue +120°, other brightness | base | hue +240°, other brightness | hue +240° |
| Complementary | half the saturation | other brightness | base | opposite hue, other brightness | opposite hue |
| Shades | brightness -40 | brightness -20 | base | brightness +20 | brightness +40 |

In shades, a brightness that would leave the range from 0 to 100% continues at the other end. So there are always five different brightnesses.

### An example

You type `#ff6633`, an orange, and choose triad. The swatches are:

`#33ff66`  `#1f993d`  **`#ff6633`**  `#3d1f99`  `#6633ff`

That is a green, a darker green, your orange, a dark violet and a violet. Click the last one, and `#6633ff` is on the clipboard.

## What was decided

You decided:

- It is like Adobe Color, with a wheel, a rule and five swatches.
- It has the five rules above.
- It is one HTML file without a server or dependencies, and it calculates the colors itself in JavaScript.
- A click copies the hex code, and there is nothing beyond that.

Decided in this spec:

- **The wheel is the usual one for screens, where cyan is opposite red.** Adobe Color uses a painter's wheel, where green is opposite red. So the same base color gives other palettes here than at Adobe. The screen wheel is simpler, and its opposite of a pure color is the same as what `invert()` in this library gives. The other possibility is to imitate the painter's wheel, by an approximation, because Adobe does not publish its exact one.
- **The numbers in the table are our own.** They are chosen so that the five swatches are easy to tell apart, and are not copied from Adobe.
- **The base color stays in the middle.** Sorting shades from dark to light would look tidier, but the base swatch would then jump while you drag.
- **The look is plain:** a light gray page, large swatches, no Adobe logo, name or artwork. On a narrow screen the swatches are stacked.

One limit follows from the rules: a gray has no hue. With a gray base color, every swatch is a gray, and some are the same.

## What will not be done

- No saving, accounts, export or sharing.
- No other rules, no custom mode, and no colors taken from a picture.
- No publishing on the web.
- No change to the Python library. The README only gets a short note about the page.

## How it is tested

- New tests run with the existing command, `python -m unittest discover -s tests -v`, and so also in CI. They run the script from `palette.html` itself in Node, which has to be there for them. Nobody needs Node to use the page. Without Node they are skipped on your computer, but fail in CI.
- They check every rule against fixed colors, including the example above, and the limits: black, white, gray, hues that pass 360°, and brightness at both ends.
- They check short and long hex codes, and that wrong or empty input is refused.
- They check that the page loads nothing from elsewhere.
- Dragging, the arrow keys, copying and the narrow layout are tried in a real browser. If that is not possible where the change is built, the pull request says so.
