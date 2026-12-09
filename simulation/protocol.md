# Protocol for the two data checks

Written on 2026-12-09, before the European rows of either dataset were loaded or inspected. The coding rules and the code tables below are fixed in `codes.py`, which `run_all.py` reads. The author knew the broad interwar history (for example that Italian and German democracy broke down) before writing the rules; the protocol fixes the rules and the alternatives before any computation, but it cannot make the coding blind.

## Check A: the 1848 experience and interwar democratic breakdown

Units. European states (Correlates of War codes 200 to 399) present in the Boix-Miller-Rosato dichotomous democracy data, version 4.0, in any year from 1919 to 1938. Micro-states (Andorra, Liechtenstein, Monaco, San Marino) are excluded.

Territory rule. Each interwar state is assigned the 1848 polity that governed its capital city in 1848.

1848 codes, assigned to that polity:

- `R`, revolution defeated: in 1848 or 1849 a popular insurrection or revolutionary mobilisation forced a constituent or legislative assembly, a constitution or a change of government, and by the end of 1851 those gains in political rights had been withdrawn by force or decree (assembly dissolved, constitution revoked or never applied, franchise cut back).
- `S`, reform retained: a constitutional or electoral reform was enacted in 1848 or 1849 and remained in force at the end of 1851.
- `N`, no episode: neither of the above (no concession was forced, or the polity was not touched by the 1848 wave).

Outcomes, from the `democracy` and `democracy_trans` variables:

- Primary risk set: states coded democratic in at least one year 1919 to 1938. Outcome `breakdown` if `democracy_trans == -1` in any year 1919 to 1938, else `survival`.
- Secondary: all units; outcome `autocracy in 1938` if `democracy == 0` in 1938.

Tests. One-sided and two-sided Fisher exact tests, computed with exact rational arithmetic, for `R` against `S` and `N` combined. A second contrast tests `S` against `R` and `N` combined. Small-n caveat: with about 25 units, an exact test can detect only large differences; non-significance is not evidence of no association.

Alternative codings, all enumerated (2 to the power 7 = 128 codings), with the range of p-values reported:

| State | Primary | Alternative | Reason for the alternative |
|---|---|---|---|
| France | R | S | universal male suffrage was formally kept through the 1851 plebiscite |
| Germany | R | S | Prussia kept an imposed written constitution and a parliament after 1850 |
| Italy | R | S | Piedmont-Sardinia, the later core of Italy, kept the Statuto Albertino |
| Ireland | N | R | the Young Ireland rising of July 1848 |
| Poland | N | R | the Posen rising of 1848 under Prussia |
| Spain | N | R | the suppressed risings of March and May 1848 |
| Yugoslavia | N | R | Croatia and Vojvodina took part in the Habsburg revolution |

Primary codes (polity of the capital in 1848): Albania N (Ottoman); Austria R; Belgium S; Bulgaria N (Ottoman); Czechoslovakia R (Bohemia, Austrian Empire); Denmark S; Estonia N (Russian Empire); Finland N (Russian Empire); France R; Germany R (Prussia); Greece N; Hungary R; Ireland N; Italy R (Papal States, Roman Republic of 1849); Latvia N; Lithuania N; Luxembourg S; Netherlands S; Norway N; Poland N (Congress Poland); Portugal N; Romania R (Wallachia); Spain N; Sweden N; Switzerland S; United Kingdom N; Soviet Union N; Yugoslavia N (Serbia). A state present in the data but missing from this list is reported and excluded.

## Check B: tax shares across the world wars

Data: Andersson and Brambor, Financing the State, version 1.0 at the Swedish National Data Service (SND 1148), variable `centaxgdp` (central government tax revenue as a share of GDP).

Windows. War 1: change from 1913 to 1918 (in-war change), and displacement from the mean of 1909 to 1913 to the mean of 1920 to 1924. War 2: change from 1938 to 1944, and displacement from the mean of 1934 to 1938 to the mean of 1947 to 1951. A window mean needs at least 3 of its 5 years.

Groups. Belligerents with mass mobilisation, or occupied belligerents. War 1: Austria, Belgium, France, Germany, Italy, Portugal, United Kingdom, United States, Canada, Australia, New Zealand. War 2: Australia, Belgium, Canada, Denmark, Finland, France, Germany, Italy, Japan, Netherlands, New Zealand, Norway, United Kingdom, United States. Austria is excluded from War 2 (annexed 1938 to 1945). All other countries in the data are the comparison group (neutrals and token belligerents).

Tests. For each war and measure: the count of countries whose share rose, an exact two-sided sign test within belligerents, and an exact permutation test (all splits enumerated) of the difference in mean change between belligerents and the comparison group.

## Addendum of 9 December 2026, after review

Written before the following computations were run. The referee reported an exploratory pass of the legacy split below, with the 10-year threshold, so these checks are not blind; they are fixed here so that they can be reproduced and are reported whatever their outcome.

Check A, democratic legacy. A coded state has a pre-1914 democratic legacy if the polity that governed its capital in 1880 to 1913 (the territorial rule of the primary coding) has at least 10 years with `democracy == 1` in the Boix-Miller-Rosato data in 1880 to 1913. Polities: each state's own BMR record where it existed; Czechoslovakia from Austria; Poland, Estonia, Latvia, Lithuania, Finland and the Soviet Union from Russia; Yugoslavia from Serbia; Ireland from the United Kingdom; Albania from the Ottoman Empire (no European record, so no legacy). Tests on the primary risk set: (1) a two-sided Fisher exact test of breakdown by legacy; (2) exact stratified tests of the `S` code and of the `R` code within legacy strata (the conditional distribution of the number of coded breakdowns given each stratum's margins, a convolution of hypergeometric distributions): two-sided for `S`, one-sided (excess) for `R`, both enumerated over the 128 codings. Two further primary-coding contrasts: `R` against `S` alone and `R` against `N` alone (one-sided Fisher). Exact power of the one-sided `R` test at the 0.05 level, given the primary group sizes and the observed breakdown rate outside `R`, for true `R` breakdown rates of 0.8 and 1.

Check B. (1) A value of `centaxgdp` equal to 0 with `centaxtot` missing is treated as missing (Portugal 1935). (2) Each displacement comparison is repeated with the comparison group restricted to European countries (Denmark, Finland, Ireland, the Netherlands, Norway, Portugal, Spain, Sweden and Switzerland, as available in each window), as an exact permutation test.

## Note of 9 December 2026, closure review round 2

Finland was a grand duchy of the Russian Empire until December 1917, so it was not a sovereign neutral in the First World War. The European comparison fixed above is kept as specified, and the same comparison without Finland is reported beside it (`displacement_europe_sovereign`). This variant was added after the result with Finland was known.
