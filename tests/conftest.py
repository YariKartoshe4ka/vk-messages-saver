import sys
import types


def _minify(html, *args, **kwargs):  # noqa: U100,U101
    return html


minify = types.ModuleType("minify_html")
minify.minify = _minify
sys.modules.setdefault("minify_html", minify)
