import sys
import types

minify = types.ModuleType("minify_html")
minify.minify = lambda html, **_kwargs: html
sys.modules.setdefault("minify_html", minify)
