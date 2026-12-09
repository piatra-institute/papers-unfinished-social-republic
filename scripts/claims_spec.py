# Claim specification, executed by scripts/mkclaims.py (helpers para, sub, comp, src, interp, defn, assume).
# Passages are located by paragraph prefix and, inside a paragraph, by start and end strings.

A = "/check_a"
B1 = "/check_b/ww1/summary"
B2 = "/check_b/ww2/summary"
W = "/worked_example"
FP = "/worked_example/fair_price"
OF = "/official"
NOTE_RUN = "Recorded run main; exact value in results.json."

# ---------------------------------------------------------------- abstract
P = "A thesis about the long nineteenth century holds"
interp("abstract", para(P), "Summary of results that are bound individually below and in the body.")
src("abstract-45", sub(P, "The French texts of 1848 show", "by 45%"), "actes1848", "p. 109", "fulltext",
    "Decree of 16 March 1848: 45 centimes per franc of the principal of the four direct taxes, a 45% surcharge for 1848; read from the page image.",
    "quarante-cinq centimes du total des rôles des quatre contributions directes de ladite année")
s = sub(P, "interwar democratic breakdown struck", "with no 1848 episode")
comp("abs-r-bd", s, f"{A}/by_code/R/breakdowns", "states", "primary coding; R states in the risk set that broke down 1919-1938")
comp("abs-r-n", s, f"{A}/by_code/R/n", "states", "primary coding; R states in the risk set")
comp("abs-n-bd", s, f"{A}/by_code/N/breakdowns", "states", "primary coding; N states in the risk set that broke down")
comp("abs-n-n", s, f"{A}/by_code/N/n", "states", "primary coding; N states in the risk set")
s = sub(P, "(one-sided Fisher", "alternative codings)")
comp("abs-p", s, f"{A}/primary/R_vs_rest/breakdown/p_greater", "p-value", "one-sided Fisher exact test, R against S and N, breakdown", decimals=3)
comp("abs-pmin", s, f"{A}/alternatives/R_breakdown_p_greater_min", "p-value", "minimum over the 128 codings", decimals=3)
comp("abs-pmax", s, f"{A}/alternatives/R_breakdown_p_greater_max", "p-value", "maximum over the 128 codings", decimals=3)
comp("abs-ncod", s, f"{A}/alternatives/n_codings", "codings", "all combinations of the seven alternative codes")
s = sub(P, "Central tax shares of GDP rose", "in 11 of 13")
comp("abs-ww1-n", s, f"{B1}/displacement/belligerent_rises", "countries", "WWI belligerents whose 1920-24 mean exceeds the 1909-13 mean; equals belligerent_n (9)")
comp("abs-ww2-r", s, f"{B2}/displacement/belligerent_rises", "countries", "WWII belligerents whose 1947-51 mean exceeds the 1934-38 mean")
comp("abs-ww2-n", s, f"{B2}/displacement/belligerent_n", "countries", "WWII belligerents with data in both windows")
comp("abs-23", sub(P, "the coarse 1848 check: 23 states"), f"{A}/n_risk_set", "states", "states democratic in at least one year 1919-1938")

# ---------------------------------------------------------------- propositions
interp("thesis", para("A thesis about the long nineteenth century connects"), "Restatement of the owner's thesis under test, as recorded in brief.md; dates are those the thesis names.")
defn("props", para("These claims differ in kind"), "Defines the five propositions tested.")
for k, pre in [("impossibility", "- *Impossibility*"), ("revolution", "- *Revolution*"), ("care", "- *Care*"),
               ("debt", "- *Debt*"), ("ownership", "- *Ownership*")]:
    defn(f"prop-{k}", para(pre), "Definition of a proposition; years are those named by the thesis.")
interp("design", para("*Impossibility* is tested against"), "Describes the design of the paper.")
interp("contribution", para("The contribution is the separation itself"), "Statement of contribution against the named prior work; the absence refers to our search, described in research.md.")

# ---------------------------------------------------------------- France
P = "Louis-Philippe abdicated on 24 February 1848"
interp("fr1", para(P), "Narrative of the French measures of February and March 1848; each fact is bound to its source below.")
src("fr1-abd", sub(P, "Louis-Philippe abdicated", "p. 1]"), "potton2011cour", "p. 1", "fulltext", "Potton p. 1: abdication on 24 February 1848.",
    "Le 24 février 1848, le roi des Français Louis-Philippe abdiquait après deux jours d'émeutes")
src("fr1-wave", sub(P, "the fall of the French monarchy", "[@weyland2009diffusion]"), "weyland2009diffusion", "abstract", "abstract",
    "Weyland's abstract describes the 1848 wave as spreading from the fall of the French monarchy.")
src("fr1-25feb", sub(P, "On 25 February the Provisional Government declared", "p. 9]"), "actes1848", "p. 9", "fulltext",
    "Decree of 25 February 1848, transcribed from the page image of printed p. 9; the semicolons and capital Il are as printed.",
    "Le Gouvernement provisoire de la République française s'engage à garantir l'existence de l'ouvrier par le travail; Il s'engage à garantir du travail à tous les citoyens")
src("fr1-ateliers", sub(P, "A decree in the same days", "p. 11]"), "actes1848", "p. 11", "fulltext",
    "Undated decree printed among the acts of 25-27 February; Potton dates it to 27 February.",
    "Le Gouvernement provisoire décrète l'établissement immédiat d'ateliers nationaux.")
