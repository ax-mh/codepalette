"""Small color utilities: hex/RGB conversion and WCAG contrast."""


def hex_to_rgb(value: str) -> tuple[int, int, int]:
    h = value.lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    if len(h) != 6:
        raise ValueError(f"invalid hex color: {value!r}")
    return int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)


def rgb_to_hex(rgb: tuple[int, int, int]) -> str:
    if any(not 0 <= c <= 255 for c in rgb):
        raise ValueError(f"channel out of range: {rgb}")
    return "#{:02x}{:02x}{:02x}".format(*rgb)


def _luminance(rgb: tuple[int, int, int]) -> float:
    def lin(c: int) -> float:
        s = c / 255
        return s / 12.92 if s <= 0.04045 else ((s + 0.055) / 1.055) ** 2.4

    r, g, b = (lin(c) for c in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast_ratio(a: str, b: str) -> float:
    """WCAG 2.x contrast ratio between two hex colors (1.0 to 21.0)."""
    la, lb = sorted((_luminance(hex_to_rgb(a)), _luminance(hex_to_rgb(b))), reverse=True)
    return round((la + 0.05) / (lb + 0.05), 2)


def darken(value: str, amount: float) -> str:
    """Mix a color toward black by `amount` (0 to 1)."""
    if not 0 <= amount <= 1:
        raise ValueError("amount must be between 0 and 1")
    return rgb_to_hex(tuple(round(c * (1 - amount)) for c in hex_to_rgb(value)))


def lighten(value: str, amount: float) -> str:
    """Mix a color toward white by `amount` (0 to 1)."""
    if not 0 <= amount <= 1:
        raise ValueError("amount must be between 0 and 1")
    return rgb_to_hex(tuple(round(c + (255 - c) * amount) for c in hex_to_rgb(value)))


def mix(a: str, b: str, amount: float = 0.5) -> str:
    """Mix color `a` toward color `b` by `amount` (0 to 1, an even blend by default)."""
    if not 0 <= amount <= 1:
        raise ValueError("amount must be between 0 and 1")
    return rgb_to_hex(
        tuple(round(ca + (cb - ca) * amount) for ca, cb in zip(hex_to_rgb(a), hex_to_rgb(b)))
    )


def invert(value: str) -> str:
    """The complementary color: each channel mirrored (255 - c)."""
    return rgb_to_hex(tuple(255 - c for c in hex_to_rgb(value)))


def grayscale(value: str) -> str:
    """Perceptual grayscale using Rec. 709 luma weights.

    >>> grayscale("#ff0000")
    '#363636'
    """
    r, g, b = hex_to_rgb(value)
    y = round(0.2126 * r + 0.7152 * g + 0.0722 * b)
    return rgb_to_hex((y, y, y))
