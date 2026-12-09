# Editorial record

Status: author's first full pass done on 2026-12-09; independent referee review pending. Coverage stays `pending` and no source claim is marked verified.

## Contribution and reader

For a reader who meets the thesis that 1848, fascism, the world wars and public ownership form one story, the paper separates it into five propositions and gives each a verdict from evidence that can be checked in the repository: primary legal texts of 1848 with locators, two recorded exact tests on frozen public data, an accounting identity verified symbolically, and frozen official fiscal figures. Confidence is high for the legal texts, the war-time tax shares and the accounting identities; moderate for the 1848 coding check, which has 23 units and could not be blind.

## Material worth preserving

- The ranking of claims in the 1848 French constitution: property and public debt unconditional, assistance within the republic's resources, guaranteed work turned into freedom of work.
- The 45-centime decree as direct evidence that the republic of 1848 could and did raise direct taxes.
- The Frankfurt electoral law's exclusion of poor-relief recipients.
- The gain decomposition with its four terms, and the fair-price worked case where the equity risk premium masquerades as a surplus.
- China's SOE taxes payable at 6.88 times state capital revenue.

## Reverse outline

- Five propositions: states the thesis and splits it; names the tests and the prior work.
- France: the February promises, the workshops, the 45 centimes, the June closure and the constitution; verdict on *Impossibility*.
- Germany, Austria, Switzerland: no social rights at Frankfurt, the poor excluded from the vote, the Austrian emancipation as a lasting fiscal settlement, the Swiss success without social rights.
- 1848 and the interwar outcome: literature on interwar mechanisms, the protocol and the exact tests; the S association and its confounds.
- Klara Hitler: the record of her care and the three links the counterfactual needs.
- Wars and the tax state: Goldscheid, Schumpeter, Peacock and Wiseman, Scheve and Stasavage, then the recorded test and the seed table.
- Taxing and owning: identities, worked examples, the four terms, Brown and resource rent taxation, the scale limit.
- Investor states: Singapore, Norway, China, IRI and Eskom against the model.
- Verdicts and the conditional versions.

## Strongest rival

Interwar conditions explain fascism without 1848: the war of 1914 to 1918 and the revolutionary threat after it (Acemoglu et al. 2022), associational networks (Satyanath et al. 2017; Riley 2010), conservative party organisation (Ziblatt 2017), class coalitions (Luebbert 1991) and austerity (Galofré-Vilà et al. 2021). The recorded check agrees with this rival: the defeated-revolution code does not sort the outcomes. On ownership the rival is the Modigliani-Miller and Brown logic, which the paper adopts as its model.

## Decisions and remaining checks

- Propositions are named, not numbered, so that labels do not create unbound numerals.
- The official texts of 21 June and 3 July 1848 were not found; the paper relies on Potton for those events and says so.
- The Swiss text is paraphrased because its OCR is poor.
- Satyanath et al. 2017, Sperber 2005, Meade 1964, Musacchio and Lazzarini 2014, Detter and Fölster 2015, Brown 1948, Garnaut and Clunies Ross 1975, Modigliani and Miller 1958 and Arrow and Lind 1970 are bound at identity depth only.
- Executed: recorded run `main` (verification/main.json), 7 unit tests, numeral audit with 0 unbound occurrences, page inspection of the built PDF at 80 dpi.
- Still needed: an independent referee read, verification of source claims against the cited pages, and the coverage review.

## Revision round 1 (2026-12-09)

- The constitution's ranking of claims is restated exactly: work within resources, relief failing the family, and the art. 13 assistance clause quoted (F1); both aims of preamble I quoted (F12).
- The 45 centimes are set in their Treasury crisis, with the minister's report, the decree's recitals, Renard's yield figures and Gossez's study of the resistance; the Impossibility verdict now names the political cost (F2).
- The 1848 check reports pairwise contrasts and exact power, and a legacy-stratified test, run under a protocol addendum, replaces the claim that the pattern fits the comparative literature. Result: legacy explains the S association; neither 1848 code adds anything within legacy strata (F3, F7).
- Debt: the shrinkage reading is stated as the paper's operationalisation, the competing reading is given, and the verdict is narrowed to "Not supported" (F4); European neutrals are reported next to the pooled comparison (F5); Portugal 1935 is treated as missing (F8).
- The thesis is presented as a composite and set against the Sonderweg debate and Polanyi (F6, F18); the seed-table paragraph is moved to sources.md.
- Coined terms: none. The proposition names (Impossibility, Revolution, Care, Debt, Ownership) and the R/S/N codes are labels for this paper's tests, not new concepts, so `coined_terms` stays empty.
- Reference budget: eight added; Corneo 2017 left out (F16 answered with Lucas 2014).

## Revision round 2 (2026-12-09)

- The legacy check is reported as a confound the data cannot resolve, not as an explanation: all 5 S states are legacy states, the stratified test has almost no power, legacy may carry part of any 1848 effect, and the check was not blind (N1, F3).
- The abstract states the main limit again (N2).
- Claims resting on works nobody could read were removed or rewritten to claim only what the paper shows (Sperber, Meade, Detter and Fölster, Modigliani and Miller, Arrow and Lind, Garnaut and Clunies Ross). Corneo stays uncited for the same reason (F16).
- Figure 1(a): y-axis headroom so the legend clears the dashed profit line; the run was re-recorded.

## Revision round 3 (2026-12-09)

- Modigliani and Miller, Arrow and Lind, Meade and Corneo are cited in prose for their well-known content, without source claims, as standards.md allows; the gaps are listed in sources.md (NP1, F16).
- The legacy measure is said to separate outcomes more sharply than the S code, not "far better than any 1848 code" (NP2).
- Finland is flagged in the First World War comparison and the result without it is given (NP3).
- Layout: chapter pages print through a vendored CSL; the verdict table's evidence column is wider; the download script path no longer breaks.