src("fr1-6mar", sub(P, "The workshops opened on 6 March", "p. 1]"), "potton2011cour", "p. 1", "fulltext",
    "Potton p. 1: applied from 6 March; Louis Blanc's cooperatives by trade; charity workshops; earthworks at two francs a day.",
    "le gouvernement met en place l'équivalent des « ateliers de charité » de l'Ancien régime")
src("fr1-cost", sub(P, "The report that magistrates", "pp. 8, 17]"), "potton2011cour", "pp. 8, 17", "fulltext",
    "Report text p. 8 gives 14 171 987 francs; the annexed accounts note p. 17 lists enrolments from 9 March to 15 June totalling 117 310 and itemised spending totalling 14 174 987 francs. The 3,000-franc difference is in the document.",
    "le chiffre total des fonds versés par le Trésor aux ateliers nationaux, en y comprenant les ateliers de femmes et les paiements d'urgence effectués depuis le 23 juin, s'est élevé à la somme de 14 171 987 francs")

P = "The Provisional Government financed its commitments"
interp("fr2", para(P), "The 45% follows from 45 centimes per franc; three weeks is 25 February to 16 March; the absence of the June and July texts is a fact about our search (research.md).")
src("fr2-45c", sub(P, "Its decree of 16 March 1848 reads", "p. 109]"), "actes1848", "p. 109", "fulltext",
    "Decree of 16 March 1848, transcribed from the page image of printed p. 109.",
    "Il sera perçu temporairement, et pour l'année 1848 seulement, quarante-cinq centimes du total des rôles des quatre contributions directes de ladite année")
src("fr2-pct", sub(P, "The text levies 45 centimes", "for one year."), "actes1848", "p. 109", "fulltext",
    "Arithmetic on the decree: 45 centimes per franc of the rolls is 45 per 100.",
    "quarante-cinq centimes du total des rôles des quatre contributions directes")
src("fr2-june", sub(P, "The closure of the workshops was voted on 20 June", "pp. 1-2]"), "potton2011cour", "pp. 1-2", "fulltext",
    "Potton pp. 1-2: vote of 20 June, announcement of 21 June, barricades from 23 June, three days of fighting, dissolution 3 July.",
    "elle est votée le 20 juin. Le 21 juin, la commission exécutive annonce le renvoi des ouvriers non parisiens dans leurs communes")

P = "The Constitution of 4 November 1848"
interp("fr3", para(P), "Quotations from the constitution with their article numbers; bound to the text below.")
src("fr3-pre", sub(P, "The Constitution of 4 November 1848", "(VIII)."), "constitution1848", "Préambule, I, IV, VII and VIII", "fulltext",
    "Conseil constitutionnel text; that page prints Etat without the accent.",
    "elle doit, par une assistance fraternelle, assurer l'existence des citoyens nécessiteux, soit en leur procurant du travail dans les limites de ses ressources")
src("fr3-11", sub(P, "« Toutes les propriétés sont inviolables » (art. 11)", "indemnité »."), "constitution1848", "art. 11", "fulltext",
    "Article 11 as published by the Conseil constitutionnel.", "Toutes les propriétés sont inviolables.")
src("fr3-13", sub(P, "« La Constitution garantit aux citoyens", "inoccupés »."), "constitution1848", "art. 13", "fulltext",
    "Article 13 as published by the Conseil constitutionnel.", "La Constitution garantit aux citoyens la liberté du travail et de l'industrie.")
src("fr3-14", sub(P, "« La dette publique est garantie.", "(art. 14)."), "constitution1848", "art. 14", "fulltext",
    "Article 14 as published by the Conseil constitutionnel.", "La dette publique est garantie. - Toute espèce d'engagement pris par l'Etat avec ses créanciers est inviolable.")
src("fr3-15", sub(P, "« Tout impôt est établi", "(art. 17)."), "constitution1848", "arts 15-17", "fulltext",
    "Articles 15 to 17 as published by the Conseil constitutionnel; 16 and 17 are paraphrased.",
    "L'impôt direct n'est consenti que pour un an.")
src("fr3-25", sub(P, "Article 25 gives the vote"), "constitution1848", "art. 25", "fulltext",
    "Article 25 as published by the Conseil constitutionnel.", "Sont électeurs, sans condition de cens, tous les Français âgés de vingt et un ans")
interp("fr4", para("These texts answer *Impossibility* directly."), "Verdict drawn from the texts bound above.")
src("fr4-bosc", sub("These texts answer *Impossibility* directly.", "@boscarello2024pacifying attributes", "moderate republicans."), "boscarello2024pacifying", "abstract", "abstract",
    "Crossref abstract read: the article attributes the rejection of broader demands to moderate republicans.")

# ---------------------------------------------------------------- Germany, Austria, Switzerland
P = "The Frankfurt National Assembly enacted"
interp("de", para(P), "Quotations from the constitution and electoral law with section numbers; bound below.")
src("de-dates", sub(P, "The Frankfurt National Assembly enacted", "28 March 1849."), "frankfurt1849verfassung", "Abschnitt VI; dating clause", "fulltext",
    "Hessian reprint: section VI 'Die Grundrechte des deutschen Volkes'; signed 'Frankfurt a. M., den 28. März 1849'; the same volume cites the 'Reichsgesetze vom 27. December 1848, die Grundrechte'.",
    "Abschnitt VI. Die Grundrechte des deutschen Volkes")
src("de-137", sub(P, "The constitution placed citizens", "§ 166]."), "frankfurt1849verfassung", "§§ 137, 164, 166", "fulltext",
    "Read in the Hessian reprint; long s normalised to s.", "Das Eigenthum ist unverletzlich.")
