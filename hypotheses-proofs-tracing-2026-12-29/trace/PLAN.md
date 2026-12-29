# Does every number on a result page come from the evidence? (Directive 44), written before the run

**Gap:** the claims register keeps source, fingerprint, history and conflicts of each claim, but it cannot notice by itself that a page says something the evidence does not.

**Program:** takes every number on a result page and looks for it in the raw reports (`*.txt`) of the same folder. A page number is *traced* if some evidence number, rounded to the same decimals, is equal; the sign is ignored. Whole numbers below 100, dates and links are not looked at.
**Test with planted errors:** 2,000 times, change one digit of one traced number on one page. *Found* = the program no longer traces it. The false alarms are the untraced numbers on the untouched pages; each one is read by hand.
**Forecast of the AI agent:** 80% of planted errors found (0.6 that it is at least that); at least one real mistake on our pages (0.4).
**Known limit:** a traced number can still be the wrong number in the wrong place. This checks copying, not truth.
