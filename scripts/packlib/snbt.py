"""SNBT emission helpers shared by the FTB Quests chapter build scripts.

All functions are pure and use absolute paths from :mod:`packlib.paths`, so
importing this module never changes the process working directory.
"""

from __future__ import annotations

import struct
from pathlib import Path

from . import paths

__all__ = [
    "DX",
    "banner_dims",
    "banner_image",
    "banner_pos",
    "check_orthogonal_and_banners",
    "esc",
    "format_components",
    "is_ortho_adjacent",
    "render_chapter_groups_snbt",
    "render_chapter_snbt",
]

#: Horizontal spacing between adjacent quest circles on the same row.
DX = 1.45


def esc(s: str) -> str:
    """Escape backslashes, quotes, and ampersands for SNBT string literals."""
    return s.replace("\\", "\\\\").replace('"', '\\"').replace("&", "\\\\&")


def banner_pos(img_w: float, y: float) -> tuple[float, float]:
    """FTB Quests image anchor ``(x, y)`` for a banner PNG of width ``img_w``.

    FTB Quests draws ChapterImages centered on (x, y) at ~0.862x their configured
    size, so offset the center by half the rendered width to pin the left edge to
    the left edge of column-0 quest circles (x = -0.46, tuned in-game).
    """
    return round(-0.46 + img_w * 0.431, 2), round(y + 0.05, 2)


def banner_dims(banner_png_path) -> tuple[float, float]:
    """Return ``(width, height)`` in FTB Quests image units for a banner PNG.

    Reads the PNG IHDR header directly (no Pillow needed). Height is fixed at
    0.95 units; width scales with the PNG aspect ratio.
    """
    p = Path(banner_png_path)
    with open(p, "rb") as f:
        hdr = f.read(24)
    w, h = struct.unpack(">II", hdr[16:24])
    img_h = 0.95
    img_w = round(img_h * (w / h), 2)
    return img_w, img_h


def banner_image(slug: str, y: float, hover_lines, banners_dir=None) -> dict:
    """Build a full FTB Quests ChapterImage dict for a rendered banner PNG.

    ``hover_lines`` is a string or list of strings (escorted at render time).
    """
    bdir = Path(banners_dir) if banners_dir is not None else paths.BANNERS_DIR
    img_w, img_h = banner_dims(bdir / f"{slug}.png")
    x, pos_y = banner_pos(img_w, y)
    return {
        "x": x,
        "y": pos_y,
        "width": img_w,
        "height": img_h,
        "image": f"barry_cooked:textures/quests/banners/{slug}.png",
        "hover": hover_lines if isinstance(hover_lines, list) else [hover_lines],
    }


def format_components(comp: dict, indent: str = "\t\t\t\t") -> list[str]:
    """Render a data-component dict as SNBT lines (``components: { ... }``).

    Returns the list of lines; callers extend their output buffer with them.
    """
    lines = [f"{indent}components: {{"]
    for ck, cv in comp.items():
        if isinstance(cv, dict):
            lines.append(f'{indent}\t"{ck}": {{')
            for nk, nv in cv.items():
                nv_str = f'"{nv}"' if isinstance(nv, str) else str(nv)
                lines.append(f"{indent}\t\t{nk}: {nv_str}")
            lines.append(f"{indent}\t}}")
        else:
            cv_str = f'"{cv}"' if isinstance(cv, str) else str(cv)
            lines.append(f'{indent}\t"{ck}": {cv_str}')
    lines.append(f"{indent}}}")
    return lines


def is_ortho_adjacent(q: dict, dep: dict) -> bool:
    """True if two quests sit directly adjacent in a clean orthogonal layout.

    Adjacent means: same row and directly left (within ``DX + 0.1``), or same
    column and directly above (within 1.45). Different sections are never
    adjacent. Quests need ``x``, ``y``, and ``section`` keys.
    """
    if q["section"] != dep["section"]:
        return False
    # Directly left on the same row
    if abs(q["y"] - dep["y"]) < 0.01 and 0 < (q["x"] - dep["x"]) <= DX + 0.1:
        return True
    # Directly above in the same column
    if abs(q["x"] - dep["x"]) < 0.01 and 0 < (q["y"] - dep["y"]) <= 1.45:
        return True
    return False


