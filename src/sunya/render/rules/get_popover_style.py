# Mermaid shows the tooltip of a flow chart node in a small, slightly transparent box that has a light background,
# but no text color of its own. This style makes it a readable pop-over. Mermaid fades the tooltip in to an opacity
# of 0.9: only then the pop-over is made opaque, so that it still disappears.
_POPOVER_STYLE = """<style>
.mermaidTooltip {
  max-width: 520px !important;
  padding: 10px 14px !important;
  font-family: sans-serif;
  font-size: 14px !important;
  line-height: 1.45 !important;
  text-align: left !important;
  color: #333 !important;
  background: #fdf6e3 !important;
  border: 1px solid #c9a227 !important;
  transform: translateX(-30%);
  z-index: 2147483647 !important;
}
.mermaidTooltip[style*="opacity: 0.9;"] {
  opacity: 1 !important;
}
</style>

"""


def get_popover_style(markdown):
    """Return the style of the pop-overs, if the markdown has a Mermaid chart with clickable nodes."""
    has_popovers = "```mermaid" in markdown and "\n    click " in markdown
    return _POPOVER_STYLE if has_popovers else ""