src("de-167", sub(P, "Personal seigneurial dues", "(§ 157)."), "frankfurt1849verfassung", "§§ 157, 167, 168", "fulltext",
    "Read in the Hessian reprint: § 167 abolition without compensation; § 168 redeemable dues incl. tithes; § 157 free schooling for the Unbemittelten.",
    "Alle auf Grund und Boden haftenden Abgaben und Leistungen, insbesondere die Zehnten, sind ablösbar")
src("de-wahl", sub(P, "The electoral law of 12 April 1849", "no. 3]."), "frankfurt1849wahlgesetz", "§ 1; § 2 Nr. 3", "fulltext",
    "Read in the Hessian reprint; dated Frankfurt, 12 April 1849.",
    "Personen, welche eine Armenunterstützung aus öffentlichen oder Gemeindemitteln beziehen")
src("de-end", sub(P, "The constitution never took effect", "[@sperber2005european]."), "sperber2005european", "whole work", "identity",
    "Standard chronology; not checked against a page of the book.")
P = "The Austrian constituent Reichstag"
interp("at", para(P), "Quotations from the patent with its paragraph numbers; bound below.")
src("at-1", sub(P, "Its resolution, sanctioned by imperial patent", "(§ 8)."), "austria1848aufhebung", "§§ 1, 4, 5, 6, 8", "fulltext",
    "Galician provincial collection 1848, no. 88, pp. 318-320; the patent numbers its points and refers to them as §.",
    "Für einige dieser aufgehobenen Lasten soll eine Entschädigung geleistet werden, für andere nicht.")
src("at-end", sub(P, "The Reichstag was dissolved in March 1849", "subjection stood."), "sperber2005european", "whole work", "identity",
    "Standard chronology (Kremsier March 1849; withdrawal of the constitution by 1851); the sentence carries no citation and is bound here to the cited survey; not checked against a page.")
P = "Switzerland is the comparative challenge."
interp("ch", para(P), "Paraphrase of the 1848 text, whose OCR is poor, and of the HLS article; bound below.")
src("ch-bv", sub(P, "After the civil war of 1847", "Art. 63]."), "swiss1848bundesverfassung", "Art. 4, 41, 63", "fulltext",
    "1848 St. Gallen print, poor OCR; paraphrased, not quoted.")
src("ch-hls", sub(P, "Freedom of settlement excluded Jewish Swiss", "[@kley2023bundesverfassung]."), "kley2023bundesverfassung", "web article", "fulltext",
    "HLS article read: settlement freedom for Christians only; right to work rejected 1894, 1946 and 1947.")

# ---------------------------------------------------------------- 1848 and interwar
defn("rev-forms", para("*Revolution* has a strong form"), "Defines the two forms of the proposition.")
P = "The comparative literature points to mechanisms"
interp("lit", para(P), "Summary of prior work; source depth recorded in sources.md.")
src("lit-luebbert", sub(P, "@luebbert1991liberalism explains", "Spain, Italy and Germany."), "luebbert1991liberalism", "abstract", "abstract",
    "Oxford abstract read via Crossref.")
src("lit-ziblatt", sub(P, "@ziblatt2017conservative locates", "radical right."), "ziblatt2017conservative", "publisher description", "abstract",
    "Crossref record and publisher description read.")
P = "Two quantitative studies identify mechanisms"
interp("quant", para(P), "Summary of prior work; source depth recorded in sources.md.")
src("q-acemoglu", sub(P, "@acemoglu2022war use the variation", "playing a role."), "acemoglu2022war", "abstract", "abstract", "Crossref abstract read.")
src("q-satyanath", sub(P, "@satyanath2017bowling show", "Nazi party."), "satyanath2017bowling", "article", "identity",
    "Identity only; the abstract could not be retrieved, so the summary rests on the title and the article's well-known finding.")
