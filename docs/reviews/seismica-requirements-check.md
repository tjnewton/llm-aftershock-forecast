# Seismica submission requirements: check of the draft manuscript

Journal pages read on 2026-12-25. Report only: no file was changed.

What was checked: `docs/manuscript/manuscript.md` (the working copy, 879 lines, with
uncommitted edits; line numbers below are that copy's and will move), `docs/manuscript/supplement.md`
(95 lines) and `docs/manuscript/references.bib` (66 entries), against the journal's own pages.
Text in double quotes in a requirement column, or beside a page key, is the page's own wording;
words quoted from the draft or from the earlier reading are introduced as such. Everything else
is paraphrase or my reading, and a recommendation is marked as mine. No rule is stated here that was not on a
page read that day; where the pages are silent, the row says so.

## The three things that matter most

1. **Length.** The main text is at 9,399 words of the 10,000 allowed with no results, discussion
   or conclusions written. About 600 words are left for all three (row B1, section
   "Measurements").
2. **Nothing in the journal's rules blocks the paper.** Pre-registration, prospective tests and
   benchmarks are not mentioned on any page; the AI policy permits what was done and asks for a
   disclosure that the draft already has in outline (rows I1 to I6).
3. **What is missing is the ordinary end matter and the conversion**: CRediT roles, ORCID, the
   data and code archive with a DOI, competing interests, acknowledgments, and a PDF with line
   numbers in place of pandoc Markdown (rows D2, D3, D7, E1, K1).

## Pages read

All ten journal pages returned HTTP 200 and were read in full. None was unreachable.

| Key | Page |
|---|---|
| [SUB] | https://seismica.library.mcgill.ca/about/submissions |
| [AG] | https://seismica.library.mcgill.ca/author-guidelines |
| [POL] | https://seismica.library.mcgill.ca/policies |
| [CHK] | https://seismica.library.mcgill.ca/submission-checklist (and its PDF copy, https://seismica.library.mcgill.ca/libraryFiles/downloadPublic/27, same text) |
| [TPL] | https://seismica.library.mcgill.ca/templates (redirects to `/templates/`) |
| [STY] | https://seismica.library.mcgill.ca/style-guide ("Last updated January 2025") |
| [REV] | https://seismica.library.mcgill.ca/reviewer-guidelines |
| [EDI] | https://seismica.library.mcgill.ca/editor-guidelines |
| [FAQ] | https://seismica.library.mcgill.ca/faq |
| [COC] | https://seismica.library.mcgill.ca/code-of-conduct |
| [README] | https://github.com/WeAreSeismica/templates (README.md, branch `main`) |
| [TEX] | https://github.com/WeAreSeismica/templates/blob/main/submission_latex/seismica_template.tex (the sample article; its text is the template's instructions) |
| [CLS] | https://github.com/WeAreSeismica/templates/blob/main/submission_latex/seismica.cls (searched for options, packages and numbering only) |

Also read, for fees and open calls: https://seismica.library.mcgill.ca/about,
https://seismica.library.mcgill.ca/for-readers and the home page.

One overlap, so that a quote is not counted twice: the sections "Information for Authors",
"Guidelines for Reviewers" and "Guidelines for Handling Editors" of [POL] are word for word the
text of [AG], [REV] and [EDI] (compared line by line; only the headings differ). A rule quoted
from [AG], [REV] or [EDI] is therefore also on [POL].

## Measurements

Counted on the working copy without building anything. Excluded: the YAML header, HTML comments,
the 20 `[TBD ...]` blocks (567 words), the one bracketed editorial note at the head of Section
2.11 (17 words) and the reference list. Headings are counted. A citation key counts as one word.

| Part | Words | Note |
|---|---|---|
| Abstract | 0 | placeholder; own limit of 200, outside the main-text count |
| Non-technical summary | 199 | plus a reserved finding of "at most 35 words" (lines 82 to 85): up to 234 |
| 1 Introduction | 1,054 | 28 citation keys |
| 2 Data and methods | 6,497 | sum of the rows below and the heading |
| 2.1 Pre-registration and data splits | 481 | |
| 2.2 Sequences | 380 | |
| 2.3 Official forecasts, issue times and cells | 224 | |
| 2.4 Information available to the forecasters | 409 | |
| 2.5 Language models, prompt and answers | 925 | Table 1 not included: 80 words in the body, 49 in the caption |
| 2.6 Baselines | 393 | |
| 2.7 Outcomes and scores | 635 | |
| 2.8 Hypotheses and tests | 1,594 | |
| 2.9 Prospective arm | 759 | |
| 2.10 Sensitivity and descriptive analyses | 552 | |
| 2.11 Use of AI tools | 141 | four inline placeholders still to fill |
| 3 Results | 0 | placeholder |
| 4 Discussion | 0 | placeholder |
| 4.1 Limitations fixed by the design | 1,842 | |
| 5 Conclusions | 0 | placeholder |
| **Main text, Sections 1 to 5** | **9,399** | the journal counts the main text "excluding abstract, figure captions, and references" [CHK] |
| End statements | 0 | all placeholders |
| Supplement | 1,600 | 721 of them in Table S1; no limit found for supplements of this article type |

Room under the limit of 10,000 words:

- Abstract: 200 words, counted apart. Nothing written.
- Non-technical summary: 200 words, counted apart; 199 are used before the finding is added.
- Results, discussion (beyond Section 4.1) and conclusions together: **601 words**. If each of
  the 52 citations in the main text is counted as about three printed words, 497. If Table 1 and
  its caption also count, 368. The pages do not say whether tables, table captions, the
  non-technical summary or the end statements count.
- The 11 inline placeholders inside Sections 2 and 4.1 (lines 184, 615, 632, 642, 643, 648, 691,
  692, 694, 700, 852) will add words when they are filled.

Display items against the limit of 10: Table 1 exists; the Results placeholder (lines 705 to 711)
plans Table 2 and Figures 1 to 6. That is 8 of 10. No figure exists yet.

References (a text-level check of keys and fields, nothing resolved online):

- 48 distinct keys are cited in the manuscript (52 citations in Sections 1 to 5); none in the
  supplement. Every cited key has an entry in `references.bib`.
- 47 of the 48 cited entries have a `doi` field (97.9%). The one without is `ICH_2000`, which has
  a `url`. No cited entry lacks both.
- 18 of the 66 entries are never cited. Ten are the to-read list named in the manuscript's
  header comment (lines 27 to 32): `Brehmer_2024`, `Gruver_2023`, `Halawi_2024`, `Mizrahi_2024`,
  `Omi_2013`, `Paleka_2025`, `Pigeot_2003`, `Requeima_2024`, `Savran_2020`, `Schoenegger_2024`.
  The other eight: `Hainzl_2016`, `Helmstetter_2006`, `Lakens_2017`, `Mizrahi_2021`,
  `Schneider_2024`, `Schuirmann_1987`, `Stockman_2023`, `Woessner_2005`.
- No entry truncates its author list ("and others", "et al."). The 28 journal names are all
  written in full.
- There is no reference entry for the USGS catalog (ComCat) or for a seismic network (row E5).

## Requirements, one per row

Status words: **met**; **not met** (absent from the draft today, whatever the reason); **partly**;
**waits** (cannot be written or done before the registered analysis has run, or is done at
submission); **author** (the author's to decide; see the short list near the end).

### A. Scope and article type

| # | Requirement (the page's words) | Page | Status | Where in the draft | Fix or note |
|---|---|---|---|---|---|
| A1 | The scope list names "statistical seismology", "uncertainty analysis and machine learning" and "hazard and risk communication". "Whether or not the topic of a submitted manuscript falls within the scope of Seismica may be left to the discretion of the handling editor." | [POL] | met | Sections 1 and 2 | Forecast evaluation is not named in the list. "If you are unsure whether your article is appropriate for submission in Seismica, we recommend contacting Seismica's Board (info@seismica.org)." |
| A2 | Research articles "present advances in scientific knowledge or understanding. These are typically from 3,000 to 10,000 words in length (excluding references and figure captions) and up to 10 figures". | [AG] | waits | header comment, line 9 (target: Research Article) | Which type fits depends on the result. The draft itself expects the primary test to be inconclusive (lines 171 to 173, 547 to 555). |
| A3 | Reports "contribute peer-reviewed useful information to the public sphere but may not represent a substantive advance in scientific understanding in themselves. Reports should also have at most 10,000 words and 10 figures." | [AG] | waits | whole paper | Same limits as a Research Article, so the choice costs no length. |
| A4 | Null results: Seismica is "willing to consider publications of null results where they are illuminating or instructive in the context of previous published studies." "Null-result manuscripts should include sections on: the background to the study, methods, details of the null results, discussion of the null results in the context of previous work, and scientific and/or technical insights drawn from the null results. This last element is essential for a good null-result report - the insights presented there should serve as a 'take-home message' for other researchers in that field." | [AG] | waits | Sections 1 (background), 2 (methods), 3, 4 and 5 (placeholders, lines 703 to 715 and 855 to 857) | The first two required sections exist. If this type is chosen, Section 3 becomes the details of the null result, Section 4 the discussion against previous work, and Section 5 must be an explicit take-home message. In the LaTeX template: class option `report` and `\reporttype{Null Results Report}` [TEX]. |
| A5 | "Submit your article as the appropriate type (research article, fast report, other report, etc)". Editors "should decide if the manuscript has been submitted in the most appropriate format (e.g., Research Article, Report, Fast Report). If the submission type needs to be changed, then the corresponding author should be informed." | [CHK], [EDI] | author | not in the draft | Decide after the results. A wrong first choice can be changed by the editor. |
| A6 | Fast Reports are "time-sensitive manuscripts (typically submitted within several weeks following an event) written in short form (typically ~3000 words, with 2-3 display items)". | [AG] | met | not used | Does not fit and is not planned. |
| A7 | Pre-registration, registered reports, prospective tests, benchmarks: **nothing found**. The strings "forecast", "prospective", "benchmark" and "preregist" appear on none of the ten pages; "regist" appears only for account registration; "predict" only in the reviewers' table (row L1). | all ten | met | Section 2.1, lines 181 to 216 (OSF registrations cited at lines 195 and 239) | No rule to meet. The frozen protocol and its registration are the paper's to explain, as Section 2.1 does. |

### B. Length and display items

| # | Requirement (the page's words) | Page | Status | Where in the draft | Fix or note |
|---|---|---|---|---|---|
| B1 | "Seismica manuscripts should contain no more than 10,000 words and 10 display items (i.e., figures, tables) in the main text." "Manuscript under 10,000 words (unless you have talked to an editor)". | [AG], [CHK] | partly | Sections 1 to 5: 9,399 words today | Under the limit only because Sections 3, 4 and 5 are empty: 601 words are left for them. Fix: move about 2,000 to 2,500 words to the supplement (candidates: most of Section 4.1 at 1,842 words, the margin's history and the simulation detail in Section 2.8 at 1,594, the lists of Section 2.10 at 552), keeping a short statement of each limitation in the main text. See row B2 for the other route. |
| B2 | "Authors who have long articles of over 10,000 words that cannot be shortened should contact the Executive Editor for Production ahead of submission to see if this can be accommodated." | [AG] | author | not in the draft | Only if cutting fails. The request has to be made before submission. |
| B3 | "Maximum 10 display items in the manuscript (excluding supplementary material)". | [CHK] | met | Table 1 (lines 299 to 310); plan at lines 705 to 711 | 8 planned: Tables 1 and 2, Figures 1 to 6. Two spare. |
| B4 | "Include the word count of the main text (excluding abstract, figure captions, and references) in the "Comments to the Editor" box". | [SUB], [CHK] | waits | not a manuscript item | At submission. The count rule above gives the number. |
| B5 | Reviewers are asked: "Is the paper unnecessarily long? Does it include too many materials that can be found in other sources?" | [REV] | partly | Section 2: 6,497 words | Much of Section 2 restates the registered protocol, which is public and cited. Cutting for B1 also answers this. |
| B6 | Supplement length: no limit found for Research Articles or Reports. The only figure on the pages is for Fast Reports: "Supplementary material may be included (<1000 words and <10 display items)." | [AG] | met | `supplement.md`: 1,600 words, one table | Room to take what leaves the main text. |

### C. Title, abstract, summaries, keywords

| # | Requirement (the page's words) | Page | Status | Where in the draft | Fix or note |
|---|---|---|---|---|---|
| C1 | Abstract "(in English), maximum 200 words, no references included." [TEX]: "This should be in English, no longer than 200 words, and should not include references." | [AG], [TEX] | waits | lines 48 to 67 | The placeholder states the rule and what the abstract may claim under each outcome. |
| C2 | "Seismica encourages the inclusion of a non-technical summary with the initial manuscript". "Your non-technical summary should be one or two paragraphs (about 200 words total)". [CHK], under strong suggestions: "Include a plain-language summary (max 200 words)". [TEX]: "Again, no longer than 200 words." | [AG], [CHK], [TEX] | partly | lines 69 to 87 | One paragraph, 199 words, with a finding of at most 35 words still to come: up to 234. The author guidelines say "about 200"; the checklist and the template say at most 200. Fix: cut about 35 words now so the finding fits. Candidates are the two sentences on what was registered and on the rebuilt catalog (lines 77 to 81). |
| C3 | The summary covers three points: "What is the current issue or problem that your research addresses, and why are you researching it?"; "Without excessive use of jargon, how did you go about collecting and analyzing the data and results?"; "What are the main conclusions of your study? Ultimately, what will the impact of your research be? What societal benefits may be realized?" | [AG] | waits | lines 71 to 87 | The first two are covered. The third waits for the result; the placeholder reserves the finding but not a sentence on impact or benefit. |
| C4 | "Authors are encouraged to include, in addition to the English version of the abstract, up to two additional language translations of the abstract to be included in the typeset paper, also with a maximum of 200 words each." "it is the responsibility of the authors to ensure correct translation." | [AG] | author | none in the draft | Optional. |
| C5 | Title: no rule on length or form found. Reviewers are asked "Is the manuscript's title adequate and accurate?" [TEX] has `\shorttitle`: "used for header, not mandatory but recommended". | [REV], [TEX] | author | line 2 ("Working title", line 9) | Add a short title at conversion. Re-read the question in the title against the result. |
| C6 | Keywords: **nothing found** on any page, and the LaTeX template has no keyword field. | all ten, [TEX] | met | none in the draft | The online submission form was not seen (it needs a login) and may ask for keywords. |

### D. Required sections and statements

| # | Requirement (the page's words) | Page | Status | Where in the draft | Fix or note |
|---|---|---|---|---|---|
| D1 | "All articles must include an abstract, author ORCIDs and author contributions (in the preamble of this tex file), a data and code availability statement, and a list of references." The checklist adds a "Competing Interests statement". | [TEX], [CHK] | partly | headings exist at lines 48, 859, 867, 871, 875, 879 | Every required heading is present; all are placeholders (rows C1, D2 to D7). |
| D2 | "Author contributions statement, using only the Contributor Roles Taxonomy (CRediT)." "there is no requirement to use all 14 roles" [TEX]. | [AG], [TEX] | not met | lines 867 to 869 | Write the roles for the one author. In LaTeX they go in the preamble as `\credit{Role}{Name}` lines, not in a section. |
| D3 | "A Data and Code Availability Statement, detailing where all data and codes used in the study can be accessed. Statements along the lines of "please contact the authors for data access" are not acceptable for data which could be distributed digitally." | [AG] | not met | lines 859 to 865 | The placeholder lists the right contents. It needs the archive's DOI (row E1). |
| D4 | "The corresponding author is responsible for submitting a competing interests statement on behalf of all the authors." "If there are none, state that the authors have no competing interests." [TEX]. Conflicts are "financial and non-financial interests that could directly undermine or be perceived to undermine the objectivity, integrity, and value of a publication". | [POL], [TEX] | author | lines 871 to 873 | The author's statement. For this paper it should cover any credits, prizes or paid plans from the two vendors whose models are scored. [COC] lists "Failure to declare a conflict of interest" as unacceptable behavior. |
| D5 | "Funding disclosures will be published in the "Competing Interests" section of the article." The template's acknowledgments: "Thank all relevant parties and acknowledge funding sources, if any." | [POL], [TEX] | author | lines 871 to 877 | Two places are named for funding. Say it in both, or say in both that there was none. |
| D6 | "Contributors who do not meet all criteria for authorship should be listed in the acknowledgements section." After acceptance, the editors' checklist has "Reviewers should appear in acknowledgements". | [POL], [EDI] | author | lines 875 to 877 | Placeholder. It also takes the sentence on AI writing help (row I5). |
| D7 | "Corresponding author ORCID provided in the text (contributing authors are also encouraged to provide ORCIDs)". | [AG] | not met | line 3 | The author line has a name and "independent researcher" and no ORCID or contact address. The template has `\orcid{...}` and a corresponding-author note. |
| D8 | Reviewers may recommend rejection when "Key elements such as a title, list of authors and affiliations, main text, references, or figures and tables are missing." | [REV] | partly | lines 2 to 3; no figures | Title, author, text and references exist. Affiliation is "independent researcher". Figures and Table 2 wait for the results. |
| D9 | "Each author of a manuscript submitted to Seismica is expected to have made considerable contributions to the final work". AI tools "cannot be granted co-authorship status" (row I2). | [POL] | met | line 3 | One human author. |
| D10 | "Section names are at the discretion of the authors. A simple structure for an article would include an Introduction, Methods and Data, Results, Discussion, and Conclusions". | [TEX] | met | headings at lines 89, 179, 703, 713, 855 | The draft has exactly this structure. |
| D11 | End matter in the template comes in this order: acknowledgments, "Data and code availability", "Competing interests", references; contributions are set from the preamble (paraphrase of the sample article's layout). | [TEX] | partly | lines 859 to 879 | The draft's order is data, contributions, competing interests, acknowledgments. Reorder at conversion. |
| D12 | "Three levels of section headings is the maximum". | [TEX] | met | two heading levels; bold run-in heads in Section 2.8 | Within the limit. |
| D13 | "Supplemental pdf files containing text and figures should be uploaded into the journal submission system. All other supplementary files (e.g., data tables, videos) should be uploaded to a relevant separate repository." "you should title the document `"Supplementary Material for <title of your article>"`" (for the optional supplement template). "Seismica does not copyedit or typeset supplements". | [AG], [TPL] | partly | `supplement.md` line 1 | A separate file exists; it becomes a PDF at submission. Its title is "Supplement to" a shortened title. Large result tables belong in the data archive as files, not in the PDF. |
| D14 | "Seismica considers submissions containing material that has been published in a conference proceedings paper or submitted to the authors' funders, university, or employer as a research activity report or thesis. However, the submission should provide a substantial extension of results, methodology, analysis, conclusions, and/or implications over the previously published work". "Authors must provide details of the previous work with their submission, including relevant citations in the submitted manuscript." | [AG] | partly | lines 183 to 184 | The first-stage analysis "registered and reported in October 2026" has a placeholder for its citation. A hackathon write-up is not one of the kinds the page names, so the safe course is to archive it with a DOI, cite it, and describe it to the editor at submission. |
| D15 | "Material submitted to Seismica must be original and not published or concurrently submitted for publication elsewhere in any language." "Re-use of text or figure is accepted if legitimate, of minor amount, reported transparently and properly attributed". | [POL] | partly | header comment, lines 18 to 19; Section 2.1, line 195 | The methods are taken from the author's own registered protocol, which is public and cited. Nothing in the text says that wording is shared with it. One sentence in Section 2.1 or in the Comments to the Editor would report it. |
| D16 | "Author(s) have secured all necessary copyright permissions for the use of 3rd-party materials in the manuscript." | [SUB] | waits | no third-party figure or table today | Check when the figures exist (the planned map, Figure 2). |

### E. Data and code archiving

| # | Requirement (the page's words) | Page | Status | Where in the draft | Fix or note |
|---|---|---|---|---|---|
| E1 | "Data repositories should be DOI citable and guarantee long-term archiving". "Personal websites and code repositories like GitHub do not meet the standards for long-term, DOI citable archiving because authors make changes to the repository in the future that are not documented in the publication. Fortunately, it is easy to archive a GitHub repository in Zenodo for a DOI-citable version." | [POL], [AG] | not met | lines 861 to 865 | Planned, not done: the placeholder asks for a Zenodo DOI beside the repository URL and the tagged version. |
| E2 | What "GitHub alone" means, in the policy's words: GitHub and similar "do not provide a DOI. This is because DOIs are intended to be associated with "frozen" content". "authors should consider uploading a static copy of their code to a long-term archiving repository while also mentioning in the manuscript where the latest version of the code can be found (and the exact version that was used in the study)." [TEX]: "Github is not considered a persistent repository, and we encourage authors to archive a snapshot of any github-hosted code on zenodo." | [POL], [TEX] | not met | lines 861 to 865 | A GitHub link is allowed as the place of the latest version. It cannot be the only citation: the paper needs a frozen copy with a DOI and the exact version used. The placeholder already names all three. |
| E3 | "the minimum requirement that all codes should meet is that they can be executed to reproduce the results presented in the manuscript upon following the instructions presented in the documentation." | [POL] | partly | Section 2.11, lines 696 to 697; Section 4.1, lines 846 to 849 | The scoring can be repeated from the archived answers; the model answers cannot be regenerated once the primary model is withdrawn, and the draft says both. The availability statement should say which steps run from the archive and with which command. |
| E4 | "Code should include comprehensive documentation, and a license specifying how it may be used or reused by others." | [AG] | partly | line 863 ("license") | Named in the placeholder. The repository's documentation and license file were not opened for this check. |
| E5 | "If the data are derived from a long-term public repository, such as the IRIS DMC, citing this public data source (with details such as seismic network codes) is sufficient." "Where the study has used data from a seismic network, the full FDSN citation should be given if it exists." [TEX]: "Citations for datasets and codes should be included in the references, including citations for any seismic networks from which data was used." | [POL], [AG], [TEX] | partly | lines 220 to 221, 863 to 865; `references.bib` | The catalog and the forecast products are named in the text. The forecast software is in the reference list (`Barall_2025`); the catalog itself is not, and no network is. Fix: add a reference entry for the catalog. Whether a catalog study must also cite the contributing networks is the author's call (list below). |
| E6 | "The data repository should include a readme file or other forms of documentation explaining how the data files should be read, what kinds of data they contain, and any metadata associated with them." "It is strongly recommended to use non-proprietary or cross-platform compatible file formats." | [POL] | waits | line 864 (data manifest) | For the archive when it is built. Not verified here. |
| E7 | "authors are expected to prepare their data/code repositories prior to submission. The authors can choose to make these repositories publicly available upon submission, or to provide a private link to be used for peer-review." | [POL] | waits | lines 861 to 865 | The archive has to exist before the manuscript is submitted. |
| E8 | "Seismica recommends tagging the Seismica community repository in Zenodo". | [AG] | author | not in the draft | Optional. An editor reviews entries to that community. |
| E9 | "Relevant data, code, and samples cited in the manuscript and/or in the Data and Code Availability Statement". | [CHK] | partly | lines 859 to 865 | Covered once rows E1 and E5 are done. |

### F. References and citations

| # | Requirement (the page's words) | Page | Status | Where in the draft | Fix or note |
|---|---|---|---|---|---|
| F1 | "LaTeX submissions should use our bibtex style file included in the Seismica templates; other submissions should use APA reference style, including the full author list for each entry." "Citations should be formatted following the APA 7th edition standard." | [AG], [TPL] | partly | header, lines 4 to 5 | The header names a bibliography and no citation style. In the LaTeX template the style file `abbrvnat_seismica_upcasetitle.bst` does this; for a Word or pandoc route, set APA 7th edition. |
| F2 | "A list of all references cited in the study including DOIs if available." "DOIs should be provided for all references that have them." Editors check after acceptance: "Most (>90%) references should contain DOI information". | [AG], [CHK], [EDI] | met | `references.bib` | 47 of 48 cited entries carry a DOI. `ICH_2000` has a URL; whether a DOI exists for it was not looked up. |
| F3 | "No excess references that are not cited in the paper." "Include only the references you actually cite in your article files for production." | [CHK], [TPL] | partly | `references.bib`; header comment, lines 23 to 25 | 18 of 66 entries are not cited. The header comment already says they are removed at submission. |
| F4 | "All citations in the text must be listed in the references section, and all listed references must be cited at least once in the text." | [TEX] | partly | whole text | First half met: all 48 cited keys resolve. Second half is row F3. |
| F5 | "List all authors for each reference in the bibliography (the style for AGU journals truncates author lists and should not be used)." | [TPL] | met | `references.bib` | No truncated author list. |
| F6 | "Try to standardize how journal names are included". | [TPL] | met | `references.bib` | All 28 journal names are written in full. |
| F7 | "Citations to unpublished work (ie "submitted" or "in review") are not permitted unless the work has been preprinted and the preprint DOI is provided." | [AG] | met | for example lines 107 to 108 | Every preprint cited has a DOI field. |
| F8 | ""Personal Communication" citations are not permitted". Editors: "If the manuscript cites unpublished or untraceable sources (e.g., papers "submitted" or "in review" without a preprint DOI, or "personal communication"), the manuscript may be returned to the authors with a request to remove or replace the citations." | [AG], [EDI] | partly | lines 119, 216, 398 to 399, 836 | No personal communication. Four passages send the reader to "the repository" (the literature search log, the deviations log, the formulas of the ETAS reimplementation, the mock reviews) with no citable target. Fix: cite the archived snapshot by DOI and give the file path. |
| F9 | "Follow the TeX formatting conventions used in the template example for things like citations (\citet, \citep) and references (\ref)." "We ask that you stick to" `\citep` and `\citet` [TEX]. | [TPL], [TEX] | partly | whole text | The pandoc forms map one to one. One citation mixes both forms inside a bracket and needs a hand edit (line 396). |
| F10 | "Seismica strongly suggests that authors consider ensuring that their citations are inclusive and conscientious". "Citation Diversity Statements are not required, but efforts should be made to cite widely, such as citing non-English works, non-academic works, and policy documents." | [AG] | author | reference list | A suggestion, not a requirement. Worth one look when the literature refresh is merged. |

### G. Figures, tables, equations, units and house style

| # | Requirement (the page's words) | Page | Status | Where in the draft | Fix or note |
|---|---|---|---|---|---|
| G1 | "Figures should be sized so that their text is readable at either full or half A4 page width (i.e., 180 or 86 mm width). The maximum figure height is 200 mm. Authors should provide figures at a minimum of 300 dpi resolution." | [AG] | waits | plan at lines 705 to 711 | No figure exists. Build the six planned figures to these sizes from the start. |
| G2 | "Figures with multiple parts must be combined in a single file that conforms to the figure size limits." Sub-parts: "label them alphabetically as a, b, c, etc. with lower-case letters"; in the text "Figure 1a". | [AG], [STY] | waits | Figures 2, 5 and 6 are planned with more than one part | As above. |
| G3 | "Color palettes used in figures should be perceptually-uniform when possible and color-vision-deficiency (CVD) friendly". "Revisions may be requested to figures based on choice of colormaps." "Seismica recommends using the perceptually uniform and CVD-friendly Scientific Colour Maps package." | [AG] | waits | no figure yet | The one accessibility rule for figures on the pages. Alternative text for figures is not mentioned anywhere. |
| G4 | "Figures included in text at the appropriate points". "Place figures within text, not at the end of the document". | [AG], [CHK] | waits | no figure yet | At conversion. |
| G5 | After acceptance: "Each figure must be a png at publication resolution (300+ dpi)" [CHK]; "separate publication-ready figures in .png or .pdf format at a minimum of 300 dpi resolution" [AG]. | [CHK], [AG] | waits | no figure yet | The two pages differ on PDF. PNG at 300 dpi or more satisfies both. |
| G6 | "Figures should be labeled, captioned, and referenced within the text". For the docx and odt templates: "Place captions below tables and figures, with the tags on the captions ("Figure 1", "Table 1") in bold." | [TEX], [TPL] | partly | Table 1, lines 299 to 310 | The tag is bold; the caption stands above the table. The sample article also puts the caption after the table body. Move it at conversion. |
| G7 | "any table that is included in Supplementary Material instead of in the main text will be greatly appreciated; if tables are included in the main text, production of an accepted article will take longer." "Simple tables are accepted. Complex tables should be in Supplementary Materials." "Place tables in supplementary materials rather than in text" (a strong suggestion). | [AG], [TEX], [CHK] | author | Table 1 (six columns, long cells); Table 2 planned | A wish, not a rule. See the list for the author. |
| G8 | "Equations can be included in the text, and should be labeled so they can be referenced." "Please type vectors and matrices in bold". "When referring to equations, do not capitalize." | [TEX], [STY] | met | inline math only (for example lines 423 to 425, 449) | No displayed or numbered equation, no vector or matrix, no reference to an equation. |
| G9 | "all standard SI unit abbreviations are acceptable." Best practice, not checked by the copyeditors: "Use non-breaking space (~ in LaTeX) between numbers and their units, when applicable." | [STY] | partly | throughout (for example lines 223 to 224, 385) | Units are SI or defined in the text (nats). The Markdown source has ordinary spaces before units; make them non-breaking at conversion. |
| G10 | "The first use of all acronyms and initializations must be defined within text, with the abbreviation in parentheses." (checked by the copyeditors) | [STY] | partly | see note | Defined at first use: USGS (92), OAF (93), RJ (96), ETAS (99 to 100), LLM (110), ComCat (220 to 221), CSEP (671 to 672), mb (775). Not defined: AI (lines 74 and 687), UTC (194), SHA-256 (196), JSON (332). "M" for magnitude is used from line 158 without being introduced. "PIT" appears only in the Results placeholder (line 709); spell it out when that is written. |
| G11 | "Hyphens (-) link compound words. En dashes (–) are often used between two numbers to denote a range." (checked) | [STY] | met | for example lines 243, 654 | Number ranges use an en dash or the word "to". No em dash in the file. |
| G12 | "When referring to a figure, table, or section in your article, capitalize "Figure", "Table", or "Section"." "you should be consistent throughout your article" on "Figure" against "Fig." (checked) | [STY] | met | throughout | Always "Section", "Table", "Figure" in full. The lower-case "section 1.5" at line 520 refers to a cited document. |
| G13 | "supplemental items should be labeled with the letter "S" and a number, as in "Supplemental Section S1" or "Supplemental Figure S4a"." (checked) | [STY] | partly | lines 204, 216, 624 to 625 ("Supplement Section S1", "S3"); lines 328, 491, 509, 745 ("Table S1") | Change to "Supplemental Section S1" and "Supplemental Table S1". The placeholder at line 648 already uses "Supplemental Table". |
| G14 | "When magnitude refers to any kind of magnitude type, write as M<5, M≥7. Do not use spaces. For moment magnitude, use Mw". In LaTeX: "Write `$M{<}5$` or `$M{\geq}7$` to suppress extra spaces in math mode." (checked) | [STY] | met | 41 uses, for example lines 158, 225, 242 | None has a space. Keep it so in LaTeX with the form the guide gives. |
| G15 | Best practice: "For terms like p-value or t-test, italicize p, t. Hyphenate the term, and do not capitalize." | [STY] | met | line 540 ("bootstrap-*t*") | Neither term is used; the one statistical letter is in italics. |
| G16 | Best practice: "Write long form dates as dd M yyyy: for example, 25 January 2022". "Use 24-hour time. UTC is the default time zone unless otherwise specified." | [STY] | met | for example lines 194, 586 | Table 1 shortens month names ("30 Sep 2024"); spell them out if space allows. |
| G17 | "Labeling and linking to section headings is not recommended." Reason given: "The XML `Full text' for published articles cannot handle linking to sections at present." | [TEX] | partly | "Section 2.x" in plain text throughout; numbers typed into the headings (lines 89 to 855) | Plain-text section references are what the template wants. The class numbers sections itself (`\setcounter{secnumdepth}{3}` in [CLS]), so the typed numbers come out of the headings at conversion and every reference is rechecked by hand. |
| G18 | "footnotes are permitted", "though we encourage authors to really think about whether a footnote is necessary". | [TEX] | met | none | No footnote in the draft. |

### H. Language

| # | Requirement (the page's words) | Page | Status | Where in the draft | Fix or note |
|---|---|---|---|---|---|
| H1 | "Seismica has no preference for British vs American spellings, as long as manuscripts are self-consistent throughout." | [AG] | met | throughout | American. A search for common British forms found none. |
| H2 | "Authors must run a complete spelling and grammatical check before submission". "Spell-check and proofread your manuscript". | [AG], [CHK] | waits | not run for this check | At submission. |
| H3 | Inclusive language. The only wording rule is for the replies to reviewers: "Authors should be cautious of any implicitly biasing and racially/gender-specific coded language. To avoid misaddressing the reviewers and editors, we strongly recommend writing in a passive, gender-neutral style (e.g. "the reviewer says ..." rather than "he/she says")". | [AG] | met | not a manuscript item | Applies to the response letter at revision. No inclusive-language rule for the article text was found. |
| H4 | Participants are expected to "critique scientific ideas rather than individuals, identities, or specific groups." | [COC] | met | Section 1, lines 103 to 108 | Earlier work is criticized by result, with citations, not by person. |

### I. Use of AI tools

The policy is one paragraph, the last under "Originality" in the Ethical Guidelines of [POL]. In
full:

> We acknowledge the valuable role that AI tools, including Large Language Models (LLMs) and LLM
> agents, can make valid contributions to the research and writing process. Therefore, we permit
> the utilization of these AI tools to enhance the quality of submissions. However, we emphasize
> that the responsibility for the content of the manuscript lies solely with the authors; since AI
> tools cannot assume responsibility for the content they produce, they cannot be granted
> co-authorship status. We ask the authors to always verify any results coming out of any
> interactions with AI. Moreover, the use of such tools should be explicitly mentioned in the
> manuscript: if AI significantly contributed to the scientific content (e.g., writing code,
> symbolic mathematics, etc.) it should be included in the Methods section. If it was used for
> writing assistance, it suffices to include a statement in the acknowledgements ("We used [AI
> tool name + version] to assist in drafting the manuscript").

That is the whole policy for authors. It does not define "significantly", names no forbidden use,
and says nothing about AI-made figures or data, or about a study whose subject is an AI system. One
more sentence concerns reviewers [REV]: "reviewers may not paste text from submitted manuscripts
into ChatGPT or similar AI language models when composing reviews."

| # | Requirement (the page's words) | Page | Status | Where in the draft | Fix or note |
|---|---|---|---|---|---|
| I1 | "we permit the utilization of these AI tools to enhance the quality of submissions." | [POL] | met | Section 2.11 | Writing the pipeline with a coding assistant is a permitted use. |
| I2 | "the responsibility for the content of the manuscript lies solely with the authors; since AI tools cannot assume responsibility for the content they produce, they cannot be granted co-authorship status." | [POL] | met | lines 3, 693 to 694 ("I am responsible for all of its content") | One human author; the sentence of responsibility is there. |
| I3 | "We ask the authors to always verify any results coming out of any interactions with AI." | [POL] | partly | lines 700 to 701 | "What I verified myself" is a placeholder. This is the sentence a referee will read most closely; it needs the author's own concrete account. |
| I4 | "the use of such tools should be explicitly mentioned in the manuscript: if AI significantly contributed to the scientific content (e.g., writing code, symbolic mathematics, etc.) it should be included in the Methods section." | [POL] | partly | Section 2.11, lines 687 to 701, inside "Data and methods" | In the right place and explicit. Still open: the tool and its versions (line 691), the review process (line 692), the count of evaluated models from the assistant's vendor (line 694), and the author's approval of the wording (editorial note, lines 689 to 690). |
| I5 | "If it was used for writing assistance, it suffices to include a statement in the acknowledgements ("We used [AI tool name + version] to assist in drafting the manuscript")." | [POL] | partly | line 693 ("The same assistant helped draft this manuscript"); Acknowledgments, lines 875 to 877 | Said in the Methods, not in the Acknowledgments, which is where the policy puts it. Add the one sentence there too, with tool name and version. |
| I6 | The same sentence as I4, for AI contributions other than code. | [POL] | met | lines 440 to 444, 503 to 509, 834 to 837 | The reviews by LLM agents that changed the design are disclosed in the Methods and the limitations, with what they changed. |

### J. Preprints, license, fees

| # | Requirement (the page's words) | Page | Status | Where in the draft | Fix or note |
|---|---|---|---|---|---|
| J1 | "Seismica encourages posting of preprints on any channel of the authors' choice". "authors should disclose details of preprint posting, including DOI and licensing terms, upon submission of the manuscript (via the 'Comments to the Editor' box in the submission system)". "we recommend a Creative Commons CC-BY license". | [AG] | author | not in the draft | Whether and where to post. [README]: "The submission template produces a PDF that is suitable for preprinting." |
| J2 | "Once the manuscript is published, the author's responsibility is to ensure that the preprint record is updated with a publication reference, including the DOI and a URL link to the published version". | [AG] | waits | not a manuscript item | Only if a preprint is posted. |
| J3 | "Articles accepted to Seismica are published under a CC-BY 4.0 license with copyright retained by authors by default. If you anticipate needing a different license to comply with regulations or job requirements (e.g., as government employees), please note this during submission". | [AG] | met | not a manuscript item | Nothing to do unless a different license is needed. |
| J4 | "Articles are free to publish and free to read without a subscription". "we do not charge for publishing or reading papers." | [POL], [FAQ] | met | not a manuscript item | No fee of any kind. |

### K. Submission format and process

| # | Requirement (the page's words) | Page | Status | Where in the draft | Fix or note |
|---|---|---|---|---|---|
| K1 | "For initial submission, authors should submit a PDF file containing the manuscript and figures, and a separate PDF for any Supplementary Materials." Minimum: "Line numbers", "Double spacing", "Font size 12 or larger". | [AG] | not met | header comment, line 25 (renders to HTML) | The draft is pandoc Markdown. The LaTeX class sets line numbers and double spacing by itself (`\linenumbers`, `\doublespacing` in [CLS]). |
| K2 | "We strongly encourage authors to use one of the Seismica templates (docx, odt, or tex) for initial submission, but this is required only for accepted manuscripts". Adherence "will be strictly enforced if an article is accepted for publication." "a submission in docx or odt format will likely take several extra days in production". [README]: "It compiles with pdflatex." | [AG], [README] | author | not started | LaTeX, Word or OpenDocument; see the list for the author. |
| K3 | "Do not modify the LaTeX class file". "Do not add custom macros to your LaTeX file." "Do not add packages to the LaTeX template." On packages: "Mostly, no"; `siunitx` "is already loaded by default. We know for a fact that using" `tikz` "to make graphics will cause problems." | [TPL], [TEX] | not met | not started | Applies at conversion. A pandoc-made LaTeX file brings its own preamble and packages, so the converted body has to be placed into the journal's sample article, not compiled alone. Make the figures outside LaTeX. |
| K4 | "The authors should suggest potential peer reviewers in the Comments to Editor box". "Authors may list reviewers who should not be contacted due to conflicts of interest, or other concerns." "Any other Reviewers or Handling Editors that may have competing interests should also be named." Authors can help "by including women, early career scientists, and members of other underrepresented groups in their lists of suggested reviewers." | [AG], [SUB] | author | not a manuscript item | A list to prepare. The pages give no number of reviewers to suggest. The regional-reviewer advice is for a study that "focuses on a specific geographical location", which this one does not. |
| K5 | Double-anonymous review is on request: "The submitted manuscript PDF should not include author names and affiliations, an author contributions statement, identifiable details within a data and code availability statement, or acknowledgements. However, a statement on data/code availability should be included in a cover letter or Comments to the Editor." "remaining completely anonymous may not be possible since authors may be publicly linked to datasets they collected". The template's `anonymous` option "Will NOT print authors information and acknowledgements, but WILL PRINT data availibility section, so be careful!" | [AG], [TEX] | author | lines 195, 239, 587, 861 to 865 | The text cites the author's own registrations by name and points to the public repository, so the paper cannot be made anonymous without removing its evidence of registration. |
| K6 | Cover letter: **none is asked for.** The pages mention one only for the data statement under double-anonymous review (row K5) and for appeals. What the editor needs goes in the "Comments to the Editor" box: the word count (B4), suggested reviewers (K4), any preprint's DOI and license (J1), a different license (J3), a request for double-anonymous review (K5). | [AG], [SUB], [POL] | met | not a manuscript item | Prepare the box's text instead of a letter. |
| K7 | "The corresponding author must register at Seismica.org to create an account." "All authors must be included as "Contributors"." "The submission adheres to ALL points in the Submission Checklist" (a box to tick at submission). | [AG], [SUB] | waits | not a manuscript item | At submission. |
| K8 | "Peer review reports and rebuttal letters will be published online alongside the published paper if the manuscript is accepted." | [AG] | met | not a manuscript item | To know, not to do: the reviews and the replies become public. |

For the calendar, not counted as requirements: "Editors aim to return a first decision within eight
weeks after submission" [AG]; reviewers "will be asked to return reviews in 4 weeks" [REV]; "Seismica
will normally expect a revised version of the manuscript, together with a rebuttal letter, to be
submitted within 6 months of receiving the peer review comments" [AG], with a response letter, a
version showing the changes and a clean version.

### L. What reviewers and editors may reject for, where it touches a forecasting paper

| # | Requirement (the page's words) | Page | Status | Where in the draft | Fix or note |
|---|---|---|---|---|---|
| L1 | Grounds for rejection: "The submission contains unsubstantiated pseudoscience or other work can be readily disproven or is unreproducible (for example, accurately predicting future earthquakes in space and time)." | [REV] | met | lines 175 to 177; summary, lines 85 to 87; title, line 2 | The paper says "forecast" throughout and states: "Nothing in this paper predicts individual earthquakes". The five uses of "predict" are those two disclaimers and the predicted outcomes of the negative controls (lines 169, 522, 765). The word "unreproducible" in the same sentence is row E3. |
| L2 | "A clear hypothesis or motivation for the study hasn't been established." | [REV] | met | lines 156 to 173 (hypothesis), 110 to 143 (motivation) | The primary hypothesis is stated with its margin in the introduction. |
| L3 | "Non-compliance with Seismica's data policy." Also a reason for rejection without review: "non-compliance with data requirements". | [REV], [AG] | not met | lines 859 to 865 | Rows D3, E1 and E2. This is the one listed ground the draft would fail today. |
| L4 | Rejection without review is possible for a paper "of insufficient interest" or "outside the scope of the journal". | [AG] | waits | whole paper | An inconclusive primary test is the expected outcome. How it is framed, and under which article type (rows A2 to A5), decides how this reads to an editor. |
| L5 | Grounds for revision: "Lack of error analysis, flawed error analysis, or lack of information about assumptions." | [REV] | met | Section 2.8, lines 464 to 555; Section 4.1 | The bound, its simulated size and power, and the assumptions are stated before any result. |
| L6 | Grounds for revision: "the manuscript draws unsubstantiated conclusions from the data/evidence presented". Reviewers are asked: "Are the conclusions adequate and supported by the data?" | [REV] | waits | lines 50 to 67 | The abstract placeholder fixes in advance what may be claimed under each outcome. Sections 3 to 5 have to keep to it. |
| L7 | Reviewers are asked: "Are the methods appropriate and described in sufficient detail to be transparent and reproducible?" | [REV] | met | Section 2 | Detailed to a fault; see row B5 for the cost in length. |
| L8 | Reviewers are asked: "If the study disagrees significantly with the current academic consensus, is there a substantial case?" | [REV] | waits | Section 4 (placeholder) | Depends on the result. |
| L9 | Grounds for revision: "Some key references are missing. Synthesis of previous work lacks breadth or understanding of the field." | [REV] | partly | Section 1; header comment, lines 27 to 32 | Ten works listed as to read before the discussion is written are in the reference file and still uncited; one more (`Nandan_2019`) is cited from its abstract only (lines 36 to 38). |

## Changed since the earlier reading

The earlier reading is `docs/research/seismica-guidelines.md`. All 28 of its quotations still
appear word for word on today's pages (compared mechanically), and the style guide carries the
same date ("Last updated January 2025"). So no rule that it quotes has changed. The differences
are of three kinds: its paraphrase is narrower than the page; the page was not read then; the
template repository has changed. No copy of the pages as they stood then was available, so for
the first kind I cannot say whether the page changed or the earlier reading left something out.

| # | Earlier file says | Today's page says | Effect |
|---|---|---|---|
| 1 | "Encouraged, not required: a non-technical summary of about 200 words" | [CHK]: "Include a plain-language summary (max 200 words)". [TEX]: "Again, no longer than 200 words." ([AG] still has "about 200 words total".) | Two of three places make 200 a ceiling. The drafted summary will pass it (row C2). |
| 2 | "Competing Interests statement (state that there are none if so); funding is disclosed there." | [POL] agrees, and [TEX] also puts funding in the acknowledgments: "Thank all relevant parties and acknowledge funding sources, if any." | State funding in both (row D5). |
| 3 | "Double-anonymous review on request; the LaTeX `anonymous` option still prints the data availability section." | [AG] adds that the anonymous PDF "should not include" "identifiable details within a data and code availability statement", and that "a statement on data/code availability should be included in a cover letter or Comments to the Editor." | Bears only on the choice in row K5. |
| 4 | "Desk rejection: out of scope, not original, of insufficient interest, poor language, or data rules not met." | [AG] lists six reasons; the sixth is "otherwise inappropriate". | An open-ended reason exists. |
| 5 | Research Article: "typically from 3,000 to 10,000 words in length (excluding references and figure captions) and up to 10 figures." | [AG] unchanged. [FAQ], not read then, puts it without "typically": "Research articles can be of any length of between 3,000 and 10,000 words, and Fast Reports should be less than 3,000 words." | The FAQ reads as a hard range and does not mention the exception by request (row B2). |
| 6 | "a revision due within 6 months" | [AG]: "Seismica will normally expect a revised version" "within 6 months". [EDI], not read then: "Although strict timelines are not applied to revisions, if a paper has been awaiting revision for 6 months, the handling editor should get in touch with the authors". | Softer than "due". |
| 7 | "Not found on the pages read": "which reference style the template's `.bst` produces." | [README] names the file `abbrvnat_seismica_upcasetitle.bst`, "which describes citation formatting". [CLS] loads `natbib` with the option `round`: author and year in round brackets (read from the class file; nothing was compiled). | Answers the open point as far as reading can. |
| 8 | "Class options: anonymous, breakmath, languages, preprint, report, supplement." | [TEX] lists the same six. [CLS] also declares `review` and `onecolumn` (the latter under the comment "used for review"), which the instructions do not offer to authors. | Use only the six. |
| 9 | "References, with DOIs where they exist; nothing uncited." | [EDI], not read then, gives the editors' threshold after acceptance: "Most (>90%) references should contain DOI information". | Met at 97.9% (row F2). |
| 10 | "On `/policies`, the Ethical Guidelines were read in full; the Editor and Reviewer sections further down only as a summary." | Read in full today: they are the same text as [REV] and [EDI]. | Nothing new beyond those two pages. |
| 11 | Scope: ""statistical seismology" is listed; forecast evaluation is not named." | Still so. The list also names "uncertainty analysis and machine learning" and "hazard and risk communication". [FAQ]: "Seismica accepts any submission that roughly covers the fields of earthquake science or geophysics." | A little more support for the fit (row A1). |
| 12 | Not in the earlier file (pages not read then) | [EDI], after acceptance: "Reviewers should appear in acknowledgements"; "editable article files are provided (including a .bib file if the tex template is used)"; "Each figure should be uploaded as a separate file, ideally in png or pdf format". [EDI], before review: a manuscript with untraceable sources "may be returned to the authors with a request to remove or replace the citations." [COC]: "Failure to declare a conflict of interest" is listed as unacceptable behavior. | Rows D6, F8, D4. |
| 13 | Not in the earlier file (pages it did read) | The rule on earlier reports of the same work (row D14); "Citations for datasets and codes should be included in the references" [TEX] (row E5); the supplement's title [TPL] (row D13); "Labeling and linking to section headings is not recommended" [TEX] (row G17); the suggestion on inclusive citations [AG] (row F10); "Any other Reviewers or Handling Editors that may have competing interests should also be named" [SUB] (row K4); display items counted "excluding supplementary material" [CHK] (row B3). | Each is a row above. |
| 14 | Template repository, as read for the earlier file (committed 2026-11-11) | The latest commit on `main` is dated 2026-11-12, with the message "font for sans-serif Japanese text"; the one before is dated 2026-02-09 ("fix supplement option lstlisting, and add more bib examples to submission template"). | Fonts for a Japanese abstract. No effect on this paper; the options and instructions quoted in the earlier file are unchanged. |

## For the author to decide

Each with my recommendation.

1. **Length (B1, B2).** Cut, or ask for more than 10,000 words. *Recommendation:* cut. Move
   roughly 2,000 to 2,500 words of Sections 2.8, 2.10 and 4.1 to the supplement, which has no
   stated limit, and keep one or two sentences per limitation in the main text. Ask the Executive
   Editor for Production only if the paper is still over once the results are written.
2. **Article type (A2 to A5, L4).** Research Article or Null Results Report. *Recommendation:*
   keep writing it as a Research Article, and make sure the conclusions hold an explicit
   take-home message, so that either type is possible. Decide when the result is known. If the
   primary test is inconclusive and nothing else stands out, write one short question to
   info@seismica.org about type and scope before submitting.
3. **Template (K1 to K3).** LaTeX, Word or OpenDocument. *Recommendation:* the LaTeX template,
   from the first submission. It gives line numbers and double spacing by itself, it is what the
   journal asks for most strongly, and Word adds days in production. Convert once, late, when
   the text is stable.
4. **The AI statement (I3 to I5).** The wording of Section 2.11, and what you checked yourself.
   *Recommendation:* name the tool and versions, say in one or two plain sentences what you
   verified by hand, keep the paragraph in the Methods, and repeat one sentence in the
   Acknowledgments, where the policy puts writing help.
5. **Competing interests and funding (D4, D5).** *Recommendation:* disclose every credit, prize
   or paid plan from either vendor, and say again there that the assistant's vendor is one of
   the two whose models are scored. If there was no funding, say so in both places.
6. **CRediT roles and ORCID (D2, D7).** Yours to supply. *Recommendation:* list only the roles
   that apply; the journal does not ask for all fourteen.
7. **Preprint (J1).** *Recommendation:* post one when you submit, under CC-BY, and give its DOI
   and license in the Comments to the Editor. The journal encourages it and the template makes a
   suitable PDF.
8. **Anonymous review (K5).** *Recommendation:* do not ask for it. The paper's evidence of
   registration carries your name.
9. **Suggested reviewers (K4).** *Recommendation:* prepare a short list across the three fields
   the paper touches (operational aftershock forecasting, forecast evaluation, evaluation of
   language models), with anyone who should not be asked. The number is my suggestion; the pages
   give none.
10. **Tables in the main text (G7).** The journal would like them in the supplement.
    *Recommendation:* keep Table 2, the primary result, in the main text. Keep Table 1 if it
    can be made simpler (shorter cells); otherwise move it to the supplement and name the five
    models in a sentence.
11. **Citing the catalog and the networks (E5).** *Recommendation:* add a reference entry for
    the catalog with its DOI if it has one. Cite seismic networks only if the editor asks: the
    study uses a catalog, not network recordings.
12. **The earlier write-up (D14, D15).** *Recommendation:* archive it with a DOI, cite it where
    the placeholder is, and tell the editor in the Comments box that it, the registered protocol
    and the public repository exist and what the paper adds to them.
13. **Smaller choices.** A short title (C5): add one. Translated abstracts (C4): skip unless
    you can vouch for the translation. The Seismica community on Zenodo (E8): tag the archive.
    Inclusive citations (F10): one look when the literature refresh is in.

## What I did not check

- The online submission form. It needs an account, so its fields (keywords, metadata, the exact
  boxes) were not seen.
- The Word and OpenDocument templates and the OpenDocument supplement template (not opened), and
  the Overleaf copy of the LaTeX template.
- The class file beyond a search for its options, packages and numbering; the bibliography style
  beyond its handling of DOIs and URLs. Nothing was compiled, so the printed look of citations
  and references is not confirmed.
- Whether any page changed since the earlier reading: no archived copies were compared.
- Special-issue pages, announcements, the editorial team page, the privacy and cookie pages. The
  home page was searched for an open call and none was seen.
- Pages outside the journal that its rules point to: the CRediT site, Zenodo's help pages, the
  APA style file, the colormap references.
- The references themselves: whether each DOI resolves and each entry's details are right, and
  whether `ICH_2000` has a DOI. Only keys and fields were compared.
- The rendered paper. Word counts are of the Markdown source by the rule stated above; a count
  of the typeset text will differ a little.
- The figures (none exist), the planned Table 2 and the supplement's planned tables.
- The repository's documentation, license and data files, and anything under its data, runs or
  results folders.
- Spelling and grammar beyond a search for common British spellings.
- The science. This check is of form against the journal's rules only.
- Copyright of third-party material and the vendors' terms for publishing model answers.

[SUB]: https://seismica.library.mcgill.ca/about/submissions
[AG]: https://seismica.library.mcgill.ca/author-guidelines
[POL]: https://seismica.library.mcgill.ca/policies
[CHK]: https://seismica.library.mcgill.ca/submission-checklist
[TPL]: https://seismica.library.mcgill.ca/templates
[STY]: https://seismica.library.mcgill.ca/style-guide
[REV]: https://seismica.library.mcgill.ca/reviewer-guidelines
[EDI]: https://seismica.library.mcgill.ca/editor-guidelines
[FAQ]: https://seismica.library.mcgill.ca/faq
[COC]: https://seismica.library.mcgill.ca/code-of-conduct
[README]: https://github.com/WeAreSeismica/templates
[TEX]: https://github.com/WeAreSeismica/templates/blob/main/submission_latex/seismica_template.tex
[CLS]: https://github.com/WeAreSeismica/templates/blob/main/submission_latex/seismica.cls
