# Writing rules

These are the owner's rules for everything the site says in its own words. They apply to the pages, the scripts' sentences, the What's new entries, the weekly digest, the claims in researched items and these documents.

## The rules

- Write plain, full sentences with facts in them.
- Use no em dashes and no en dashes between words. A number range takes "to".
- Use no "X, not Y" turn in any form, such as "not X but Y", "not only", "rather than" or ", not the". State the claim directly.
- Do not hinge a sentence on a colon, and do not join clauses with semicolons.
- Use no stock vocabulary, such as "delve", "robust", "leverage", "crucial", "landscape", "seamless", "genuinely", "truly" or "notably". The full list is `BANNED` in `scripts/check_writing.py`.
- Use no stock phrases, hedges, vague attributions ("experts say", "studies show") or sentences opened on a crutch ("Moreover", "Furthermore").
- Use no emoji.
- Use sentence case for headings.
- On the pages about the revision, do not talk about the site itself or how it was built. A fact is stated as a fact. The pages whose subject is the site, such as the terms page, the forms, How to use this site, About the data, Downloads, What's new, Corrections and the press page, are exempt.

## The words for the counts

Names left off the draft, names deleted after it and the fall in the roll are different counts. Use the words [The words we use](../journalists/words-we-use.md) defines. A word that blurs the counts, such as one that calls names left off the draft "removed", fails the check in the site's own words. The pattern that lists these words is in `scripts/check_writing.py`.

## Quotations

A quotation is the source's own words and is left as written, dashes included. In the published JSON every value under a key such as `quote`, `headline`, `title` or `source` is treated as a quotation. A banned word that is a term of art is allowed by its whole phrase in `ALLOWED` in `check_writing.py`, with the reason.

## Figures in prose

Sentences on a page are computed from the data when the page loads, so a figure is never typed into prose. In the reading-page panels, a national figure is written as a key in braces, such as `{final.removed}`, and the build fills it in from `data/india/states.json`.

## The check

```bash
python3 scripts/check_writing.py
```

It reads the text of every page source, the strings in every page script and shared script, the sentences the Python page builders write into pages, and the string values of the published JSON outside the `raw/` folders. It fails on a dash, a banned word, an "X, not Y" turn, a semicolon between words in the pages' own prose, a stock phrase, a hedge, a vague attribution, a crutch opener, and the site talking about itself outside the exempt pages. Several of the researched-page builders and the digest check apply the same patterns to their own text.

It cannot see a fragment, a flourish, an epigram ending or a sentence hinged on a colon. Read what you write.