src("q-galofre", sub(P, "@galofrevila2021austerity find", "higher mortality."), "galofrevila2021austerity", "abstract", "abstract", "Crossref abstract read.")
P = "We add a discriminating check."
defn("protocol", para(P), "Protocol fixed in simulation/protocol.md before the outcome data were loaded; the seven contested codes are listed there.")
P = "Of the 28 coded European states present"
interp("a-res", para(P), "Results of the recorded check; numerals bound individually.")
comp("a-28", sub(P, "Of the 28 coded", "1938, 23 were"), f"{A}/n_units", "states", "coded European states present in BMR 1919-1938")
comp("a-23", sub(P, "1938, 23 were democratic"), f"{A}/n_risk_set", "states", "democratic in at least one year 1919-1938")
s = sub(P, "Under the primary coding, 3 of the 5 R states", "France did not)")
comp("a-r-bd", s, f"{A}/by_code/R/breakdowns", "states", "primary coding")
comp("a-r-n", s, f"{A}/by_code/R/n", "states", "primary coding")
s = sub(P, "as did 8 of the 13 N states", "Yugoslavia)")
comp("a-n-bd", s, f"{A}/by_code/N/breakdowns", "states", "primary coding")
comp("a-n-n", s, f"{A}/by_code/N/n", "states", "primary coding")
s = sub(P, "and 0 of the 5 S states", "Switzerland).")
comp("a-s-bd", s, f"{A}/by_code/S/breakdowns", "states", "primary coding")
comp("a-s-n", s, f"{A}/by_code/S/n", "states", "primary coding")
comp("a-p", sub(P, "The one-sided Fisher exact test for an excess", "$p = 0.455$."), f"{A}/primary/R_vs_rest/breakdown/p_greater", "p-value", "one-sided Fisher exact test, primary coding", decimals=3)
s = sub(P, "Across all 128 codings this p-value", "France into S,")
comp("a-ncod", s, f"{A}/alternatives/n_codings", "codings", "all combinations of the alternative codes")
comp("a-pmin", s, f"{A}/alternatives/R_breakdown_p_greater_min", "p-value", "minimum one-sided p over codings", decimals=3)
comp("a-pmax", s, f"{A}/alternatives/R_breakdown_p_greater_max", "p-value", "maximum one-sided p over codings", decimals=3)
comp("a-nbelow", s, f"{A}/alternatives/R_breakdown_codings_p_greater_below_005", "codings", "codings with one-sided p below 0.05")
defn("a-thresh", s, "0.05 is the conventional significance threshold, fixed in the protocol.")
comp("a-argmin", sub(P, "which places 6 of the 7 R states", "breakdowns."), f"{A}/alternatives/R_breakdown_p_greater_argmin_table/0/0", "states", "R states that broke down under the argmin coding")
interp("a-argmin-7", sub(P, "which places 6 of the 7 R states", "breakdowns."), "7 is the row total 6 + 1 of the 2x2 table at /check_a/alternatives/R_breakdown_p_greater_argmin_table.")
s = sub(P, "Using autocracy in 1938 as the outcome for all 28 states", "$p = 0.334$.")
comp("a-28b", s, f"{A}/n_units", "states", "all coded units")
comp("a-auto-r", s, f"{A}/autocracy_1938_by_code/R/autocracies", "states", "R states autocratic in 1938")
comp("a-auto-n", s, f"{A}/autocracy_1938_by_code/R/n", "states", "R states among all units")
comp("a-auto-p", s, f"{A}/primary/R_vs_rest/autocracy_1938/p_greater", "p-value", "one-sided Fisher exact test, autocracy in 1938", decimals=3)
P = "The contrast that does appear"
interp("s-res", para(P), "Result for the S code; numerals bound individually.")
comp("s-p", sub(P, "The two-sided Fisher test of S", "primary coding;"), f"{A}/primary/S_vs_rest/breakdown/p_two_sided", "p-value", "two-sided Fisher exact test, S against R and N", decimals=3)
s = sub(P, "across the 128 codings it ranges", "32 of them.")
comp("s-ncod", s, f"{A}/alternatives/n_codings", "codings", "all codings")
comp("s-min", s, f"{A}/alternatives/S_breakdown_p_two_sided_min", "p-value", "minimum two-sided p over codings", decimals=3)
comp("s-max", s, f"{A}/alternatives/S_breakdown_p_two_sided_max", "p-value", "maximum two-sided p over codings", decimals=3)
comp("s-n", s, f"{A}/alternatives/S_breakdown_codings_p_two_sided_below_005", "codings", "codings with two-sided p below 0.05")
defn("s-thresh", s, "0.05 is the conventional significance threshold.")
P = "The defeated revolution does not distinguish"
interp("a-interp", para(P), "Interpretation of the recorded check.")
comp("a-23b", sub(P, "A test with 23 units"), f"{A}/n_risk_set", "states", "risk set")
comp("a-8", sub(P, "and 8 states broke down without one"), f"{A}/by_code/N/breakdowns", "states", "N states that broke down; with S breakdowns at 0 these are all non-R breakdowns")

# ---------------------------------------------------------------- Klara Hitler
P = "*Care* is a question of fact"
interp("care", para(P), "Biographical facts bound below; the closing judgement on dates is ours.")
src("care-l20", sub(P, "According to @longerich2019hitler [p. 20]", "\"had charged only a small fee\"."), "longerich2019hitler", "p. 20", "fulltext",
    "Publisher preview read: operation January 1907, death 21 December 1907, hopeless case, small fee.",
    "In January 1907, Klara Hitler had had to undergo an operation for breast cancer and her condition worsened in the autumn of 1907")
src("care-l8", sub(P, "The household was not destitute.", "pp. 20-21]."), "longerich2019hitler", "pp. 8-9, 20-21", "fulltext",
    "Preview pp. 8-9: Alois a customs official with civil-servant status and a pension; pp. 20-21: orphans' pension of 50 Kronen a month shared with Paula.")
src("care-bloch", sub(P, "Bloch's own account, published in 1941", "the biography is the better guide."), "bloch1941patient", "pp. 35-36", "fulltext",
    "Collier's 15 March 1941, pp. 35-36 in the archive.org scan: Urban at the Hospital of the Sisters of Mercy, Linz; about $25 a month from government pensions; illness dated 1908; dates without records. The operate-on-any-basis passage is partly obscured and is paraphrased.")
P = "The sources therefore show a patient"
interp("care2", para(P), "Inference from the facts bound in the previous paragraph.")
src("care2-galofre", sub(P, "The sociological version", "[@galofrevila2021austerity]."), "galofrevila2021austerity", "abstract", "abstract", "Crossref abstract read.")

# ---------------------------------------------------------------- wars
P = "*Debt* treats the world wars"
interp("debt", para(P), "Prior work quoted with page locators; bound below.")
src("debt-gold", sub(P, "@goldscheid1917staatssozialismus described", "p. 63]."), "goldscheid1917staatssozialismus", "pp. 15, 63", "fulltext",
    "Read in the 1917 edition digitised by the BSB (bsb11124275, XVIII, 186 pp.); quotations checked in the page OCR.",
    "der verschuldete Steuerstaat ist nichts als eine historische Kategorie")
