# Nanum Pen Script

Unmodified Nanum Pen Script Regular, distributed by Google Fonts at https://github.com/google/fonts/tree/main/ofl/nanumpenscript . Copyright (c) 2010 NHN Corporation. Licensed under SIL Open Font License 1.1; see OFL.txt. Used to draw composed Korean glyph outlines in generated SVG comic artwork.

The original font remains unchanged. The generator uses complete composed Unicode glyphs as SVG paths (modern Hangul U+AC00–U+D7A3 plus required punctuation), avoiding font loading and incorrect manual jamo layouts. Validate each Korean panel's text and glyph outline count with `scripts/check.py`, and rasterize representative compound-vowel/final-consonant examples for readability. Do not replace the font or remove its copyright/license notices without reviewing the replacement's terms.