def check_orthogonal_and_banners(chapter: dict, quest_registry: dict | None = None) -> int:
    """Set ``hide_lines`` on every quest and assert no visible line crosses a banner.

    A quest's dependency lines are hidden (``hide_dependency_lines: true``) when:

    - a dependency lives outside this chapter (missing from the registry), or
    - the dependency is not orthogonally adjacent (:func:`is_ortho_adjacent`).

    Quests flagged ``allow_fan: True`` always keep their lines visible.
    ``quest_registry`` maps quest id -> quest dict (with ``x``/``y``/``section``)
    for dependency lookups; it defaults to a registry built from the chapter's
    own quests. Returns the number of quests whose lines were hidden.
    """
    quests = chapter["quests"]
    local_ids = {q["id"] for q in quests}
    if quest_registry is None:
        quest_registry = {q["id"]: q for q in quests}
    filename = chapter.get("filename", "<chapter>")
    images = chapter.get("images", [])
    hidden_count = 0
    for q in quests:
        if not q["deps"] or q.get("allow_fan"):
            q["hide_lines"] = False
        else:
            q["hide_lines"] = any(
                did not in local_ids or not is_ortho_adjacent(q, quest_registry[did]) for did in q["deps"]
            )
        if q["hide_lines"]:
            hidden_count += 1
        else:
            for did in q["deps"]:
                dep = quest_registry[did]
                y_lo, y_hi = min(q["y"], dep["y"]), max(q["y"], dep["y"])
                for img in images:
                    iy_lo = img["y"] - img["height"] * 0.431
                    iy_hi = img["y"] + img["height"] * 0.431
                    assert not (y_lo < iy_hi and y_hi > iy_lo), (
                        f"{filename}: visible line {did}->{q['id']} crosses banner {img['image']}"
                    )
    return hidden_count


def render_chapter_snbt(chapter: dict) -> str:
    """Render one FTB Quests chapter dict as SNBT text (trailing newline included).

    ``chapter`` keys:

    - ``filename``, ``group``, ``id``, ``order_index``, ``icon_id`` — header fields.
    - ``images`` — list of ChapterImage dicts (see :func:`banner_image`).
    - ``quests`` — list of quest dicts. Each quest needs ``id``, ``x``, ``y``,
      ``icon`` (string or ``{"id", "count"?, "components"?}`` dict), ``deps``
      (list of quest ids), plus optional ``shape``, ``size``, ``invisible``,
      and ``hide_lines``/``hide_dependency_lines`` flags, and either:

      * a single task: ``task_id`` + ``task`` dict with a ``type`` key
        (``checkmark`` / ``item`` / ``observation`` / ``advancement``), or
      * multiple tasks: ``tasks`` list, each dict with ``id`` + task fields.
    """
    lines = [
        "{",
        "\tdefault_hide_dependency_lines: false",
        '\tdefault_quest_shape: "circle"',
        f'\tfilename: "{chapter["filename"]}"',
        f'\tgroup: "{chapter["group"]}"',
        "\ticon: {",
        f'\t\tid: "{chapter["icon_id"]}"',
        "\t}",
        f'\tid: "{chapter["id"]}"',
    ]
    images = chapter.get("images") or []
    if not images:
        lines.append("\timages: [ ]")
    else:
        lines.append("\timages: [")
        for img in images:
            lines.append("\t\t{")
            lines.append("\t\t\talpha: 255")
            lines.append("\t\t\tcorner: true")
            lines.append(f"\t\t\theight: {img['height']}d")
            if img.get("hover"):
                lines.append("\t\t\thover: [")
                for hl in img["hover"]:
                    lines.append(f'\t\t\t\t"{esc(hl)}"')
                lines.append("\t\t\t]")
            lines.append(f'\t\t\timage: "{img["image"]}"')
            lines.append("\t\t\torder: 0")
            lines.append("\t\t\trotation: 0.0d")
            lines.append(f"\t\t\twidth: {img['width']}d")
            lines.append(f"\t\t\tx: {img['x']}d")
            lines.append(f"\t\t\ty: {img['y']}d")
            lines.append("\t\t}")
        lines.append("\t]")
    lines.extend(
        [
            f"\torder_index: {chapter['order_index']}",
            "\tquest_links: [ ]",
            "\tquests: [",
        ]
    )
    for q in chapter["quests"]:
        lines.append("\t\t{")
        if q["deps"]:
            lines.append("\t\t\tdependencies: [")
            for did in q["deps"]:
                lines.append(f'\t\t\t\t"{did}"')
            lines.append("\t\t\t]")
        if q.get("hide_lines") or q.get("hide_dependency_lines"):
            lines.append("\t\t\thide_dependency_lines: true")
        lines.append("\t\t\ticon: {")
        icon = q["icon"]
        if isinstance(icon, dict):
            if icon.get("components"):
                lines.extend(format_components(icon["components"], "\t\t\t\t"))
            lines.append(f"\t\t\t\tcount: {icon.get('count', 1)}")
            lines.append(f'\t\t\t\tid: "{icon["id"]}"')
        else:
            lines.append(f'\t\t\t\tid: "{icon}"')
        lines.append("\t\t\t}")
        lines.append(f'\t\t\tid: "{q["id"]}"')
        if q.get("invisible"):
            lines.append("\t\t\tinvisible: true")
        if q.get("shape"):
            lines.append(f'\t\t\tshape: "{q["shape"]}"')
        if q.get("size") is not None:
            lines.append(f"\t\t\tsize: {q['size']}d")
        if "tasks" in q:
            lines.append("\t\t\ttasks: [")
            for t in q["tasks"]:
                lines.append("\t\t\t\t{")
                lines.append(f'\t\t\t\t\tid: "{t["id"]}"')
                _emit_task_body(lines, t, "\t\t\t\t\t")
                lines.append("\t\t\t\t}")
            lines.append("\t\t\t]")
        else:
            lines.append("\t\t\ttasks: [{")
            lines.append(f'\t\t\t\tid: "{q["task_id"]}"')
            _emit_task_body(lines, q["task"], "\t\t\t\t")
            lines.append("\t\t\t}]")
        lines.append(f"\t\t\tx: {q['x']}d")
        lines.append(f"\t\t\ty: {q['y']}d")
        lines.append("\t\t}")
    lines.append("\t]")
    lines.append("}")
    return "\n".join(lines) + "\n"