src("debt-schump", sub(P, "@schumpeter1918krise replied", "(p. 51)."), "schumpeter1918krise", "pp. 16, 34, 51", "fulltext",
    "Read in the 1918 print; p. 51 checked against the page image. The inner quotation marks are rendered as single quotes.",
    "Möglich ist es. Und nur das war hier zu zeigen.")
src("debt-pw", sub(P, "@peacock1961growth observed", "displacement effect."), "peacock1961growth", "ch. 2, p. 27", "fulltext",
    "NBER chapter PDF (c2304) via the Wayback Machine.",
    "people will accept, in a period of crisis, tax levels and methods of raising revenue that in quieter times they would have thought intolerable, and this acceptance remains when the disturbance itself has disappeared")
src("debt-sch", sub(P, "@scheve2010conscription and @scheve2016taxing show", "non-participants."), "scheve2010conscription", "abstract", "abstract", "Crossref abstract read.")
P = "Of the 9 belligerents of the First World War"
defn("b-res", para(P), "Windows and groups fixed in simulation/protocol.md; numerals bound individually.")
comp("b1-n", sub(P, "Of the 9 belligerents", "both windows,"), f"{B1}/displacement/belligerent_n", "countries", "WWI belligerents with data in 1909-13 and 1920-24")
comp("b1-r", sub(P, "9 had a higher central tax share", "1909 to 1913,"), f"{B1}/displacement/belligerent_rises", "countries", "WWI belligerents with a higher post-war mean")
comp("b1-mean", sub(P, "and the mean rise was 3.72", "points."), f"{B1}/displacement/belligerent_mean_change", "percentage points of GDP", "mean change, WWI belligerents", decimals=2)
s = sub(P, "In the comparison group 9 of 15 rose", "on average.")
comp("b1-cr", s, f"{B1}/displacement/comparison_rises", "countries", "WWI comparison group")
comp("b1-cn", s, f"{B1}/displacement/comparison_n", "countries", "WWI comparison group")
comp("b1-cm", s, f"{B1}/displacement/comparison_mean_change", "percentage points of GDP", "mean change, WWI comparison group", decimals=2)
s = sub(P, "The exact permutation test of the difference of 3.02", "$p = 0.0032$.")
comp("b1-d", s, f"{B1}/displacement/permutation/difference", "percentage points of GDP", "difference of mean changes", decimals=2)
comp("b1-sp", s, f"{B1}/displacement/permutation/splits", "splits", "all splits of the pooled countries", grouped=True)
comp("b1-p", s, f"{B1}/displacement/permutation/p_two_sided", "p-value", "two-sided exact permutation test", decimals=4)
s = sub(P, "the share rose in 6 of the 7 belligerents", "comparison countries.")
comp("b1-iw-r", s, f"{B1}/in_war_change/belligerent_rises", "countries", "WWI belligerents, 1913 to 1918")
comp("b1-iw-n", s, f"{B1}/in_war_change/belligerent_n", "countries", "WWI belligerents with 1913 and 1918 data")
comp("b1-iw-cr", s, f"{B1}/in_war_change/comparison_rises", "countries", "WWI comparison group, 1913 to 1918")
comp("b1-iw-cn", s, f"{B1}/in_war_change/comparison_n", "countries", "WWI comparison group with data")
s = sub(P, "the share rose in 11 of 13 belligerents", "comparison group,")
comp("b2-r", s, f"{B2}/displacement/belligerent_rises", "countries", "WWII belligerents with a higher post-war mean")
comp("b2-n", s, f"{B2}/displacement/belligerent_n", "countries", "WWII belligerents with data")
comp("b2-mean", s, f"{B2}/displacement/belligerent_mean_change", "percentage points of GDP", "mean change, WWII belligerents", decimals=2)
comp("b2-cm", s, f"{B2}/displacement/comparison_mean_change", "percentage points of GDP", "mean change, WWII comparison group", decimals=2)
s = sub(P, "where 11 of 12 also rose", "$p = 0.0022$.")
comp("b2-cr", s, f"{B2}/displacement/comparison_rises", "countries", "WWII comparison group")
comp("b2-cn", s, f"{B2}/displacement/comparison_n", "countries", "WWII comparison group")
comp("b2-d", s, f"{B2}/displacement/permutation/difference", "percentage points of GDP", "difference of mean changes", decimals=2)
comp("b2-p", s, f"{B2}/displacement/permutation/p_two_sided", "p-value", "two-sided exact permutation test", decimals=4)
s = sub(P, "From 1938 to 1944 the share rose in 8 of the 10", "with data.")
comp("b2-iw-r", s, f"{B2}/in_war_change/belligerent_rises", "countries", "WWII belligerents, 1938 to 1944")
comp("b2-iw-n", s, f"{B2}/in_war_change/belligerent_n", "countries", "WWII belligerents with 1938 and 1944 data")
interp("b-fr-it", sub(P, "France and Italy are the two belligerents", "pre-war share."), "From /check_b/ww2/countries: France and Italy have negative displacement; all other belligerents with data are positive.")
P = "![Panel (a): claims on a firm"
defn("fig", para(P), "Figure caption; 100 of sales is the normalisation, 0.05 the threshold.")
comp("fig-rate", sub(P, "for a 25% turnover tax", "25% equity stake."), f"{W}/rate", "rate", "worked-example rate used in panel (a)", scale=100, pct=True)
comp("fig-ncod", sub(P, "over all 128 codings"), f"{A}/alternatives/n_codings", "codings", "all codings")
interp("wars-interp", para("The wars did not liquidate the tax state."), "Interpretation of the recorded check against the proposition.")
P = "The seed of this paper contained"
interp("seed", para(P), "Description of the seed table and of our search for its source (research.md); the comparison values come from the recorded run.")
s = sub(P, "In the Andersson-Brambor series", "against 11.2.")
comp("seed-uk70", s, "/seed_table_vs_ab/United Kingdom/0/ab_mean", "percent of GDP", "UK, 1870s decade mean", decimals=1, pct=True)
comp("seed-uk20", s, "/seed_table_vs_ab/United Kingdom/5/ab_mean", "percent of GDP", "UK, 1920s decade mean", decimals=1, pct=True)
comp("seed-uk70s", s, "/seed_table_vs_ab/United Kingdom/0/seed", "percent of national income", "seed table, UK 1870s", decimals=1)
comp("seed-uk20s", s, "/seed_table_vs_ab/United Kingdom/5/seed", "percent of national income", "seed table, UK 1920s", decimals=1)
comp("seed-us20", s, "/seed_table_vs_ab/United States/5/ab_mean", "percent of GDP", "US, 1920s decade mean", decimals=1, pct=True)
comp("seed-us20s", s, "/seed_table_vs_ab/United States/5/seed", "percent of national income", "seed table, US 1920s", decimals=1)

