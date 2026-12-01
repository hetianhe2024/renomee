"""Drop Chinese-only pages from non-default language builds."""

import copy

from mkdocs.plugins import event_priority

# These pages have no English source. Keep them on the Chinese build only.
DEFAULT_ONLY = (
    "about/more-mentions.md",
    "about/related-threads.md",
)

_original_nav = None


def _plugin(config):
    plugins = getattr(config, "plugins", None)
    if plugins is None:
        return None
    return plugins.get("i18n")


def _default_build(config):
    plugin = _plugin(config)
    if plugin is None or plugin.current_language is None:
        return True
    return plugin.current_language == plugin.default_language


def _src(file):
    src = getattr(file, "src_uri", None) or getattr(file, "src_path", "")
    return src.replace("\\", "/")


def _default_only(file):
    src = _src(file)
    return src in DEFAULT_ONLY


def _strip_nav(nav):
    if not isinstance(nav, list):
        return nav
    kept = []
    for item in nav:
        if isinstance(item, str):
            if item not in DEFAULT_ONLY:
                kept.append(item)
            continue
        if isinstance(item, dict):
            stripped = {}
            for title, value in item.items():
                if isinstance(value, str):
                    if value not in DEFAULT_ONLY:
                        stripped[title] = value
                else:
                    child = _strip_nav(value)
                    if child:
                        stripped[title] = child
            if stripped:
                kept.append(stripped)
            continue
        kept.append(item)
    return kept


@event_priority(-150)
def on_config(config):
    global _original_nav
    if _original_nav is None:
        _original_nav = config.nav
    if _default_build(config):
        config.nav = _original_nav
        return config
    config.nav = _strip_nav(copy.deepcopy(_original_nav))
    return config


@event_priority(0)
def on_page_markdown(markdown, page, config, files):
    """English build still falls back to the Chinese changelog, which links here."""
    if _default_build(config) or _src(page.file) != "about/changelog.md":
        return markdown
    return markdown.replace(
        "(related-threads.md)", "(../../../about/related-threads/)"
    ).replace("(more-mentions.md)", "(../../../about/more-mentions/)")


@event_priority(-50)
def on_page_context(context, page, config, nav):
    """These pages have no English copy, so do not point hreflang at the English home."""
    if not _default_only(page.file):
        return context
    plugin = _plugin(config)
    default_lang = plugin.default_language if plugin else "zh"
    alternates = getattr(config.extra, "alternate", None)
    if not alternates:
        return context
    alternates[:] = [item for item in alternates if item.get("lang") == default_lang]
    return context


@event_priority(-150)
def on_files(files, config):
    plugin = _plugin(config)
    if plugin is None:
        return files

    if _default_build(config):
        for file in files:
            if not _default_only(file):
                continue
            alternates = getattr(file, "alternates", None)
            if not alternates:
                continue
            for locale in list(alternates):
                if locale != plugin.default_language:
                    del alternates[locale]
        return files

    for file in list(files):
        if _default_only(file):
            files.remove(file)

    pages = plugin.i18n_files_per_language.get(plugin.current_language)
    if pages is not None:
        for file in list(pages):
            if _default_only(file):
                pages.remove(file)
    return files