def _emit_task_body(lines: list[str], t: dict, indent: str) -> None:
    """Append the type-specific fields of one task (the ``id`` line is the caller's job)."""
    if t["type"] == "checkmark":
        lines.append(f'{indent}type: "checkmark"')
    elif t["type"] == "item":
        lines.append(f"{indent}item: {{")
        if t.get("components"):
            lines.extend(format_components(t["components"], f"{indent}\t"))
        lines.append(f"{indent}\tcount: {t['count']}")
        lines.append(f'{indent}\tid: "{t["item"]}"')
        lines.append(f"{indent}}}")
        if t.get("match_components"):
            lines.append(f'{indent}match_components: "{t["match_components"]}"')
        lines.append(f'{indent}type: "item"')
    elif t["type"] == "observation":
        lines.append(f'{indent}observation_type: "entity_type"')
        lines.append(f"{indent}observe_type: 5")
        lines.append(f"{indent}timer: 0L")
        lines.append(f'{indent}to_observe: "{t["entity"]}"')
        lines.append(f'{indent}type: "observation"')
    elif t["type"] == "advancement":
        lines.append(f'{indent}advancement: "{t["advancement"]}"')
        lines.append(f'{indent}criterion: ""')
        lines.append(f'{indent}type: "advancement"')
    else:
        raise ValueError(f"unknown task type: {t['type']!r}")


def render_chapter_groups_snbt(groups) -> str:
    """Render the ``chapter_groups.snbt`` body from a list of group ids.

    ``groups`` is a list of group id strings (or dicts with an ``id`` key),
    e.g. ``["1900000000000001", "1900000000000002"]``.
    """
    lines = ["{", "\tchapter_groups: ["]
    for g in groups:
        gid = g["id"] if isinstance(g, dict) else g
        lines.append(f'\t\t{{ id: "{gid}" }}')
    lines.append("\t]")
    lines.append("}")
    return "\n".join(lines) + "\n"