# ---------------------------------------------------------------- model
P = "*Ownership* compares two ways"
interp("own", para(P), "Framing of the model against prior work.")
src("own-pw", sub(P, "@przeworski1988structural show", "not yet in force."), "przeworski1988structural", "abstract", "abstract", "Crossref abstract read.",
    "in a static sense the theory is false: virtually any distribution of consumption between wage earners and owners of capital is compatible with continual private investment once an appropriate set of taxes and transfers is in place")
src("own-meade", sub(P, "@meade1964efficiency proposed", "social spending,"), "meade1964efficiency", "book", "identity", "Identity only (OpenLibrary record); summary of the book's best-known proposal.")
src("own-mus", sub(P, "@musacchio2014reinventing analyse", "minority investor,"), "musacchio2014reinventing", "book", "identity", "Identity only; summary of the book's framework.")
src("own-det", sub(P, "@detter2015public argue", "portfolio."), "detter2015public", "book", "identity", "Identity only; summary of the book's argument.")
defn("model-setup", para("Let a firm have sales $S$"), "Model notation; the subscripts are labels.")
defn("model-eq1", para("tS - \\pi = S\\,(t - m),"), "First identity, verified symbolically in the recorded run.")
P = "so a turnover tax exceeds the firm's whole"
interp("model-ex", para(P), "Worked example; numerals bound individually.")
s = sub(P, "With sales of 100", "or it exits.")
comp("ex-sales", s, f"{W}/sales", "currency units", "worked example")
comp("ex-costs", s, f"{W}/costs", "currency units", "worked example")
comp("ex-rate", s, f"{W}/rate", "rate", "worked example", scale=100, pct=True)
comp("ex-tt", sub(P, "the turnover tax is 25 against", "a profit of 20"), f"{W}/turnover_tax", "currency units", "turnover tax at 25% of sales")
comp("ex-profit", sub(P, "a profit of 20"), f"{W}/profit", "currency units", "pre-tax profit")
comp("ex-loss", sub(P, "the firm loses 5", "unless prices rise"), f"{W}/loss_after_turnover_tax", "currency units", "loss after the turnover tax, reported as a positive loss", scale=-1)
s = sub(P, "A 25% profit tax on the same firm collects 5.")
comp("ex-pt-rate", s, f"{W}/rate", "rate", "profit tax rate", scale=100, pct=True)
comp("ex-pt", s, f"{W}/profit_tax", "currency units", "profit tax")
s = sub(P, "A 25% equity share in an untaxed firm also receives 5.")
comp("ex-eq-rate", s, f"{W}/rate", "rate", "equity share", scale=100, pct=True)
comp("ex-eq", s, f"{W}/equity_share_no_profit_tax", "currency units", "equity share in an untaxed firm")
s = sub(P, "With both instruments in place", "43.75% of profit;")
comp("ex-comb", s, f"{W}/profit_tax_plus_equity", "currency units", "profit tax plus equity share", decimals=2)
comp("ex-combp", s, f"{W}/combined_take_share_of_profit", "share of profit", "combined take", scale=100, decimals=2, pct=True)
interp("model-cap", para("The question of capacity concerns"), "Definitions for the decomposition; subscripts are labels.")
defn("model-eq2", para("G = \\underbrace{(aV_0 - P)}"), "Gain decomposition, verified symbolically in the recorded run.")
P = "At a fair price, $P = aV_0$"
interp("model-fair", para(P), "Consequence of the identity; analogy with the cited result.")
src("model-mm", sub(P, "This is the public-finance counterpart", "debt and equity."), "modigliani1958cost", "article", "identity", "Cited for its well-known irrelevance result; identity only.")
P = "A worked case shows where the apparent gain"
interp("fp", para(P), "Fair-price example; numerals bound individually.")
s = sub(P, "Suppose the firm pays after-tax dividends of 15", "costs 62.5.")
comp("fp-div", s, f"{FP}/dividend_per_year", "currency units per year", "perpetuity dividend")
comp("fp-r", s, f"{FP}/market_rate", "rate", "market discount rate", scale=100, pct=True)
comp("fp-v", s, f"{FP}/market_value", "currency units", "equity value 15/0.06")
comp("fp-a", s, f"{W}/rate", "share", "stake", scale=100, pct=True)
comp("fp-price", s, f"{FP}/price_of_stake", "currency units", "fair price of the stake", decimals=1)
s = sub(P, "If the state borrows at 3%", "interest of 1.875.")
comp("fp-rs", s, f"{FP}/state_borrowing_rate", "rate", "state borrowing rate", scale=100, pct=True)
comp("fp-dv", s, f"{FP}/annual_dividend_on_stake", "currency units per year", "dividend on the stake", decimals=2)
comp("fp-int", s, f"{FP}/annual_interest_on_purchase_debt", "currency units per year", "interest on the purchase debt", decimals=3)
comp("fp-app", sub(P, "values the stake at 62.5 more", "price."), f"{FP}/apparent_gain_at_borrowing_rate", "currency units", "value at the borrowing rate minus price", decimals=1)
comp("fp-zero", sub(P, "At the market's valuation of the risk the gain is 0."), f"{FP}/net_gain_at_market_valuation", "currency units", "net gain at market valuation")
src("fp-al", sub(P, "@arrow1970uncertainty showed", "may ignore it."), "arrow1970uncertainty", "article", "identity", "Cited for its well-known result on public risk-bearing; identity only.")
interp("terms", para("Each of the four terms identifies"), "Introduces the four terms of the decomposition.")
for k, pre in [("price", "- Price:"), ("valuation", "- Valuation:"), ("control-eq", "- Control, equity:"), ("control-tax", "- Control, tax base:")]:
    interp(f"term-{k}", para(pre), "Reading of one term of the identity.")
