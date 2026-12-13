// YURAGI patch: guard AliasRedirects emit against over-long / filename-hostile alias targets.
// AliasRedirects emits every frontmatter alias raw as <alias>.html — comma-joined
// multi-title aliases (200+ bytes) hit ENAMETOOLONG on the CI runner (Full build death,
// 22x consecutive deploy failures on 2026-12-13). Skip alias stubs whose emitted
// filename exceeds the FS basename budget or contains Windows-hostile glyphs.
export function patchText(src) {
  const MARK = "// YURAGI-ALIAS-GUARD"
  if (src.includes(MARK)) return src
  const anchor = "    ) as FullSlug\n"
  if (!src.includes(anchor)) {
    console.error("alias-redirect-guard: anchor not found in aliases.ts")
    return src
  }
  const guard =
    anchor +
    "\n" +
    "    " +
    MARK +
    ": alias stubs are written raw as <alias>.html — skip targets that exceed the\n" +
    "    // FS basename budget (ENAMETOOLONG on CI) or carry Windows-hostile glyphs.\n" +
    "    {\n" +
    "      const fname = (aliasTargetSlug as string) + \".html\"\n" +
    "      if (Buffer.byteLength(fname, \"utf8\") > 200 || /[<>|?*\"\\\\]/.test(fname)) continue\n" +
    "    }\n"
  return src.replace(anchor, guard)
}
