# Directive 121: if one published number is changed and the seal renewed, does anything notice? (exploratory, written before the first run)
30 December 2026. All packages of the public evidence repository, commit 2a15657.
**Why:** the seal (SHA256SUMS) lies beside the data. Whoever changes a number can renew it. Then only the package's own programs can notice, by counting again and comparing with the page.
**Each package:** its own "reproduce" commands that start one of its Python programs, in a closed room without network, at most 20 seconds each. Commands that need more, or do not end well on the unchanged package, are left out and named.
**Changes:** 6 per package, seed 121: one line and one number in it, drawn by chance from the text files under raw_results (also .gz); its first digit other than 0 becomes another digit. Then the seal is renewed.
**Counted:** (a) noticed: a command ends with an error that it did not have before, or the evidence checker refuses; (b) only visible: the output differs, but every command ends well, so a person would have to compare; (c) not noticed.
**Not an error of the package:** changes in numbers nobody uses (an id, a time). They are not sorted out, so the share noticed is a lower limit.
**Limits known before:** one kind of change; an attacker who also changes check.txt and the page is not tested, and no check inside the package can stop that person. Same project tests itself.