P = "The resource case also shows"
interp("brown", para(P), "Summary of prior results.")
src("brown-src", sub(P, "@brown1948business showed", "every investment."), "brown1948business", "chapter", "identity", "Not inspected; cited for the well-known cash-flow tax equivalence.")
src("garnaut-src", sub(P, "@garnaut1975uncertainty turned", "a threshold."), "garnaut1975uncertainty", "article", "identity", "Identity only.")
P = "Ownership also has a scale limit."
interp("endow", para(P), "Endowment arithmetic; inputs are assumptions of the illustration.")
assume("endow-in", sub(P, "To finance spending of 30% of GDP", "equal to 1 times GDP."), "Illustrative spending shares (30% and 3% of GDP) and payout rate (3%).")
comp("endow-10", sub(P, "requires assets of 10 times GDP"), f"{OF}/endowment/assets_for_30pct_at_3pct", "multiples of GDP", "spending 30% of GDP, payout 3%")
comp("endow-1", sub(P, "requires assets equal to 1 times GDP."), f"{OF}/endowment/assets_for_3pct_at_3pct", "multiples of GDP", "spending 3% of GDP, payout 3%")

# ---------------------------------------------------------------- investor states
interp("inv", para("The model predicts where public ownership"), "Prediction from the model.")
P = "Singapore's constitution allows"
interp("sg", para(P), "Official figures frozen in simulation/data/official_figures.json; ratios from the recorded run.")
src("sg-const", sub(P, "Singapore's constitution allows", "art. 142(1A)]."), "sgconstitution", "art. 142(1A)", "fulltext",
    "Singapore Statutes Online, Article 142(1A).", "not be more than 50% of the total of all amounts ascertained by applying the expected long-term real rates of return")
src("sg-fig", sub(P, "For the financial year 2026", "[@sgmof2026analysis]."), "sgmof2026analysis", "Table 2.1, PDF p. 18", "fulltext",
    "FY2026 budget estimates, S$ billion.", "NET INVESTMENT RETURNS CONTRIBUTION 27.53 28.48 0.95 3.4")
comp("sg-share", sub(P, "The contribution is 17.4% of total revenue", "receipts."), f"{OF}/singapore/nirc_share_of_total_revenue", "share of total revenue", "FY2026 estimates; the document also states 17.4%", scale=100, decimals=1, pct=True)
comp("sg-cit", sub(P, "and 75% of corporate income tax receipts."), f"{OF}/singapore/nirc_over_corporate_income_tax", "ratio", "NIRC over corporate income tax, FY2026 estimates", scale=100, pct=True)
comp("sg-exp", sub(P, "It equals 20.7% of estimated expenditure", "estimated expenditure"), f"{OF}/singapore/nirc_share_of_total_expenditure", "share of total expenditure", "FY2026 estimates", scale=100, decimals=1, pct=True)
comp("sg-op", sub(P, "the other 82.5% of revenue", "mostly taxes."), f"{OF}/singapore/operating_share_of_total_revenue", "share of total revenue", "FY2026 estimates", scale=100, decimals=1, pct=True)
P = "Norway's fiscal rule allows"
interp("no", para(P), "Official figures frozen in simulation/data/official_figures.json; ratios from the recorded run.")
src("no-rule", sub(P, "Norway's fiscal rule allows", "[@norskpetroleum2026management]."), "norskpetroleum2026management", "web page, updated 27.02.2026", "fulltext",
    "Fiscal rule passage read.", "only its expected real return – currently estimated to 3 %")
src("no-budget", sub(P, "The budget for 2027 uses NOK 608.4 billion", "[@stortinget2026innst];"), "stortinget2026innst", "section 2.1.1, PDF pp. 6-7", "fulltext",
    "Innst. 2 S (2026-2027).", "Det foreslås en bruk av fondsmidler på 608,4 mrd. kroner i statsbudsjettet for 2027.")
