# Referee round: citation check against primary sources

Scope: every work listed in `referee-2-seismology.md` section 4 and
`referee-3-llm-evaluation.md` section 4, checked against a record I read in this session.
Nothing here has been applied: `references.bib` and `manuscript.md` are unchanged.

## How each row was checked

- **DOI rows**: the Crossref record for that DOI (`https://api.crossref.org/works/<DOI>`), or
  the DataCite record for the two USGS `10.5066` DOIs. The table links the DOI.
- **arXiv and EarthArXiv rows**: the record of that identifier in the Valency literature
  index (a copy of the arXiv, EarthArXiv or PubMed metadata, with the abstract). I did not open
  the arxiv.org pages themselves.
- **Web pages** (USGS page, meeting abstract, poster, blog post, repository record): fetched
  and read; the poster PDF was read directly.
- Where Crossref lacked something (co-authors of two BSSA papers, pages, abstracts) I used
  OpenAlex or Semantic Scholar and say so in the row.
- "Abstract read" means the finding the referee attributes to the work was compared with the
  abstract. "Title only" means no abstract was available in the record. No full text was read.

Verdicts: **verified** (found, details match the referee's description), **differ**
(found, something differs; the row says what), **not found**.

Counts of works not yet in `references.bib`:

| List | Works | Verified | Differ | Not found |
|---|---|---|---|---|
| Referee 2, section 4.2 | 27 | 24 | 3 | 0 |
| Referee 3, section 4.1 | 51 | 45 | 6 | 0 |

Referee 3 also lists 7 works that are already in `references.bib`; all 7 match their records.
Referee 2's section 4.1 (citations already in the draft) is a separate table below: of the
details the referee questions, 2 could not be verified and 1 is in a different source than
stated.

## Referee 2, section 4.1: details questioned in citations already in the draft

| Key | Detail questioned | Finding | Source |
|---|---|---|---|
| `van_der_Elst_2022` | Abstract says the public forecast was an automated RJ forecast at first and ETAS from 11 January 2020, evaluated prospectively | **Differ (source of the detail).** The bib entry matches Crossref (SRL 93(2A), 620–640). The paper's abstract says the forecasts "are based on the epidemic-type aftershock sequence (ETAS) model", were released and archived so as to allow "a truly prospective test", and that a retrospective analysis shows ETAS "is a substantial improvement over the existing Reasenberg and Jones (1989) forecast model". It does not mention an RJ forecast first or 11 January 2020. That statement is in a meeting abstract by van der Elst, Michael and Hardebeck (SSA 2021 Annual Meeting, "A Prospective Evaluation of a Publicly Released ETAS Aftershock Forecast During the 2020 SW Puerto Rico Sequence"). Full text of the paper not read. | [doi](https://doi.org/10.1785/0220210222); [SSA 2021 abstract](https://seismosoc.secure-platform.com/a/gallery/rounds/27/details/6750) |
| `Barall_2025` | The DOI is not verified | **Verified.** DataCite: title "Operational Aftershock Forecasting", creators Michael Barall and Nicholas J. van der Elst, publisher U.S. Geological Survey, year 2025, type Software, URL `https://code.usgs.gov/esc/oaf/opensha-oaf`. All match the entry. The commit `08a274bd` was not checked. | [doi](https://doi.org/10.5066/P1FJSYVJ) |
| `Page_2016` | Mainshock magnitude range of the fit | **Not verified.** The entry matches Crossref. The abstract (OpenAlex) supports the three uses (parameters by Garcia et al. tectonic region, time-dependent completeness, variability between sequences) and adds "Bayesian updating of the forecast as sequence-specific information becomes available". It gives no magnitude range; one web search did not surface it. It needs the full text. | [doi](https://doi.org/10.1785/0120160073) |
| `Hardebeck_2019` | Weak for "updated as a sequence unfolds" | **Referee's reading confirmed.** The abstract (OpenAlex) is about generic California parameters fitted to M≥5 mainshocks since 1980; its only link to updating is that the distribution of a-values "can be used as the prior for Bayesian updating of the a-value as a sequence progresses". `Page_2016` is the stronger source for the clause. | [doi](https://doi.org/10.1785/0220180240) |
| `Wells_1994` | Coefficients −2.44 and 0.59 are those of subsurface rupture length, all slip types | **Not verified.** The entry matches Crossref and OpenAlex. The abstract confirms that regressions on subsurface rupture length exist and that "the regressions for all slip types" are considered "appropriate for most applications". It prints no coefficients. A scanned copy of the paper was fetched but its table could not be rendered or read here. | [doi](https://doi.org/10.1785/bssa0840040974) |
| `Stockman_2024` | Notes say accepted at TMLR; entry is still an arXiv `@misc` | **Verified, and now published.** arXiv v3 comment: "Accepted to Transactions on Machine Learning Research (TMLR), 2026". The journal's own BibTeX record gives title, authors Samuel Stockman, Daniel John Lawson, Maximilian J. Werner, journal TMLR, ISSN 2835-8856, year 2026, OpenReview id `dIcNAg6ZuZ`. Abstract: "none of the five NPPs tested outperform ETAS". An updated entry is suggested below. | [TMLR bib](https://jmlr.org/tmlr/papers/bib/dIcNAg6ZuZ.bib); [arXiv](https://arxiv.org/abs/2410.08226) |
| `Xiong_2026`, `Zhu_2026` | Preprints carrying "only now" | **Verified as preprints** (no journal reference in either record). Xiong et al.: the model "Fusion" has the highest temporal likelihood on the 2016–2017 Amatrice–Visso–Norcia sequence, "outperforming both ETAS and a purely neural point-process baseline"; no gain in magnitude likelihood. Zhu: "the data-driven approach outperforms the operational USGS Reasenberg-Jones forecast" on global sequences and "matches the well-tuned ETAS baselines" on daily forecasting. See the "only now" section. | [2608.18791](https://arxiv.org/abs/2608.18791); [2607.24109](https://arxiv.org/abs/2607.24109) |
| `Nandan_2019` | Abstract is about the full distribution of numbers against a Poisson mean | **Referee's reading confirmed.** Abstract (OpenAlex): forecasting the full distribution "is revealed to be inherently superior to forecasting their mean"; CSEP testing "amounts to assuming a Poisson distribution". The entry has no volume or pages; neither Crossref nor OpenAlex gives a volume; OpenAlex gives pages 1650–1659; Semantic Scholar links arXiv 1903.07079. | [doi](https://doi.org/10.1785/0220180374) |
| 10 uncited seismology keys | In `references.bib`, not cited | **Confirmed.** None of `Helmstetter_2006`, `Hainzl_2016`, `Mizrahi_2021`, `Woessner_2005`, `Omi_2013`, `Savran_2020`, `Mizrahi_2024`, `Brehmer_2024`, `Stockman_2023`, `Schneider_2024` appears as a citation in `manuscript.md`. | search of `manuscript.md` |

Rows of 4.1 where the referee questions no bibliographic detail (`Michael_2020`,
`Hardebeck_2024`, `Reasenberg_1989`, `Reasenberg_1994`, `Utsu_1995`, `Ogata_1988`,
`Garcia_2012`, `DeVries_2018`, `Mignan_2019`, `Zechar_2010`, `Savran_2022`, `Rhoades_2011`,
`Serafini_2022`, `Brehmer_2023`, `Schorlemmer_2007`, `Schorlemmer_2018`, `Jordan_2011`) were
not rechecked.

## Referee 2, section 4.2: related work a seismologist will expect

| Work as the referee named it | In bib | Verdict | Confirmed details | Source |
|---|---|---|---|---|
| Jones (1985), Foreshocks and time-dependent earthquake hazard assessment in southern California, BSSA 75(6), 1669–1679, doi:10.1785/BSSA0750061669 | no | **differ (DOI)** | Jones, Lucile M.; BSSA 75(6), 1669–1679, December 1985 (repository record). The DOI the referee gives does not resolve (doi.org answers 404) and Crossref has no record for it or for the title. Abstract read: an earthquake "will be followed by an earthquake of larger magnitude within 5 days and 10 km" with probability "6 ± 0.5 per cent", as the referee says. | [CaltechAUTHORS](https://authors.library.caltech.edu/49195/) |
| Felzer, Abercrombie, Ekström (2004), A common origin for aftershocks, foreshocks, and multiplets, BSSA 94(1), 88–98 | no | verified | BSSA 94(1), 88–98, 2004. Crossref lists only Felzer, K. R.; Semantic Scholar lists K. Felzer, R. Abercrombie, G. Ekström. Title only. | [doi](https://doi.org/10.1785/0120030069) |
| Shcherbakov and Turcotte (2004), A modified form of Båth's law, BSSA 94(5), 1968–1975 | no | verified | BSSA 94(5), 1968–1975, 2004; DOI 10.1785/012003162 (the referee had none). Crossref lists only Shcherbakov, R.; Semantic Scholar lists R. Shcherbakov, D. Turcotte. Title only. | [doi](https://doi.org/10.1785/012003162) |
| Båth (1965), Lateral inhomogeneities of the upper mantle, Tectonophysics 2, 483–514 | no | verified | Båth, Markus; Tectonophysics 2(6), 483–514, 1965. Title only: I did not see the statement of the law. | [doi](https://doi.org/10.1016/0040-1951(65)90003-x) |
| Gardner and Knopoff (1974), Is the sequence of earthquakes in Southern California, with aftershocks removed, Poissonian? BSSA | no | verified | Gardner, J. K.; Knopoff, L.; BSSA 64(5), 1363–1367, 1974. | [doi](https://doi.org/10.1785/bssa0640051363) |
| Zaliapin and Ben-Zion (2013), Earthquake clusters in southern California I, JGR Solid Earth 118, 2847–2864 | no | verified | JGR Solid Earth 118(6), 2847–2864, 2013. Abstract read: cluster detection "based on nearest-neighbor distances of events in space-time-energy domain". | [doi](https://doi.org/10.1002/jgrb.50179) |
| McGuire, Boettcher, Jordan (2005), Foreshock sequences and short-term earthquake predictability on East Pacific Rise transform faults, Nature 434, 457–461 | no | verified | Nature 434(7032), 457–461, 2005. Title only. | [doi](https://doi.org/10.1038/nature03377) |
| Dascher-Cousineau, Brodsky, Lay, Goebel (2020), What controls variations in aftershock productivity? JGR Solid Earth 125(2) | no | verified | JGR Solid Earth 125(2), e2019JB018111, 2020. Abstract read: "Earthquake depth, lithosphere age, and plate boundary type correspond well with earthquake productivity". | [doi](https://doi.org/10.1029/2019JB018111) |
| van der Elst and Page (2018), Nonparametric aftershock forecasts based on similar sequences in the past, SRL 89(1), 145–152 | no | verified | SRL 89(1), 145–152; online 2017, issue of January 2018. Title only. | [doi](https://doi.org/10.1785/0220170155) |
| Omi, Ogata, Shiomi, Enescu, Sawazaki, Aihara (2016), Automatic aftershock forecasting: A test using real-time seismicity data in Japan, BSSA | no | verified | BSSA 106(6), 2450–2458, 2016 (the referee had no volume or pages). Title only. | [doi](https://doi.org/10.1785/0120160100) |
| Lippiello, Petrillo, Godano, Tramelli, Papadimitriou, Karakostas (2019), Forecasting of the first hour aftershocks by means of the perceived magnitude, Nature Communications | no | verified | Nat. Commun. 10(1), article 2953, 2019. Abstract read: real-time forecasting is "very inefficient because of the incompleteness of available catalogs"; the method uses ground velocity in the first 30 minutes and is tested on nine M≥6 mainshocks in the Aegean area. | [doi](https://doi.org/10.1038/s41467-019-10763-3) |
| Gerstenberger, Wiemer, Jones, Reasenberg (2005), Real-time forecasts of tomorrow's earthquakes in California, Nature 435, 328–331 | no | verified | Nature 435(7040), 328–331, 2005; DOI 10.1038/nature03622. The volume and pages the referee gave from memory are right. Title only. | [doi](https://doi.org/10.1038/nature03622) |
| Bondár, Myers, Engdahl, Bergman (2004), Epicentre accuracy based on seismic network criteria, GJI 156(3), 483–496 | no | verified | GJI 156(3), 483–496, 2004. Title only: I did not see a figure for teleseismic location uncertainty. | [doi](https://doi.org/10.1111/j.1365-246X.2004.02070.x) |
| "Revising the Seismic Ground Truth Reference Event Identification Criteria", Seismica, article 1536 | no | verified | Gallacher, Garth, Harris, Bondár, McLaughlin, Storchak; Seismica 4(1), 2025; DOI 10.26443/seismica.v4i1.1536. Abstract read: it revises the criteria for well constrained locations; it gives no figure for teleseismic location uncertainty, so check the text before citing it for that point. | [doi](https://doi.org/10.26443/seismica.v4i1.1536) |
| Werner and Sornette (2008), Magnitude uncertainties impact seismic rate estimates, forecasts, and predictability experiments, JGR | no | verified | JGR Solid Earth 113(B8), 2008. Abstract read: studies "the impact of magnitude uncertainties on rate estimates in clustering models, on their forecasts and on their evaluation". | [doi](https://doi.org/10.1029/2007JB005427) |
| Bayona et al. (2026), Select earthquake forecasting models demonstrate consistency with prospective decadal observations in California, Nature Communications | no | verified | Nine authors as the referee lists; Nat. Commun. 17(1), article 9444, 2026. Abstract read: 27 models, 51,625 next-day forecasts for California, 2007–2018. | [doi](https://doi.org/10.1038/s41467-026-76243-7) |
| Li, Zhang, Sornette (2026), Design and implementation of a 25-yr pseudoprospective earthquake forecasting experiment in China (AoyuX), SRL | no | verified | Li, Jiawei; Zhang, Qingyuan; Sornette, Didier; SRL, online 2026, no volume yet. The title reads "a ∼25-Yr". Abstract read: three ways to handle out-of-range counts ("power law extrapolation, fixed minimum probability, and exclusion"); "power law extrapolation is both theoretically justified and empirically the most robust". | [doi](https://doi.org/10.1785/0220260090) |
| Zlydenko and others (2023), A neural encoder for earthquake rate forecasting, Scientific Reports | no | verified | Zlydenko, Elidan, Hassidim, Kukliansky, Matias, Meade, Molchanov, Nevo, Bar-Sinai; Sci. Rep. 13(1), article 12350, 2023. Abstract read: compared with ETAS, ">4% improvement in information gain per earthquake". The result the referee recalled as a gain is a gain. | [doi](https://doi.org/10.1038/s41598-023-38033-9) |
| Schneider and others, Evaluating the forecasting performance of U.S. Geological Survey aftershock forecasts, SSA meeting abstract | no | verified | Title "Evaluating the Forecasting Performance of U.S. Geological Survey Aftershock Forecasts"; Schneider, Barall, Hardebeck, Michael, Page, van der Elst (all USGS); SSA 2025 Annual Meeting, poster 136. The page showed the abstract; my fetch returned a summary, not the text: a prototype ETAS system with Bayesian updating, compared with observed counts, and first findings from simulated forecasts. Not peer reviewed. | [SSA abstract](https://seismosoc.secure-platform.com/a/gallery/rounds/43/details/12304) |
| Schneider and others, 2025 poster | no | **differ (title, basis)** | The poster's title is "User-Centered Evaluation of the Performance of U.S. Geological Survey Aftershock Forecasts", same six authors. Its headline supports the referee: "both forecast accuracy and precision improve if forecasts use model parmeters fit to the ongoing aftershocks" (spelling as printed). What the referee does not say: the results are labeled preliminary and come from simulated sequences (mainshocks of magnitude 6, 7 and 8, ten runs each), and the poster also says forecasts "tend to underpredict more using Bayesian vs. generic parameter estimates". No date is printed on the poster; 2025 is from the file name. Not peer reviewed. | [poster PDF](https://hazards.colorado.edu/uploads/poster_session/Schneider_2025NHWPoster.pdf) |
| USGS, Aftershock Forecast Scientific Background | no | verified | Page title "Aftershock Forecast Scientific Background". It describes generic, sequence-specific and Bayesian parameters of the Reasenberg and Jones model; by the fetch's reading it does not mention ETAS. No date seen. | [USGS page](https://earthquake.usgs.gov/data/oaf/background.php) |
| Ogata (1983), Estimation of the parameters in the modified Omori formula for aftershock frequencies by the maximum likelihood procedure, J. Phys. Earth 31, 115–124 | no | verified | Ogata, Yosihiko; J. Phys. Earth 31(2), 115–124, 1983. Also in the reference list of the USGS page above. | [doi](https://doi.org/10.4294/jpe1952.31.115) |
| Kagan (2004), Short-term properties of earthquake catalogs and models of earthquake source, BSSA 94, 1207–1228 | no | verified | Kagan, Y. Y.; BSSA 94(4), 1207–1228, 2004. Title only. | [doi](https://doi.org/10.1785/012003098) |
| Reasenberg (1999), Foreshock occurrence before large earthquakes, JGR 104, 4755–4768 | no | verified | Reasenberg, Paul A.; JGR Solid Earth 104(B3), 4755–4768, 1999. Title only. | [doi](https://doi.org/10.1029/1998JB900089) |
| Taroni and others (2018), Prospective CSEP evaluation of 1-day, 3-month, and 5-yr earthquake forecasts for Italy, SRL 89 | no | verified | Taroni, Marzocchi, Schorlemmer, Werner, Wiemer, Zechar, Heiniger, Euchner; SRL 89(4), 1251–1261, 2018. Title only. | [doi](https://doi.org/10.1785/0220180031) |
| Milner and others (2020), Operational earthquake forecasting during the 2019 Ridgecrest, California, earthquake sequence with the UCERF3-ETAS model, SRL 91 | no | verified | Milner, Field, Savran, Page, Jordan; SRL 91(3), 1567–1578, 2020. Title only. | [doi](https://doi.org/10.1785/0220190294) |
| U.S. Geological Survey, ANSS Comprehensive Earthquake Catalog (ComCat), doi:10.5066/F7MS3QZH | no | **differ (title)** | The DOI is right. DataCite: title "Advanced National Seismic System (ANSS) Comprehensive Catalog", creator and publisher U.S. Geological Survey, year 2017, type Collection. | [doi](https://doi.org/10.5066/F7MS3QZH) |

## Referee 3, section 4.1: missing or uncited papers

All arXiv authors and titles below are as the index record gives them.

| # | Work as the referee named it | In bib | Verdict | Confirmed details | Source |
|---|---|---|---|---|---|
| A1 | Rundle, Fox, Donnellan, Ludwig (2024), Nowcasting Earthquakes with QuakeGPT: Methods and First Results | no | verified | Authors and title match; 2024. Abstract read: a transformer for time series, trained on catalogs simulated with a stochastic model ("ERAS"). | [2406.09471](https://arxiv.org/abs/2406.09471) |
| A2 | Nanjo et al. (2026), Nowcasting earthquakes with QuakeGPT off Hokkaido and Tohoku, Japan | no | verified | Nanjo, Yazbeck, Baughman, Donet, Rundle; 2026. Abstract read: QuakeGPT trained on earthquakes simulated for the region. | [2611.40228](https://arxiv.org/abs/2611.40228) |
| A3 | Jafari, Fox, Rundle et al. (2024), Time Series Foundation Models and Deep Learning Architectures for Earthquake Temporal and Spatial Nowcasting | no | verified | Jafari, Fox, Rundle, Donnellan, Grant Ludwig; 2024. Abstract read: pretrained time-series foundation models and custom architectures, 14-day forecasts in Southern California. | [2408.11990](https://arxiv.org/abs/2408.11990) |
| A4 | Wang et al. (2025), SeisMoLLM | no | verified | Wang, Liu, Su, Wang, Fang, Zhou, Bai, Ouyang; 2025. Abstract read: fine-tunes a pretrained GPT-2 for five waveform tasks; no forecasting. | [2502.19960](https://arxiv.org/abs/2502.19960) |
| A5 | Liu et al. (2024), SeisLM: a Foundation Model for Seismic Waveforms | no | verified | Liu, Munchmeyer, Laurenti, Marone, de Hoop, Dokmanić; 2024. Abstract read: self-supervised on waveforms ("akin to BERT"); tasks are detection, phase picking, onset time and foreshock–aftershock classification; no forecasting. | [2410.15765](https://arxiv.org/abs/2410.15765) |
| A6 | Blanco, Liu, Mousavi (2026), Chatting with the Earth | no | verified | Authors and title match; 2026. Abstract read (the referee had the title only): a time-series language model on a LLaMa 3.2 backbone for classification, phase picking and magnitude; no forecasting. | [2612.08456](https://arxiv.org/abs/2612.08456) |
| A7 | Hill et al. (2026), TREMORS | no | verified | Hill, Alfaro-Diaz, MacCarthy, Kintner, Johnson; 2026. Abstract read: an agent that retrieves seismic data; no forecasting. | [2609.01777](https://arxiv.org/abs/2609.01777) |
| A7 | Vemula et al. (2026), An Agentic Interface for End-to-End Probabilistic Seismic Hazard and Risk Analysis, doi 10.1038/s44304-026-00262-z | no | **differ (title)** | At the DOI the title is "An LLM-agent interface for end-to-end probabilistic seismic hazard and risk analysis"; Vemula, Jehel, Cotton, Gatti; npj Natural Hazards 3(1), article 107, 2026. The referee's title is that of the preprint, arXiv 2607.16249, which carries the same DOI. Preprint abstract read: an agent around the OpenQuake engine; no forecasting. | [doi](https://doi.org/10.1038/s44304-026-00262-z) |
| A8 | Dascher-Cousineau, Shchur, Brodsky, Günnemann (2023), Using Deep Learning for Flexible and Scalable Earthquake Forecasting, GRL 50(17) | no | verified | GRL 50(17), e2023GL103909, 2023. Abstract read: RECAST shows "improved fit and forecast accuracy compared to our benchmark when the training set is sufficiently long (>10^4 events)" on Southern California catalogs; the benchmark is a temporal ETAS model. | [doi](https://doi.org/10.1029/2023GL103909) |
| A9 | Zlydenko et al. (2023), A neural encoder for earthquake rate forecasting, Sci. Rep. | no | verified | As in referee 2's table. | [doi](https://doi.org/10.1038/s41598-023-38033-9) |
| A10 | Igilik (2026), Evaluating Neural Probabilistic Forecasts of Sparse Earthquake Counts | no | verified | Igilik, Alim; 2026 (v2). Abstract read: the network's remaining gain "comes from one cell-week out of the 4420 scored"; traps listed include "a single seed" and "too few bootstrap resamples". The record says v2 withdraws the main claims of v1. | [2605.21437](https://arxiv.org/abs/2605.21437) |
| A11 | Selberg (2026), QuakeZero, EarthArXiv, doi 10.31223/x51n7x | no | verified | Selberg, Kristoffer; EarthArXiv preprint, 2026 (Crossref type posted-content). Abstract read: "249 sequences in eight regions". | [doi](https://doi.org/10.31223/x51n7x) |
| A12 | `Stockman_2023`, `Schneider_2024` | yes: `Stockman_2023`, `Schneider_2024` | verified | Both entries match Crossref; neither key is cited in the manuscript. `Stockman_2023` abstract read: the neural model and ETAS "perform similarly" above M3, and the neural model does better at a lower input threshold and on synthetic data with missing events. | [Stockman](https://doi.org/10.1029/2023ef003777); [Schneider](https://doi.org/10.1785/0320240008) |
| B1 | `Paleka_2025` | yes: `Paleka_2025` | verified | Entry matches arXiv 2506.00723. Not cited in the manuscript. | [2506.00723](https://arxiv.org/abs/2506.00723) |
| B2 | `Halawi_2024`, `Schoenegger_2024` | yes: `Halawi_2024`, `Schoenegger_2024` | verified | Entries match arXiv 2402.18563 and Crossref (Science Advances 10(45), eadp1528). Not cited in the manuscript. | [2402.18563](https://arxiv.org/abs/2402.18563); [doi](https://doi.org/10.1126/sciadv.adp1528) |
| B3 | Li et al. (2026), Simulated Ignorance Fails | no | verified | Li, Wang, El Lahib, Xia, Pi; 2026. Abstract read: "prompts cannot reliably 'rewind' model knowledge"; cutoff instructions leave a 52% gap. | [2601.13717](https://arxiv.org/abs/2601.13717) |
| B4 | Zhang, Chen, Stadie (2026), All Leaks Count, Some Count More | no | verified | Authors and title match; 2026. Abstract read (the referee had the title only): a claim-level measure of leaked knowledge and a method to mitigate it. Shares two authors with `Zhang_2026`. | [2602.17234](https://arxiv.org/abs/2602.17234) |
| B5 | Pęzik et al. (2025), LLMLagBench | no | verified | Seven authors, first author spelled "Pezik" in the record; 2025. Abstract read: identifies "the earliest probable temporal boundaries" of training data, for models "with both explicitly declared and undeclared training cutoffs". | [2511.12116](https://arxiv.org/abs/2511.12116) |
| B6 | Bhaskara, Gupta, Yeon (2026), Approximate Recall, Approximate Forecasts | no | verified | Authors and title match; 2026. Abstract read: higher recall fidelity "predicts lower forecasting error on resolved markets". | [2611.10891](https://arxiv.org/abs/2611.10891) |
| B7 | Gao et al. (2025), Can Prompts Rewind Time for LLMs? | no | **differ (finding)** | Gao, Zhang, Du, Mahindre, Somayajula, Xie; 2025; comment "Published at EMNLP 2025". This is not the Gao of `Gao_2025`. Abstract read: not "the same point as B3" without qualification. Prompted cutoffs "show effectiveness when directly queried" but "struggle to induce forgetting when the forgotten content is not directly asked but causally related". | [2510.02340](https://arxiv.org/abs/2510.02340) |
| B8 | Dai, Teehan, Ren (2024), Are LLMs Prescient? | no | verified | Authors and title match; 2024; comment "ICML 2025". Abstract read: a benchmark built from daily news, continuously updated. | [2411.08324](https://arxiv.org/abs/2411.08324) |
| B8 | Yang et al. (2025), LLM-as-a-Prophet | no | verified | Yang, Mahns, Li, Gu, Wu, Xu; 2025. Abstract read: a benchmark that "continuously collects live forecasting tasks". | [2510.17638](https://arxiv.org/abs/2510.17638) |
| B9 | Schoenegger, Park (2023), Large Language Model Prediction Capabilities | no | verified | Authors and title match; 2023. Abstract read: GPT-4 entered in a three-month Metaculus tournament; its forecasts were "significantly less accurate than the median human-crowd forecasts". | [2310.13014](https://arxiv.org/abs/2310.13014) |
| B10 | Paleka et al. (2024), Consistency Checks for Language Model Forecasters | no | verified | Paleka, Sudhir, Alvarez, Bhat, Shen, Wang, Tramèr; 2024. Abstract read: consistency of forecasts on logically related questions, which correlates with later Brier scores. | [2412.18544](https://arxiv.org/abs/2412.18544) |
| B11 | Qin, Andriushchenko (2026), QuantSightBench | no | verified | Authors and title match; 2026. Abstract read: none of 11 models reaches the 90% coverage target. | [2604.15859](https://arxiv.org/abs/2604.15859) |
| B12 | Ma et al. (2026), OracleProto | no | verified | Full title "OracleProto: A Reproducible Framework for Benchmarking LLM Forecasting via Knowledge Cutoffs and Temporal Masking"; Ma, Ruan, Huang, Tan, Yang, Zhou; 2026. | [2605.03762](https://arxiv.org/abs/2605.03762) |
| B12 | Ye et al. (2026), Hindcast | no | verified | Ye, Dineen, Zhu, Lu, Song, Zhou; 2026. Abstract read: replays resolved prediction markets with information limited to a past date. | [2607.14051](https://arxiv.org/abs/2607.14051) |
| C1 | `Gruver_2023`, `Requeima_2024` | yes: `Gruver_2023`, `Requeima_2024` | verified | Entries match arXiv 2310.07820 (comment "NeurIPS 2023") and 2405.12856 (journal reference NeurIPS 2024). Not cited in the manuscript. | [2310.07820](https://arxiv.org/abs/2310.07820); [2405.12856](https://arxiv.org/abs/2405.12856) |
| C2 | Tan et al. (2024), Are Language Models Actually Useful for Time Series Forecasting? | no | verified | Tan, Merrill, Gupta, Althoff, Hartvigsen; 2024; comment "Accepted to NeurIPS 2024 (Spotlight)". Abstract read: removing the LLM part of three LLM-based forecasting methods "does not degrade forecasting performance". These are methods built around a language model, not prompted models. | [2406.16964](https://arxiv.org/abs/2406.16964) |
| C3 | Park et al. (2025), Revisiting LLMs as Zero-Shot Time-Series Forecasters | no | verified | Park, Lee, Lee, Gwak, Choo; 2025; comment ACL 2025 short paper. Abstract read: zero-shot forecasters are sensitive to noise and underperform "even simple domain-specific models". | [2506.00457](https://arxiv.org/abs/2506.00457) |
| C4 | Du et al. (2025), Advancing real-time infectious disease forecasting using large language models, Nat. Comput. Sci. | no | **differ (finding)** | Du, Zhao, Zhao, Xu, Lin, Chen, Gardner, Yang; Nat. Comput. Sci. 5(6), 467–480, 2025. Abstract read (PubMed): the model, PandemicLLM, is "trained to utilize" policy text, genomic surveillance and time series, which agrees with the referee's recollection that it is not a model used as served (the abstract says "trained", not "fine-tuned"). It reports "performance benefits over existing models"; it does not say the comparison is with operational forecasts. | [doi](https://doi.org/10.1038/s43588-025-00798-6); [PubMed](https://pubmed.ncbi.nlm.nih.gov/40481184/) |
| C5 | Tian et al. (2023), Just Ask for Calibration | no | verified | Tian, Mitchell, Zhou, Sharma, Rafailov, Yao, Finn, Manning; 2023; comment "EMNLP 2023 Camera Ready". Abstract read: stated confidences "are typically better-calibrated than the model's conditional probabilities"; it compares methods of extracting confidence. | [2305.14975](https://arxiv.org/abs/2305.14975) |
| C6 | Kim, Kang (2026), Same Answer, Different Confidence | no | **differ (finding)** | Authors and title match; 2026 (v4). Abstract read: the study holds each answer and its stated confidence fixed and varies how the scores are measured; the large shift is in confidence read from token probabilities. It supports the referee's sentence only through one clause: "stated confidence depends on how a supplied answer is written". | [2605.27752](https://arxiv.org/abs/2605.27752) |
| C7 | Zhu, Griffiths (2024), Incoherent Probability Judgments in Large Language Models | no | verified | Authors and title match; 2024; journal reference "CogSci 2024". Abstract read: judgments "are often incoherent". | [2401.16646](https://arxiv.org/abs/2401.16646) |
| C8 | Selby et al. (2025), Had enough of experts? Stat | no | verified | Selby, Iwashita, Spriestersbach, Saad, Bappert, Warrier, Mukherjee, Kise, Vollmer; Stat 14(2), e70054, 2025. Abstract read: elicits prior distributions from language models. | [doi](https://doi.org/10.1002/sta4.70054) |
| C8 | Capstick et al. (2024), AutoElicit | no | verified | Full title "AutoElicit: Using Large Language Models for Expert Prior Elicitation in Predictive Modelling"; Capstick, Krishnan, Barnaghi; 2024. | [2411.17284](https://arxiv.org/abs/2411.17284) |
| C8 | Hobor et al. (2026), Bayesian Elicitation with LLMs | no | verified | Hobor, Brcic, Kovac, Poje; 2026. Abstract read: "increasing reasoning effort provides no consistent benefit"; 95% intervals contain the truth 9–44% of the time. | [2604.01896](https://arxiv.org/abs/2604.01896) |
| D1 | Thomas, Gligorić, Shah (2026), Mitigating LLM-based p-Hacking by Preregistering for the Next LLM | no | verified | Authors and title match; 2026. Abstract read: run the confirmatory analysis "on the first eligible model released afterward". | [2606.27687](https://arxiv.org/abs/2606.27687) |
| D2 | Zhu, Zhang (2026), Clean Engineering, Unstable Measurement | no | verified | Authors and title match (first author "Haoyaun Zhu" in the record); 2026. Not the Zhu of `Zhu_2026`. Abstract read: two preregistered campaigns; "byte-identical next-day replays agreed at 0.78 against a required 0.99". | [2609.04198](https://arxiv.org/abs/2609.04198) |
| D3 | Vaccaro (2026), Preregistration for Experiments with AI Agents | no | **differ (subject)** | Vaccaro, Michelle; 2026; comment says accepted at ICML 2026 as a position paper. Abstract read (the referee had the title only): it is about experiments in which AI agents are the subjects, as stand-ins for people or studied in their own right. It is not about agents helping to do the research, which is how the referee places it (Section 2.11). | [2606.11217](https://arxiv.org/abs/2606.11217) |
| D4 | Hofman et al. (2023), Pre-registration for Predictive Modeling | no | verified | Hofman, Chatzimparmpas, Sharma, Watts, Hullman; 2023. | [2311.18807](https://arxiv.org/abs/2311.18807) |
| D4 | van Miltenburg, van der Lee, Krahmer (2021), Preregistering NLP Research | no | verified | Authors and title match; 2021; comment "Accepted at NAACL2021". | [2103.06944](https://arxiv.org/abs/2103.06944) |
| E1 | Chen, Zaharia, Zou (2023), How is ChatGPT's behavior changing over time? | no | verified | Authors and title match; 2023. Abstract read: "the behavior of the 'same' LLM service can change substantially in a relatively short amount of time". | [2307.09009](https://arxiv.org/abs/2307.09009) |
| E2 | Pozzobon et al. (2023), On the Challenges of Using Black-Box APIs for Toxicity Evaluation in Research | no | verified | Pozzobon, Ermis, Lewis, Hooker; 2023. Abstract read: a retrained scoring service changed published rankings. It is about a service that changes, not one that ends. | [2304.12397](https://arxiv.org/abs/2304.12397) |
| E2 | La Malfa et al. (2023), Language Models as a Service | no | verified | La Malfa, Petrov, Frieder, Weinhuber, Burnell, Nazar, Cohn, Shadbolt, Wooldridge; 2023. | [2309.16573](https://arxiv.org/abs/2309.16573) |
| E3 | Dong et al. (2026), Critical Model Lifecycle Dependency for Scientific Progress | no | verified | Dong, Locatelli, Almeida, Cha; 2026; comment "Accepted at EACL 2027 Main Conference". Abstract read (the referee had the title only): among papers using closed models, 71.6% use a version since deprecated and a third use one already shut down. | [2611.37612](https://arxiv.org/abs/2611.37612) |
| E3 | Queen, Zou (2026), The Shelf Life of LLM Findings | no | verified | Authors and title match; 2026. Abstract read: of 50 findings re-tested on later models, 22 no longer hold and 17 have weakened. | [2612.14811](https://arxiv.org/abs/2612.14811) |
| E4 | Chauvin, Le Merrer, Taïani (2025), Log Probability Tracking of LLM APIs | no | **differ (authors)** | Four authors: Chauvin, Le Merrer, Taiani, Tredan (spelled so in the record); 2025; comment "ICLR 2026". Abstract read: a test on token log probabilities that detects small model changes. | [2512.03816](https://arxiv.org/abs/2512.03816) |
| E5 | Palmer, Smith, Spirling, Using proprietary language models in academic research requires explicit justification, Nat. Comput. Sci. | no | verified | Palmer, Alexis; Smith, Noah A.; Spirling, Arthur; Nat. Comput. Sci. 4(1), 2–3; online in December 2023. Title only. | [doi](https://doi.org/10.1038/s43588-023-00585-1) |
| E5 | Ollion et al., The dangers of using proprietary LLMs for research, Nat. Mach. Intell. | no | verified | Ollion, Shen, Macanovic, Chatelain; Nat. Mach. Intell. 6(1), 4–5, 2024. Title only. | [doi](https://doi.org/10.1038/s42256-023-00783-6) |
| E5 | Rogers, Closed AI models make bad baselines | no | verified | Anna Rogers; a blog post on the site Hacking Semantics, dated April 3, 2023 (shown as the "Updated" date). It is not a journal article and has no DOI. Its rule: "That which is not open and reasonably reproducible cannot be considered a requisite baseline." | [blog post](https://hackingsemantics.xyz/2023/closed-baselines/) |
| E6 | Miller, Adding Error Bars to Evals, arXiv 2411.00640 | no | verified | Miller, Evan; 2024; the identifier the referee gave from memory is right. Abstract read: formulas for analyzing evaluation data and comparing two models; the abstract does not name clustered standard errors. | [2411.00640](https://arxiv.org/abs/2411.00640) |
| F1 | Sclar et al. (2023), Quantifying Language Models' Sensitivity to Spurious Features in Prompt Design | no | verified | Sclar, Choi, Tsvetkov, Suhr; 2023; comment "ICLR 2024 Camera Ready version". Abstract read: "performance differences of up to 76 accuracy points" from formatting. | [2310.11324](https://arxiv.org/abs/2310.11324) |
| F2 | Tam et al. (2024), Let Me Speak Freely? | no | verified | Tam, Wu, Tsai, Lin, Lee, Chen; 2024. Abstract read: "a significant decline in LLMs reasoning abilities under format restrictions". | [2408.02442](https://arxiv.org/abs/2408.02442) |
| F3 | Mizrahi et al., State of What Art? A Call for Multi-Prompt LLM Evaluation, TACL | no | verified | Mizrahi, Kaplan, Malkin, Dror, Shahaf, Stanovsky; TACL 12, 933–949, 2024; also arXiv 2401.00595. Not the Mizrahi of `Mizrahi_2021` and `Mizrahi_2024`. Abstract read: results from one prompt are brittle. | [doi](https://doi.org/10.1162/tacl_a_00681) |

## Items that differ or could not be verified, and what I tried

Not found: none. Every listed work exists.

Details differ:

1. **Jones (1985), referee 2.** The DOI `10.1785/BSSA0750061669` does not resolve: doi.org
   returns 404 in both letter cases, Crossref returns "Resource not found" for it, and two
   Crossref title searches (one restricted to BSSA, 1985) returned other papers. The paper
   itself is confirmed by its repository record, with volume, issue, pages and abstract. The
   BibTeX entry below carries the repository URL and no DOI.
2. **Schneider poster, referee 2.** Title differs from the meeting abstract; results are
   preliminary and from simulations; the year comes only from the file name. If concern 1 of
   referee 2 leans on this, quote the poster's own words and its basis.
3. **ComCat, referee 2.** The registered title is "Advanced National Seismic System (ANSS)
   Comprehensive Catalog".
4. **Vemula et al., referee 3 A7.** Journal title differs from the preprint title the referee
   gave. Cite the journal version.
5. **Gao et al., referee 3 B7.** The finding is narrower than "same point as B3". B3 alone
   supports the sentence at `manuscript.md:110-111`.
6. **Du et al., referee 3 C4.** The abstract does not say the comparison is with operational
   forecasts, so "compared with operational forecasts in real time" needs the full text.
7. **Kim and Kang, referee 3 C6.** Mostly about confidence read from token probabilities.
   For "the elicitation protocol changes the stated confidence", C5 is the closer source.
8. **Vaccaro, referee 3 D3.** About AI agents as experimental subjects.
9. **Chauvin et al., referee 3 E4.** Four authors, not three.

Questioned details in existing citations that stay unverified:

1. **`Page_2016`, magnitude range of the fit.** Read: Crossref record, OpenAlex abstract, one
   web search. Not stated in any of them.
2. **`Wells_1994`, the coefficients −2.44 and 0.59.** Read: Crossref record, OpenAlex abstract,
   one web search; fetched a scanned copy of the paper, which could not be rendered here.
3. **`van_der_Elst_2022`, "RJ first, ETAS from 11 January 2020".** Confirmed, but in the SSA
   2021 meeting abstract, not in the paper's abstract.

Small points on confirmed entries:

- Authors of Felzer et al. (2004) and Shcherbakov and Turcotte (2004) beyond the first come
  from Semantic Scholar, with initials only. Semantic Scholar gives 2002 as the year of the
  first; Crossref and OpenAlex give 2004.
- The index drops or mangles some diacritics. I decoded the ones it shows as TeX accents
  (Dokmanić, Kaczyński, Szymańska, Żarnecki, Timothée) and left the others as the record has
  them (Pezik, Munchmeyer, Brcic, Kovac, Gligoric, Taiani, Tredan, Francois). Check these
  eight against the arXiv pages before use.
- Publication years follow the Crossref record. van der Elst and Page appeared online in 2017
  in the issue of January 2018; Palmer et al. appeared online in December 2023 in volume 4(1).
- Seen in passing: Crossref gives the title of `Brehmer_2024` with a dash, "Enhancing the
  Statistical Evaluation of Earthquake Forecasts—An Application to Italy"; the entry has a
  colon.

## BibTeX for verified works not yet in references.bib

Style follows the existing file: `Surname_Year` keys, journal articles as `Family, Given`,
arXiv preprints as `@misc` with `Given Family`, `eprint` and the arXiv DOI. Choices that are
mine and need a look:

- Keys that would collide with an existing key or with each other carry a suffix, as
  `Newton_2026_supplementary` does: `Gao_2025_rewind`, `Zhang_2026_leaks`, `Zhu_2026_unstable`,
  `Mizrahi_2024_multiprompt`, `Li_2026_ignorance`, `Li_2026_AoyuX`, `Schneider_2025_SSA`,
  `Schneider_2025_poster`.
- `Dascher_Cousineau_*` uses an underscore for the hyphen; the file has no precedent.
- Braces around `{La Malfa}`, `{Le Merrer}` and `{El Lahib}` are my reading of the family name.
- Article numbers go in `pages`, as in `Bosse_2023`.
- Entries with no year (`USGS_OAF_background`) or a year taken from a file name
  (`Schneider_2025_poster`) say so in `note`.

```bibtex
% ---- Referee 2, section 4.2 ----

% source: https://authors.library.caltech.edu/49195/ (the referee's DOI does not resolve)
@article{Jones_1985,
  author = {Jones, Lucile M.},
  title = {Foreshocks and time-dependent earthquake hazard assessment in southern California},
  journal = {Bulletin of the Seismological Society of America},
  year = {1985},
  volume = {75},
  number = {6},
  pages = {1669--1679},
  url = {https://authors.library.caltech.edu/49195/},
}

% source: https://doi.org/10.1785/0120030069 (co-authors from Semantic Scholar)
@article{Felzer_2004,
  author = {Felzer, K. R. and Abercrombie, R. and Ekström, G.},
  title = {A Common Origin for Aftershocks, Foreshocks, and Multiplets},
  journal = {Bulletin of the Seismological Society of America},
  year = {2004},
  volume = {94},
  number = {1},
  pages = {88--98},
  doi = {10.1785/0120030069},
}

% source: https://doi.org/10.1785/012003162 (co-author from Semantic Scholar)
@article{Shcherbakov_2004,
  author = {Shcherbakov, R. and Turcotte, D.},
  title = {A Modified Form of Båth's Law},
  journal = {Bulletin of the Seismological Society of America},
  year = {2004},
  volume = {94},
  number = {5},
  pages = {1968--1975},
  doi = {10.1785/012003162},
}

% source: https://doi.org/10.1016/0040-1951(65)90003-x
@article{Bath_1965,
  author = {Båth, Markus},
  title = {Lateral inhomogeneities of the upper mantle},
  journal = {Tectonophysics},
  year = {1965},
  volume = {2},
  number = {6},
  pages = {483--514},
  doi = {10.1016/0040-1951(65)90003-x},
}

% source: https://doi.org/10.1785/bssa0640051363
@article{Gardner_1974,
  author = {Gardner, J. K. and Knopoff, L.},
  title = {Is the sequence of earthquakes in Southern California, with aftershocks removed, Poissonian?},
  journal = {Bulletin of the Seismological Society of America},
  year = {1974},
  volume = {64},
  number = {5},
  pages = {1363--1367},
  doi = {10.1785/bssa0640051363},
}

% source: https://doi.org/10.1002/jgrb.50179
@article{Zaliapin_2013,
  author = {Zaliapin, Ilya and Ben-Zion, Yehuda},
  title = {Earthquake clusters in southern California I: Identification and stability},
  journal = {Journal of Geophysical Research: Solid Earth},
  year = {2013},
  volume = {118},
  number = {6},
  pages = {2847--2864},
  doi = {10.1002/jgrb.50179},
}

% source: https://doi.org/10.1038/nature03377
@article{McGuire_2005,
  author = {McGuire, Jeffrey J. and Boettcher, Margaret S. and Jordan, Thomas H.},
  title = {Foreshock sequences and short-term earthquake predictability on East Pacific Rise transform faults},
  journal = {Nature},
  year = {2005},
  volume = {434},
  number = {7032},
  pages = {457--461},
  doi = {10.1038/nature03377},
}

% source: https://doi.org/10.1029/2019jb018111
@article{Dascher_Cousineau_2020,
  author = {Dascher-Cousineau, Kelian and Brodsky, Emily E. and Lay, Thorne and Goebel, Thomas H. W.},
  title = {What Controls Variations in Aftershock Productivity?},
  journal = {Journal of Geophysical Research: Solid Earth},
  year = {2020},
  volume = {125},
  number = {2},
  pages = {e2019JB018111},
  doi = {10.1029/2019jb018111},
}

% source: https://doi.org/10.1785/0220170155 (online 2017, issue of January 2018)
@article{van_der_Elst_2018,
  author = {{van der Elst}, Nicholas J. and Page, Morgan T.},
  title = {Nonparametric Aftershock Forecasts Based on Similar Sequences in the Past},
  journal = {Seismological Research Letters},
  year = {2018},
  volume = {89},
  number = {1},
  pages = {145--152},
  doi = {10.1785/0220170155},
}

% source: https://doi.org/10.1785/0120160100
@article{Omi_2016,
  author = {Omi, Takahiro and Ogata, Yosihiko and Shiomi, Katsuhiko and Enescu, Bogdan and Sawazaki, Kaoru and Aihara, Kazuyuki},
  title = {Automatic Aftershock Forecasting: A Test Using Real-Time Seismicity Data in Japan},
  journal = {Bulletin of the Seismological Society of America},
  year = {2016},
  volume = {106},
  number = {6},
  pages = {2450--2458},
  doi = {10.1785/0120160100},
}

% source: https://doi.org/10.1038/s41467-019-10763-3
@article{Lippiello_2019,
  author = {Lippiello, E. and Petrillo, G. and Godano, C. and Tramelli, A. and Papadimitriou, E. and Karakostas, V.},
  title = {Forecasting of the first hour aftershocks by means of the perceived magnitude},
  journal = {Nature Communications},
  year = {2019},
  volume = {10},
  number = {1},
  pages = {2953},
  doi = {10.1038/s41467-019-10763-3},
}

% source: https://doi.org/10.1038/nature03622
@article{Gerstenberger_2005,
  author = {Gerstenberger, Matthew C. and Wiemer, Stefan and Jones, Lucile M. and Reasenberg, Paul A.},
  title = {Real-time forecasts of tomorrow's earthquakes in California},
  journal = {Nature},
  year = {2005},
  volume = {435},
  number = {7040},
  pages = {328--331},
  doi = {10.1038/nature03622},
}

% source: https://doi.org/10.1111/j.1365-246x.2004.02070.x
@article{Bondar_2004,
  author = {Bondár, István and Myers, Stephen C. and Engdahl, E. Robert and Bergman, Eric A.},
  title = {Epicentre accuracy based on seismic network criteria},
  journal = {Geophysical Journal International},
  year = {2004},
  volume = {156},
  number = {3},
  pages = {483--496},
  doi = {10.1111/j.1365-246x.2004.02070.x},
}

% source: https://doi.org/10.26443/seismica.v4i1.1536
@article{Gallacher_2025,
  author = {Gallacher, Ryan and Garth, Tom and Harris, James and Bondár, István and McLaughlin, Keith and Storchak, Dmitry A.},
  title = {Revising the Seismic Ground Truth Reference Event Identification Criteria},
  journal = {Seismica},
  year = {2025},
  volume = {4},
  number = {1},
  doi = {10.26443/seismica.v4i1.1536},
}

% source: https://doi.org/10.1029/2007jb005427
@article{Werner_2008,
  author = {Werner, Maximilian J. and Sornette, Didier},
  title = {Magnitude uncertainties impact seismic rate estimates, forecasts, and predictability experiments},
  journal = {Journal of Geophysical Research: Solid Earth},
  year = {2008},
  volume = {113},
  number = {B8},
  doi = {10.1029/2007jb005427},
}

% source: https://doi.org/10.1038/s41467-026-76243-7
@article{Bayona_2026,
  author = {Bayona, José A. and Serafini, Francesco and Silva, Fábio and Iturrieta, Pablo and Savran, William H. and Herrmann, Marcus and Marzocchi, Warner and Maechling, Philip J. and Werner, Maximilian J.},
  title = {Select earthquake forecasting models demonstrate consistency with prospective decadal observations in California},
  journal = {Nature Communications},
  year = {2026},
  volume = {17},
  number = {1},
  pages = {9444},
  doi = {10.1038/s41467-026-76243-7},
}

% source: https://doi.org/10.1785/0220260090 (online, no volume or pages yet)
@article{Li_2026_AoyuX,
  author = {Li, Jiawei and Zhang, Qingyuan and Sornette, Didier},
  title = {Design and Implementation of a {$\sim$}25-Yr Pseudoprospective Earthquake Forecasting Experiment in China (AoyuX)},
  journal = {Seismological Research Letters},
  year = {2026},
  doi = {10.1785/0220260090},
}

% source: https://doi.org/10.1038/s41598-023-38033-9
@article{Zlydenko_2023,
  author = {Zlydenko, Oleg and Elidan, Gal and Hassidim, Avinatan and Kukliansky, Doron and Matias, Yossi and Meade, Brendan and Molchanov, Alexandra and Nevo, Sella and Bar-Sinai, Yohai},
  title = {A neural encoder for earthquake rate forecasting},
  journal = {Scientific Reports},
  year = {2023},
  volume = {13},
  number = {1},
  pages = {12350},
  doi = {10.1038/s41598-023-38033-9},
}

% source: https://seismosoc.secure-platform.com/a/gallery/rounds/43/details/12304
@misc{Schneider_2025_SSA,
  author = {Schneider, Max and Barall, Michael and Hardebeck, Jeanne and Michael, Andrew and Page, Morgan and {van der Elst}, Nicholas},
  title = {Evaluating the Forecasting Performance of {U.S.} Geological Survey Aftershock Forecasts},
  note = {Poster 136, Seismological Society of America 2025 Annual Meeting; meeting abstract, not peer reviewed},
  year = {2025},
  url = {https://seismosoc.secure-platform.com/a/gallery/rounds/43/details/12304},
}

% source: https://hazards.colorado.edu/uploads/poster_session/Schneider_2025NHWPoster.pdf
@misc{Schneider_2025_poster,
  author = {Schneider, Max and Barall, Michael and Hardebeck, Jeanne and Michael, Andrew and Page, Morgan and {van der Elst}, Nicholas},
  title = {User-Centered Evaluation of the Performance of {U.S.} Geological Survey Aftershock Forecasts},
  note = {Poster, not peer reviewed; no date is printed on it, the year is from the file name},
  year = {2025},
  url = {https://hazards.colorado.edu/uploads/poster_session/Schneider_2025NHWPoster.pdf},
}

% source: https://earthquake.usgs.gov/data/oaf/background.php
@misc{USGS_OAF_background,
  author = {{U.S. Geological Survey}},
  title = {Aftershock Forecast Scientific Background},
  note = {Web page; no date seen on the page},
  url = {https://earthquake.usgs.gov/data/oaf/background.php},
}

% source: https://doi.org/10.4294/jpe1952.31.115
@article{Ogata_1983,
  author = {Ogata, Yosihiko},
  title = {Estimation of the parameters in the modified Omori formula for aftershock frequencies by the maximum likelihood procedure},
  journal = {Journal of Physics of the Earth},
  year = {1983},
  volume = {31},
  number = {2},
  pages = {115--124},
  doi = {10.4294/jpe1952.31.115},
}

% source: https://doi.org/10.1785/012003098
@article{Kagan_2004,
  author = {Kagan, Y. Y.},
  title = {Short-Term Properties of Earthquake Catalogs and Models of Earthquake Source},
  journal = {Bulletin of the Seismological Society of America},
  year = {2004},
  volume = {94},
  number = {4},
  pages = {1207--1228},
  doi = {10.1785/012003098},
}

% source: https://doi.org/10.1029/1998jb900089
@article{Reasenberg_1999,
  author = {Reasenberg, Paul A.},
  title = {Foreshock occurrence before large earthquakes},
  journal = {Journal of Geophysical Research: Solid Earth},
  year = {1999},
  volume = {104},
  number = {B3},
  pages = {4755--4768},
  doi = {10.1029/1998jb900089},
}

% source: https://doi.org/10.1785/0220180031
@article{Taroni_2018,
  author = {Taroni, M. and Marzocchi, W. and Schorlemmer, D. and Werner, M. J. and Wiemer, S. and Zechar, J. D. and Heiniger, L. and Euchner, F.},
  title = {Prospective CSEP Evaluation of 1-Day, 3-Month, and 5-Yr Earthquake Forecasts for Italy},
  journal = {Seismological Research Letters},
  year = {2018},
  volume = {89},
  number = {4},
  pages = {1251--1261},
  doi = {10.1785/0220180031},
}

% source: https://doi.org/10.1785/0220190294
@article{Milner_2020,
  author = {Milner, Kevin R. and Field, Edward H. and Savran, William H. and Page, Morgan T. and Jordan, Thomas H.},
  title = {Operational Earthquake Forecasting during the 2019 Ridgecrest, California, Earthquake Sequence with the UCERF3-ETAS Model},
  journal = {Seismological Research Letters},
  year = {2020},
  volume = {91},
  number = {3},
  pages = {1567--1578},
  doi = {10.1785/0220190294},
}

% source: https://doi.org/10.5066/F7MS3QZH (DataCite record)
@misc{USGS_2017,
  author = {{U.S. Geological Survey}},
  title = {Advanced National Seismic System ({ANSS}) Comprehensive Catalog},
  publisher = {U.S. Geological Survey},
  year = {2017},
  doi = {10.5066/F7MS3QZH},
  url = {http://earthquake.usgs.gov/earthquakes/search/},
}

% ---- Referee 3, section 4.1 ----

% source: https://arxiv.org/abs/2406.09471
@misc{Rundle_2024,
  author = {John B. Rundle and Geoffrey Fox and Andrea Donnellan and Lisa Grant Ludwig},
  title = {Nowcasting Earthquakes with QuakeGPT: Methods and First Results},
  year = {2024},
  eprint = {2406.09471},
  archiveprefix = {arXiv},
  doi = {10.48550/arXiv.2406.09471},
}

% source: https://arxiv.org/abs/2611.40228
@misc{Nanjo_2026,
  author = {K. Z. Nanjo and J. Yazbeck and I. T. Baughman and J. Donet and J. B. Rundle},
  title = {Nowcasting earthquakes with QuakeGPT off Hokkaido and Tohoku, Japan},
  year = {2026},
  eprint = {2611.40228},
  archiveprefix = {arXiv},
  doi = {10.48550/arXiv.2611.40228},
}

% source: https://arxiv.org/abs/2408.11990
@misc{Jafari_2024,
  author = {Alireza Jafari and Geoffrey Fox and John B. Rundle and Andrea Donnellan and Lisa Grant Ludwig},
  title = {Time Series Foundation Models and Deep Learning Architectures for Earthquake Temporal and Spatial Nowcasting},
  year = {2024},
  eprint = {2408.11990},
  archiveprefix = {arXiv},
  doi = {10.48550/arXiv.2408.11990},
}

% source: https://arxiv.org/abs/2502.19960
@misc{Wang_2025,
  author = {Xinghao Wang and Feng Liu and Rui Su and Zhihui Wang and Lihua Fang and Lianqing Zhou and Lei Bai and Wanli Ouyang},
  title = {SeisMoLLM: Advancing Seismic Monitoring via Cross-modal Transfer with Pre-trained Large Language Model},
  year = {2025},
  eprint = {2502.19960},
  archiveprefix = {arXiv},
  doi = {10.48550/arXiv.2502.19960},
}

% source: https://arxiv.org/abs/2410.15765 (second author as the index spells it)
@misc{Liu_2024,
  author = {Tianlin Liu and Jannes Munchmeyer and Laura Laurenti and Chris Marone and Maarten V. de Hoop and Ivan Dokmanić},
  title = {SeisLM: a Foundation Model for Seismic Waveforms},
  year = {2024},
  eprint = {2410.15765},
  archiveprefix = {arXiv},
  doi = {10.48550/arXiv.2410.15765},
}

% source: https://arxiv.org/abs/2612.08456
@misc{Blanco_2026,
  author = {Salvador E. Blanco and Jingxiao Liu and S. Mostafa Mousavi},
  title = {Chatting with the Earth: Seismic Data Processing via Multimodal Time-Series Language Models},
  year = {2026},
  eprint = {2612.08456},
  archiveprefix = {arXiv},
  doi = {10.48550/arXiv.2612.08456},
}

% source: https://arxiv.org/abs/2609.01777
@misc{Hill_2026,
  author = {Ryley G. Hill and Richard Alfaro-Diaz and Jonathan MacCarthy and Jonas A. Kintner and Christopher W. Johnson},
  title = {TREMORS: An Agentic Assistant for Multi-Datacenter Seismic Data Acquisition},
  year = {2026},
  eprint = {2609.01777},
  archiveprefix = {arXiv},
  doi = {10.48550/arXiv.2609.01777},
}

% source: https://doi.org/10.1038/s44304-026-00262-z (preprint: arXiv 2607.16249, other title)
@article{Vemula_2026,
  author = {Vemula, Sreenath and Jehel, Pierre and Cotton, Fabrice and Gatti, Filippo},
  title = {An LLM-agent interface for end-to-end probabilistic seismic hazard and risk analysis},
  journal = {npj Natural Hazards},
  year = {2026},
  volume = {3},
  number = {1},
  pages = {107},
  doi = {10.1038/s44304-026-00262-z},
}

% source: https://doi.org/10.1029/2023gl103909
@article{Dascher_Cousineau_2023,
  author = {Dascher-Cousineau, Kelian and Shchur, Oleksandr and Brodsky, Emily E. and Günnemann, Stephan},
  title = {Using Deep Learning for Flexible and Scalable Earthquake Forecasting},
  journal = {Geophysical Research Letters},
  year = {2023},
  volume = {50},
  number = {17},
  pages = {e2023GL103909},
  doi = {10.1029/2023gl103909},
}

% source: https://arxiv.org/abs/2605.21437
@misc{Igilik_2026,
  author = {Alim Igilik},
  title = {Evaluating Neural Probabilistic Forecasts of Sparse Earthquake Counts: What Survives a Careful Evaluation},
  year = {2026},
  eprint = {2605.21437},
  archiveprefix = {arXiv},
  doi = {10.48550/arXiv.2605.21437},
}

% source: https://doi.org/10.31223/x51n7x
@misc{Selberg_2026,
  author = {Kristoffer Selberg},
  title = {QuakeZero: Fast Global Aftershock Forecasting via Amortized Bayesian ETAS},
  publisher = {EarthArXiv},
  year = {2026},
  doi = {10.31223/x51n7x},
}

% source: https://arxiv.org/abs/2601.13717
@misc{Li_2026_ignorance,
  author = {Zehan Li and Yuxuan Wang and Ali {El Lahib} and Ying-Jieh Xia and Xinyu Pi},
  title = {Simulated Ignorance Fails: A Systematic Study of LLM Behaviors on Forecasting Problems Before Model Knowledge Cutoff},
  year = {2026},
  eprint = {2601.13717},
  archiveprefix = {arXiv},
  doi = {10.48550/arXiv.2601.13717},
}

% source: https://arxiv.org/abs/2602.17234
@misc{Zhang_2026_leaks,
  author = {Zeyu Zhang and Ryan Chen and Bradly C. Stadie},
  title = {All Leaks Count, Some Count More: Interpretable Temporal Contamination Detection and Mitigation in LLM Backtesting},
  year = {2026},
  eprint = {2602.17234},
  archiveprefix = {arXiv},
  doi = {10.48550/arXiv.2602.17234},
}

% source: https://arxiv.org/abs/2511.12116 (first author as the index spells it)
@misc{Pezik_2025,
  author = {Piotr Pezik and Konrad Kaczyński and Maria Szymańska and Filip Żarnecki and Zuzanna Deckert and Jakub Kwiatkowski and Wojciech Janowski},
  title = {LLMLagBench: Identifying Temporal Training Boundaries in Large Language Models},
  year = {2025},
  eprint = {2511.12116},
  archiveprefix = {arXiv},
  doi = {10.48550/arXiv.2511.12116},
}

% source: https://arxiv.org/abs/2611.10891
@misc{Bhaskara_2026,
  author = {Prashanth Bhaskara and Shubhaankar Gupta and Seojoon Yeon},
  title = {Approximate Recall, Approximate Forecasts: Recall as a Diagnostic for LLM Forecasting Errors},
  year = {2026},
  eprint = {2611.10891},
  archiveprefix = {arXiv},
  doi = {10.48550/arXiv.2611.10891},
}

% source: https://arxiv.org/abs/2510.02340
@misc{Gao_2025_rewind,
  author = {Xin Gao and Ruiyi Zhang and Daniel Du and Saurabh Mahindre and Sai Ashish Somayajula and Pengtao Xie},
  title = {Can Prompts Rewind Time for LLMs? Evaluating the Effectiveness of Prompted Knowledge Cutoffs},
  year = {2025},
  eprint = {2510.02340},
  archiveprefix = {arXiv},
  doi = {10.48550/arXiv.2510.02340},
}

% source: https://arxiv.org/abs/2411.08324
@misc{Dai_2024,
  author = {Hui Dai and Ryan Teehan and Mengye Ren},
  title = {Are LLMs Prescient? A Continuous Evaluation using Daily News as the Oracle},
  year = {2024},
  eprint = {2411.08324},
  archiveprefix = {arXiv},
  doi = {10.48550/arXiv.2411.08324},
}

% source: https://arxiv.org/abs/2510.17638
@misc{Yang_2025,
  author = {Qingchuan Yang and Simon Mahns and Sida Li and Anri Gu and Jibang Wu and Haifeng Xu},
  title = {LLM-as-a-Prophet: Understanding Predictive Intelligence with Prophet Arena},
  year = {2025},
  eprint = {2510.17638},
  archiveprefix = {arXiv},
  doi = {10.48550/arXiv.2510.17638},
}

% source: https://arxiv.org/abs/2310.13014
@misc{Schoenegger_2023,
  author = {Philipp Schoenegger and Peter S. Park},
  title = {Large Language Model Prediction Capabilities: Evidence from a Real-World Forecasting Tournament},
  year = {2023},
  eprint = {2310.13014},
  archiveprefix = {arXiv},
  doi = {10.48550/arXiv.2310.13014},
}

% source: https://arxiv.org/abs/2412.18544 (last author spelled as in Paleka_2025)
@misc{Paleka_2024,
  author = {Daniel Paleka and Abhimanyu Pallavi Sudhir and Alejandro Alvarez and Vineeth Bhat and Adam Shen and Evan Wang and Florian Tramèr},
  title = {Consistency Checks for Language Model Forecasters},
  year = {2024},
  eprint = {2412.18544},
  archiveprefix = {arXiv},
  doi = {10.48550/arXiv.2412.18544},
}

% source: https://arxiv.org/abs/2604.15859
@misc{Qin_2026,
  author = {Jeremy Qin and Maksym Andriushchenko},
  title = {QuantSightBench: Evaluating LLM Quantitative Forecasting with Prediction Intervals},
  year = {2026},
  eprint = {2604.15859},
  archiveprefix = {arXiv},
  doi = {10.48550/arXiv.2604.15859},
}

% source: https://arxiv.org/abs/2605.03762
@misc{Ma_2026,
  author = {Yiding Ma and Chengyun Ruan and Kaibo Huang and Jin Tan and Zhongliang Yang and Linna Zhou},
  title = {OracleProto: A Reproducible Framework for Benchmarking LLM Forecasting via Knowledge Cutoffs and Temporal Masking},
  year = {2026},
  eprint = {2605.03762},
  archiveprefix = {arXiv},
  doi = {10.48550/arXiv.2605.03762},
}

% source: https://arxiv.org/abs/2607.14051
@misc{Ye_2026,
  author = {Xiao Ye and Jacob Dineen and Evan Zhu and Shijie Lu and Kevin Song and Ben Zhou},
  title = {Hindcast: Replaying Prediction Markets to Evaluate LLM Forecasters},
  year = {2026},
  eprint = {2607.14051},
  archiveprefix = {arXiv},
  doi = {10.48550/arXiv.2607.14051},
}

% source: https://arxiv.org/abs/2406.16964
@misc{Tan_2024,
  author = {Mingtian Tan and Mike A. Merrill and Vinayak Gupta and Tim Althoff and Thomas Hartvigsen},
  title = {Are Language Models Actually Useful for Time Series Forecasting?},
  year = {2024},
  eprint = {2406.16964},
  archiveprefix = {arXiv},
  doi = {10.48550/arXiv.2406.16964},
}

% source: https://arxiv.org/abs/2506.00457
@misc{Park_2025,
  author = {Junwoo Park and Hyuck Lee and Dohyun Lee and Daehoon Gwak and Jaegul Choo},
  title = {Revisiting LLMs as Zero-Shot Time-Series Forecasters: Small Noise Can Break Large Models},
  year = {2025},
  eprint = {2506.00457},
  archiveprefix = {arXiv},
  doi = {10.48550/arXiv.2506.00457},
}

% source: https://doi.org/10.1038/s43588-025-00798-6
@article{Du_2025,
  author = {Du, Hongru and Zhao, Yang and Zhao, Jianan and Xu, Shaochong and Lin, Xihong and Chen, Yiran and Gardner, Lauren M. and Yang, Hao ‘Frank’},
  title = {Advancing real-time infectious disease forecasting using large language models},
  journal = {Nature Computational Science},
  year = {2025},
  volume = {5},
  number = {6},
  pages = {467--480},
  doi = {10.1038/s43588-025-00798-6},
}

% source: https://arxiv.org/abs/2305.14975
@misc{Tian_2023,
  author = {Katherine Tian and Eric Mitchell and Allan Zhou and Archit Sharma and Rafael Rafailov and Huaxiu Yao and Chelsea Finn and Christopher D. Manning},
  title = {Just Ask for Calibration: Strategies for Eliciting Calibrated Confidence Scores from Language Models Fine-Tuned with Human Feedback},
  year = {2023},
  eprint = {2305.14975},
  archiveprefix = {arXiv},
  doi = {10.48550/arXiv.2305.14975},
}

% source: https://arxiv.org/abs/2605.27752
@misc{Kim_2026,
  author = {Hankyeol Kim and Pilsung Kang},
  title = {Same Answer, Different Confidence: Protocol Sensitivity in LLM Confidence Calibration},
  year = {2026},
  eprint = {2605.27752},
  archiveprefix = {arXiv},
  doi = {10.48550/arXiv.2605.27752},
}

% source: https://arxiv.org/abs/2401.16646
@misc{Zhu_2024,
  author = {Jian-Qiao Zhu and Thomas L. Griffiths},
  title = {Incoherent Probability Judgments in Large Language Models},
  year = {2024},
  eprint = {2401.16646},
  archiveprefix = {arXiv},
  doi = {10.48550/arXiv.2401.16646},
}

% source: https://doi.org/10.1002/sta4.70054
@article{Selby_2025,
  author = {Selby, David and Iwashita, Yuichiro and Spriestersbach, Kai and Saad, Mohammad and Bappert, Dennis and Warrier, Archana and Mukherjee, Sumantrak and Kise, Koichi and Vollmer, Sebastian},
  title = {Had Enough of Experts? Quantitative Knowledge Retrieval From Large Language Models},
  journal = {Stat},
  year = {2025},
  volume = {14},
  number = {2},
  pages = {e70054},
  doi = {10.1002/sta4.70054},
}

% source: https://arxiv.org/abs/2411.17284
@misc{Capstick_2024,
  author = {Alexander Capstick and Rahul G. Krishnan and Payam Barnaghi},
  title = {AutoElicit: Using Large Language Models for Expert Prior Elicitation in Predictive Modelling},
  year = {2024},
  eprint = {2411.17284},
  archiveprefix = {arXiv},
  doi = {10.48550/arXiv.2411.17284},
}

% source: https://arxiv.org/abs/2604.01896 (names as the index spells them)
@misc{Hobor_2026,
  author = {Luka Hobor and Mario Brcic and Mihael Kovac and Kristijan Poje},
  title = {Bayesian Elicitation with LLMs: Model Size Helps, Extra "Reasoning" Doesn't Always},
  year = {2026},
  eprint = {2604.01896},
  archiveprefix = {arXiv},
  doi = {10.48550/arXiv.2604.01896},
}

% source: https://arxiv.org/abs/2606.27687 (second author as the index spells it)
@misc{Thomas_2026,
  author = {Maria Thomas and Kristina Gligoric and Nihar B. Shah},
  title = {Mitigating LLM-based p-Hacking by Preregistering for the Next LLM},
  year = {2026},
  eprint = {2606.27687},
  archiveprefix = {arXiv},
  doi = {10.48550/arXiv.2606.27687},
}

% source: https://arxiv.org/abs/2609.04198 (first author as the index spells it)
@misc{Zhu_2026_unstable,
  author = {Haoyaun Zhu and Jie Zhang},
  title = {Clean Engineering, Unstable Measurement: A Preregistered Reliability Failure of Black-Box LLM Observers on Shared Endpoints},
  year = {2026},
  eprint = {2609.04198},
  archiveprefix = {arXiv},
  doi = {10.48550/arXiv.2609.04198},
}

% source: https://arxiv.org/abs/2606.11217
@misc{Vaccaro_2026,
  author = {Michelle Vaccaro},
  title = {Preregistration for Experiments with AI Agents},
  year = {2026},
  eprint = {2606.11217},
  archiveprefix = {arXiv},
  doi = {10.48550/arXiv.2606.11217},
}

% source: https://arxiv.org/abs/2311.18807
@misc{Hofman_2023,
  author = {Jake M. Hofman and Angelos Chatzimparmpas and Amit Sharma and Duncan J. Watts and Jessica Hullman},
  title = {Pre-registration for Predictive Modeling},
  year = {2023},
  eprint = {2311.18807},
  archiveprefix = {arXiv},
  doi = {10.48550/arXiv.2311.18807},
}

% source: https://arxiv.org/abs/2103.06944
@misc{van_Miltenburg_2021,
  author = {Emiel van Miltenburg and Chris van der Lee and Emiel Krahmer},
  title = {Preregistering NLP Research},
  year = {2021},
  eprint = {2103.06944},
  archiveprefix = {arXiv},
  doi = {10.48550/arXiv.2103.06944},
}

% source: https://arxiv.org/abs/2307.09009
@misc{Chen_2023,
  author = {Lingjiao Chen and Matei Zaharia and James Zou},
  title = {How is ChatGPT's behavior changing over time?},
  year = {2023},
  eprint = {2307.09009},
  archiveprefix = {arXiv},
  doi = {10.48550/arXiv.2307.09009},
}

% source: https://arxiv.org/abs/2304.12397
@misc{Pozzobon_2023,
  author = {Luiza Pozzobon and Beyza Ermis and Patrick Lewis and Sara Hooker},
  title = {On the Challenges of Using Black-Box APIs for Toxicity Evaluation in Research},
  year = {2023},
  eprint = {2304.12397},
  archiveprefix = {arXiv},
  doi = {10.48550/arXiv.2304.12397},
}

% source: https://arxiv.org/abs/2309.16573
@misc{La_Malfa_2023,
  author = {Emanuele {La Malfa} and Aleksandar Petrov and Simon Frieder and Christoph Weinhuber and Ryan Burnell and Raza Nazar and Anthony G. Cohn and Nigel Shadbolt and Michael Wooldridge},
  title = {Language Models as a Service: Overview of a New Paradigm and its Challenges},
  year = {2023},
  eprint = {2309.16573},
  archiveprefix = {arXiv},
  doi = {10.48550/arXiv.2309.16573},
}

% source: https://arxiv.org/abs/2611.37612
@misc{Dong_2026,
  author = {Wenchao Dong and Marcelo Sartori Locatelli and Virgilio Almeida and Meeyoung Cha},
  title = {Critical Model Lifecycle Dependency for Scientific Progress},
  year = {2026},
  eprint = {2611.37612},
  archiveprefix = {arXiv},
  doi = {10.48550/arXiv.2611.37612},
}

% source: https://arxiv.org/abs/2612.14811
@misc{Queen_2026,
  author = {Owen Queen and James Zou},
  title = {The Shelf Life of LLM Findings},
  year = {2026},
  eprint = {2612.14811},
  archiveprefix = {arXiv},
  doi = {10.48550/arXiv.2612.14811},
}

% source: https://arxiv.org/abs/2512.03816 (last two authors as the index spells them)
@misc{Chauvin_2025,
  author = {Timothée Chauvin and Erwan {Le Merrer} and Francois Taiani and Gilles Tredan},
  title = {Log Probability Tracking of LLM APIs},
  year = {2025},
  eprint = {2512.03816},
  archiveprefix = {arXiv},
  doi = {10.48550/arXiv.2512.03816},
}

% source: https://doi.org/10.1038/s43588-023-00585-1 (online December 2023, volume 4 number 1)
@article{Palmer_2023,
  author = {Palmer, Alexis and Smith, Noah A. and Spirling, Arthur},
  title = {Using proprietary language models in academic research requires explicit justification},
  journal = {Nature Computational Science},
  year = {2023},
  volume = {4},
  number = {1},
  pages = {2--3},
  doi = {10.1038/s43588-023-00585-1},
}

% source: https://doi.org/10.1038/s42256-023-00783-6
@article{Ollion_2024,
  author = {Ollion, Étienne and Shen, Rubing and Macanovic, Ana and Chatelain, Arnault},
  title = {The dangers of using proprietary LLMs for research},
  journal = {Nature Machine Intelligence},
  year = {2024},
  volume = {6},
  number = {1},
  pages = {4--5},
  doi = {10.1038/s42256-023-00783-6},
}

% source: https://hackingsemantics.xyz/2023/closed-baselines/
@misc{Rogers_2023,
  author = {Rogers, Anna},
  title = {Closed AI Models Make Bad Baselines},
  note = {Blog post, Hacking Semantics},
  year = {2023},
  url = {https://hackingsemantics.xyz/2023/closed-baselines/},
}

% source: https://arxiv.org/abs/2411.00640
@misc{Miller_2024,
  author = {Evan Miller},
  title = {Adding Error Bars to Evals: A Statistical Approach to Language Model Evaluations},
  year = {2024},
  eprint = {2411.00640},
  archiveprefix = {arXiv},
  doi = {10.48550/arXiv.2411.00640},
}

% source: https://arxiv.org/abs/2310.11324
@misc{Sclar_2023,
  author = {Melanie Sclar and Yejin Choi and Yulia Tsvetkov and Alane Suhr},
  title = {Quantifying Language Models' Sensitivity to Spurious Features in Prompt Design or: How I learned to start worrying about prompt formatting},
  year = {2023},
  eprint = {2310.11324},
  archiveprefix = {arXiv},
  doi = {10.48550/arXiv.2310.11324},
}

% source: https://arxiv.org/abs/2408.02442
@misc{Tam_2024,
  author = {Zhi Rui Tam and Cheng-Kuang Wu and Yi-Lin Tsai and Chieh-Yen Lin and Hung-yi Lee and Yun-Nung Chen},
  title = {Let Me Speak Freely? A Study on the Impact of Format Restrictions on Performance of Large Language Models},
  year = {2024},
  eprint = {2408.02442},
  archiveprefix = {arXiv},
  doi = {10.48550/arXiv.2408.02442},
}

% source: https://doi.org/10.1162/tacl_a_00681
@article{Mizrahi_2024_multiprompt,
  author = {Mizrahi, Moran and Kaplan, Guy and Malkin, Dan and Dror, Rotem and Shahaf, Dafna and Stanovsky, Gabriel},
  title = {State of What Art? A Call for Multi-Prompt LLM Evaluation},
  journal = {Transactions of the Association for Computational Linguistics},
  year = {2024},
  volume = {12},
  pages = {933--949},
  doi = {10.1162/tacl_a_00681},
}
```

The block has 77 entries: 27 for referee 2 and 50 for referee 3 (`Zlydenko_2023` is on both
lists and appears once).

### Suggested updates to existing entries (not applied)

```bibtex
% source: https://jmlr.org/tmlr/papers/bib/dIcNAg6ZuZ.bib
% The key is kept so that no citation in the manuscript changes.
@article{Stockman_2024,
  author = {Stockman, Samuel and Lawson, Daniel John and Werner, Maximilian J.},
  title = {EarthquakeNPP: A Benchmark for Earthquake Forecasting with Neural Point Processes},
  journal = {Transactions on Machine Learning Research},
  year = {2026},
  url = {https://openreview.net/forum?id=dIcNAg6ZuZ},
}
```

- `Nandan_2019`: OpenAlex gives pages 1650–1659. I found no volume or issue in a record, so
  none is proposed.

## "Only now being reported"

The sentence (`manuscript.md:90-91`): "gains over ETAS or the operational forecast are only
now being reported for models trained for the task [@Xiong_2026; @Zhu_2026]."

**What the two 2023 works are.** Neither is a language model. Both are neural networks
trained on earthquake catalogs to forecast seismicity, and both report a gain over ETAS.

- **RECAST** is the "Recurrent Earthquake foreCAST" of Dascher-Cousineau, Shchur, Brodsky and
  Günnemann (2023, Geophysical Research Letters 50(17)), "a deep-learning model based on recent
  developments in neural temporal point processes". It models when earthquakes occur, and it is
  benchmarked "against a temporal Epidemic Type Aftershock Sequence model". The abstract
  reports that tests on Southern California catalogs "indicate improved fit and forecast
  accuracy compared to our benchmark when the training set is sufficiently long (>10^4
  events)".
- **Zlydenko et al.** (2023, Scientific Reports 13, 12350) is "a versatile neural encoder of
  earthquake catalogs" applied to "earthquake rate prediction, in the spatio-temporal point
  process framework". Compared with ETAS, "the generalized model shows >4% improvement in
  information gain per earthquake".

Both forecast earthquake rates in general, which includes aftershocks; neither abstract
describes a test against an operational aftershock forecast.

**Is the sentence wrong as written?** Yes, in the part about ETAS. Peer-reviewed gains over
ETAS for models trained for the task were reported in 2023, three years before the two
preprints the sentence cites. A third 2023 paper, already in the reference list, points the
same way with more caution: `Stockman_2023` finds that a neural model and ETAS "perform
similarly" above M3 and that the neural model does better when smaller events are included.

The part about the operational forecast is not contradicted by anything on the referees'
lists. `Zhu_2026` reports that its model "outperforms the operational USGS Reasenberg-Jones
forecast" on global sequences, and I saw no earlier such claim in the abstracts I read. That is
not a search result: I did not look for earlier comparisons with operational forecasts.

`Zhu_2026` itself says neural point-process models "have not consistently surpassed ETAS on
common benchmarks", which agrees with `Stockman_2024` and with the first half of the
manuscript's sentence. So the fair statement is that gains exist and are older than "only
now", and that they are not consistent.

**Proposed replacement.** End the list after the Mignan citation ("..., and a well-known
deep-learning result on aftershock locations was reproduced by a model with a single neuron
[@DeVries_2018; @Mignan_2019]."), then:

> Gains have been reported for models trained for the task: over ETAS since 2023
> [@Dascher_Cousineau_2023; @Zlydenko_2023], and, in recent preprints, over ETAS on an Italian
> sequence [@Xiong_2026] and over the operational USGS forecast on global sequences
> [@Zhu_2026].

Each clause rests on an abstract, not on a full text. The two new keys are in the BibTeX
block above.

This differs from both referees' fixes. Referee 2's text ("so far mostly in preprints") would
be wrong once the two 2023 journal papers are cited. Referee 3's T1 cites RECAST together with
the two preprints without saying which gain is over which baseline.

## What I did not check

- **Full texts.** Nothing beyond abstracts, record metadata and the pages named above was
  read. Where a row says "title only", the referee's reason for citing the work is untested.
- **arXiv pages.** arXiv rows rest on the literature index's copy of the record, not on
  arxiv.org. Version numbers, comments and author spellings are as that copy gives them.
- **Whether DOIs resolve.** Except for Jones (1985), I read the Crossref or DataCite record
  and did not follow the doi.org link to the publisher.
- **The magnitude range of `Page_2016` and the coefficients of `Wells_1994`**, as listed above.
- **The commit `08a274bd`** that referee 2 wants in the `Barall_2025` entry.
- **The other 4.1 citations**, where the referee judges fit and questions no bibliographic
  detail (listed under that table). Of the 64 existing entries I compared 15 with a record:
  the 7 that referee 3 lists, and `van_der_Elst_2022`, `Barall_2025`, `Page_2016`,
  `Hardebeck_2019`, `Wells_1994`, `Stockman_2024`, `Nandan_2019`, `Brehmer_2024`; I also read
  the records of `Xiong_2026` and `Zhu_2026`.
- **Whether each work should be cited, and where.** This file checks existence and details,
  not relevance. Referee 3's novelty claims in section 4.2 other than "only now" were not
  re-tested, and I ran no new search for work the referees missed.
- **The meeting abstract's exact wording** (referee 2, Schneider): the fetch returned a summary
  of it, not the text.
- **The project's own notes** (`docs/research/novelty-and-literature.md`, the search log) were
  not opened, so I did not compare this list with them.
- **BibTeX rendering.** The entries were not compiled; no build was run.