comp("no-share", sub(P, "2.7% of the assumed fund value"), f"{OF}/norway/transfer_share_of_fund", "share of fund value", "608.4 over 22,400; the report also states 2,7 pst.", scale=100, decimals=1, pct=True)
src("no-nbim", sub(P, "at the end of 2025 the fund was worth", "[@nbim2026annual]."), "nbim2026annual", "p. 4", "fulltext",
    "GPFG annual report 2025.", "The fund's value was 21,268 billion kroner at the end of 2025")
src("no-1996", sub(P, "Since its first capital transfer in 1996", "[@norskpetroleum2026management],"), "norskpetroleum2026management", "web page, updated 27.02.2026", "fulltext",
    "Management of revenues page: the fund receives the state's net cash flow from petroleum; first transfer 1996.")
s = sub(P, "Of the state's expected net cash flow from petroleum in 2027", "[@norskpetroleum2026revenues].")
src("no-rev", s, "norskpetroleum2026revenues", "web page, updated 04.12.2026", "fulltext",
    "Revenue table and tax passage read; NOK billion, 2027 estimates.", "This entails a special tax rate of 71,8 % in order to maintain a combined marginal tax rate of 78 %.")
comp("no-tax", s, f"{OF}/norway/petroleum_taxes_share_of_cash_flow", "share of net cash flow", "taxes 346.6 over 568.4", scale=100, pct=True)
comp("no-sdfi", s, f"{OF}/norway/sdfi_share_of_cash_flow", "share of net cash flow", "SDFI 184.8 over 568.4", scale=100, pct=True)
comp("no-eq", s, f"{OF}/norway/equinor_share_of_cash_flow", "share of net cash flow", "Equinor dividend 24.7 over 568.4", scale=100, decimals=1, pct=True)
P = "China is the case closest"
interp("cn", para(P), "Official figures frozen in simulation/data/official_figures.json; ratios from the recorded run.")
s = sub(P, "In 2025 the non-financial state-owned enterprises", "[@mof2026soe].")
src("cn-soe", s, "mof2026soe", "web page of 30 January 2026", "fulltext", "Ministry of Finance release read; RMB 100 million units converted to trillions.", "国有企业营业总收入848886.5亿元")
comp("cn-margin", s, f"{OF}/china/profit_over_revenue", "share of revenue", "total profit over operating revenue", scale=100, decimals=1, pct=True)
comp("cn-tp", s, f"{OF}/china/taxes_payable_over_profit", "ratio", "taxes payable over total profit", decimals=2)
s = sub(P, "The state capital operating budget", "[@mof2026capital].")
src("cn-cap", s, "mof2026capital", "final accounts tables of 16 September 2026", "fulltext", "Revenue and expenditure tables read; general budget revenue from the March 2026 report summary.", "全国国有资本经营收入 | 6328.04 | 8546.39")
comp("cn-capshare", s, f"{OF}/china/state_capital_revenue_over_soe_profit", "share of SOE profit", "state capital revenue over SOE total profit", scale=100, pct=True)
comp("cn-transfer", s, f"{OF}/china/transfer_share_of_general_budget_revenue", "share of general budget revenue", "transfer over general public budget revenue", scale=100, decimals=1, pct=True)
comp("cn-ratio", sub(P, "the taxes payable by these firms are 6.88 times", "capital budget."), f"{OF}/china/taxes_payable_over_state_capital_revenue", "ratio", "SOE taxes payable over state capital revenue", decimals=2)
comp("cn-margin2", sub(P, "At the aggregate margin of 4.8%", "several times over."), f"{OF}/china/profit_over_revenue", "share of revenue", "aggregate SOE margin", scale=100, decimals=1, pct=True)
P = "Two counterexamples show"
interp("cx", para(P), "Counterexamples; figures bound below.")
src("cx-iri", sub(P, "After the banking crisis of the early 1930s", "[@bancaditalia_history]."), "bancaditalia_history", "web page", "fulltext", "Banca d'Italia history page read.")
src("cx-eskom", sub(P, "Eskom, South Africa's state-owned electricity company", "[@eskom2025afs]."), "eskom2025afs", "PDF pp. 4, 10, 41", "fulltext",
    "Income statements and directors' report read.", "Eskom received R64 billion of debt relief support from government during the year")

# ---------------------------------------------------------------- verdicts
for k, pre in [("v-imp", "| *Impossibility*"), ("v-rs", "| *Revolution*, strong"), ("v-care", "| *Care*"), ("v-debt", "| *Debt*"), ("v-own", "| *Ownership*")]:
    interp(k, para(pre), "Verdict drawn from the evidence bound in the body.")
P = "| *Revolution*, weak"
interp("v-rw", para(P), "Verdict drawn from the recorded check.")
s = sub(P, "Breakdown in 3 of 5", "no episode.")
comp("v-r-bd", s, f"{A}/by_code/R/breakdowns", "states", "primary coding")
comp("v-r-n", s, f"{A}/by_code/R/n", "states", "primary coding")
comp("v-n-bd", s, f"{A}/by_code/N/breakdowns", "states", "primary coding")
comp("v-n-n", s, f"{A}/by_code/N/n", "states", "primary coding")
interp("conditional", para("A conditional version of the historical thesis"), "Statement of what would be needed; years refer to periods named in the body.")
defn("availability", para("The code, the frozen Boix-Miller-Rosato file"), "Data availability; version numbers and licences as recorded in sources.md.")
