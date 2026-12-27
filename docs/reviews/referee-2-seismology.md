# Referee report 2 (statistical seismology and operational aftershock forecasting)

Manuscript: "Can general-purpose language models forecast aftershocks? A pre-registered
comparison with the USGS operational aftershock forecast" (`docs/manuscript/manuscript.md`,
with `supplement.md` and `references.bib`).

Conventions in this report. Quotes are exact; a quote that runs over a line break in the source
is joined with a space. `manuscript.md:N` is a line number in the draft. The results section
holds placeholders on purpose and I do not comment on that. "Not verified" means I could not
confirm the statement from a text I was allowed to read, and says what was missing. I did not
read anything under `docs/reviews/` or `docs/proposals/`, so some points may repeat earlier
reviews.

## 1. Summary and recommendation

The study asks whether a language model, given the mainshock and the catalog that the USGS
operational aftershock forecast (OAF) had, states a probability of at least one M≥5 earthquake
that is not much worse, in logarithmic score, than the official one. The protocol is frozen,
the outcomes are sealed, the catalog is rebuilt from ComCat's version history, and the draft
is unusually frank about power, the margin and the population. As a piece of forecast
evaluation the design is careful. The care about hindsight in the catalog (Section 2.4) is
better than in most retrospective tests I referee.

My concerns are seismological, and most of them are about what the comparison is a comparison
of.

1. None of the four statistical baselines conditions on the small aftershocks that the
   language model is shown. For the ETAS refit this follows from the code and is not said in
   the text: on Reasenberg-Jones products (463 of 472 issue times) it runs at a default
   completeness of 4.95. The model that USGS in fact runs after the first issue, the Bayesian
   update of the productivity from the aftershocks above the completeness magnitude, is not
   among the baselines.
2. Information parity fails in a way the six listed gaps do not cover: the prompt and every
   baseline stop at M3.0, and at least one primary-set sequence has an official product with a
   completeness magnitude of 1.5.
3. "The USGS operational aftershock forecast" in the primary test is the automatic
   Reasenberg-Jones forecast for M5.0 to 6.4 events, mostly the generic model, in a 10 km
   circle, applied one magnitude unit below the mainshocks its parameters were fitted on (not
   verified, see concern 3) and without depth. The draft says much of this in Section 4.1. The
   title, the introduction and the planned abstract sentences do not.
4. A quarter of the "mainshocks" have a neighbor within 100 km and 30 days. The exclusion rule
   is much narrower than any declustering in common use.
5. Three labels borrowed from CSEP practice (number test, information gain per earthquake) are
   computed in a way a CSEP reader will not expect.
6. The prospective comparison with the official forecast, the only arm free of contamination,
   is made after the official forecast is public and holds almost no first-day cells.

Recommendation: major revision before the results are written. Nothing below needs a
confirmatory outcome. Concerns 1, 2, 4 and 9 ask for analyses that can still be computed and
hashed while the outcomes are sealed; after the freeze each is a deviation and has to be logged
as one, and each is the author's decision. The rest is text.

## 2. Major concerns

### 1. No baseline uses the sequence's small aftershocks; the ETAS refit does not do what the text suggests on Reasenberg-Jones products

What the manuscript says.

- "Four statistical forecasts were computed for every cell from the same catalog the LLMs saw."
  (`manuscript.md:351`)
- "*ETAS refit.* A reimplementation of the Bayesian ETAS model in the USGS operational code
  [...] It is refitted at each issue on the as-of catalog and forecast with 10,000 simulated
  catalogs." (`manuscript.md:364-369`)
- "the official forecast is a Reasenberg–Jones product at 463 of 472 issue times"
  (`manuscript.md:731-732`)

What the code does.

- The issue table takes the official completeness magnitude only from the ETAS key:
  `for k in ("Mc", "b", "ams", "a", "p", "c")` (`src/laf/tables.py:289`). Reasenberg-Jones
  products carry `Mcat`, not `Mc`: "The magnitude of completeness is stored under the key `Mc`
  (ETAS) or `Mcat` (RJ). There is no `Mcat` in ETAS products."
  (`docs/research/data-availability.md:99`).
- The refit then falls back: `mc = float(it_row["oaf_mc"]) if has_oaf else MC_DEFAULT` and
  `b = float(it_row["oaf_b"]) if has_oaf else B_DEFAULT` (`src/laf/etas.py:657-658`), with
  `MC_DEFAULT, B_DEFAULT = 4.95, 1.0` (`src/laf/etas.py:504`).
- Only events at or above that magnitude enter the likelihood: `keep = m >= mc - 1e-6`
  (`src/laf/etas.py:333`). Smaller events enter only as parents of the simulated catalogs:
  `sel = m >= min_mag` (`src/laf/etas.py:671`).

So on a Reasenberg-Jones product the ETAS refit is the generic ETAS prior, updated by the
number of M≥4.95 events so far, which for an M5.0 to 5.4 mainshock in a 10 km circle is almost
always zero. I could not open the tables, so I state this from the code path and from the keys
of the Reasenberg-Jones fixtures under `tests/golden/`; the number of primary cells with any
event in the ETAS likelihood is not verified.

The other three baselines behave the same way, and the draft says so for two of them: the rule
of thumb counts M≥5 events (`manuscript.md:353`), the generic model "uses nothing about the
sequence but the mainshock" (`manuscript.md:358-359`), and the RJ refit "equaled generic RJ in
every development cell" (`manuscript.md:378`).

Why a seismologist objects. The language model is shown every M≥3 event in the circle. No
statistical forecaster in the study reads the events between M3 and M4.9 except as simulation
seeds. Three consequences follow.

- The secondary contrasts (S3, S4: `manuscript.md:528-531`) cannot show whether a model
  extracts anything from the catalog, because there is no statistical forecast that does so to
  compare with. A reader cannot tell "the model used the aftershocks well" from "any method
  that looks at the aftershocks beats methods that do not".
- The operational model after the first issue is exactly such a method. The USGS background
  page describes a Bayesian model that takes the generic distribution of the productivity as
  the prior and updates it with the observed aftershocks, with b, p and c usually kept generic
  (source in Section 4.2 below; verified from a search summary of that page, not from the
  code). That model is the comparator in the primary test at the later issues, and it is the
  natural baseline, yet the study has no open version of it.
- The generic-model check is partly an identity. The official forecast is "the generic one at
  the first issue of 76 sequences" (`manuscript.md:732-733`). On those cells the generic RJ
  baseline and the official forecast should state the same probability, so their score
  difference is zero by construction, and it pulls the mean toward zero.

What would answer it.

1. Text: say in Section 2.6 which completeness magnitude and b the ETAS refit uses on
   Reasenberg-Jones products, that events below it enter only as seeds, and in how many primary
   cells its likelihood holds at least one event. Say that the validation against published
   products (`manuscript.md:369-374`) was made on five large international sequences with
   ETAS products, a regime the primary set does not contain.
2. New analysis (a deviation, still outcome-blind if hashed before the gates open): a baseline
   that updates the generic productivity from the count of events above the product's own
   time-dependent completeness, with b, p and c generic. This is the published design of the
   official Bayesian model. `forecast.rj_mixture`, `generic_rj.MagComp` and the generic prior
   already exist, so the addition is small. A second variant, the ETAS refit at the product's
   `Mcat` (not below the catalog floor of 3.0), would show how much the default of 4.95 costs.
3. New analysis, outcome-blind: on the issues where the official product is "Generic", report
   how closely the generic RJ baseline reproduces the published probability of the M≥5 bin.
   ADR 0009 validates the parameter lookup on two products
   (`docs/adr/0009-generic-rj-parameters.md:35-39`); I found no check of the forecast
   probability itself. Then report the generic-model check on the non-generic issues alone.
4. New analysis, outcome-blind: how far the model's stated probability differs from the
   generic RJ probability, cell by cell, and whether it moves with the number of M3 to M4.9
   events in the prompt. The protocol already reports that the primary model's probability "is
   at or below the official one in 88% of answers and a fifth of it at the median"
   (`docs/preregistration-v2.md:252-253`). The same comparison against generic RJ would tell
   the reader whether the model is a rescaled generic forecast. The behavioral probes of
   Section 2.10 cover three Claude models and not the primary model
   (`manuscript.md:635-639`).

Fix type: text for item 1; new analyses for items 2 to 4 (deviations, none needs an outcome).

### 2. Information parity fails below M3.0, and the completeness sentence does not describe what each product used

What the manuscript says.

- "Every forecaster is given the catalog that the official forecast had, as closely as it can
  be rebuilt from the catalog's own version history; six known gaps remain"
  (`manuscript.md:134-135`).
- "the prompt lists the catalog from M3 without saying where it is complete: the regional
  completeness magnitude of the official model is 3.5 for 47 of the primary set's 89 sequences,
  4.6 for 39 and 3.0 for 3" (`manuscript.md:269-271`).

What I found.

- Every one of the 195 candidates is fetched with `catalog_min_mag = 3.0`
  (`config/sequences_confirmatory.toml`, 195 of 195 entries). No forecaster other than the
  official one can see an event below M3.0.
- One Reasenberg-Jones fixture belongs to a confirmatory candidate
  (`config/sequences_confirmatory.toml:1015`, `id = "nc75382936"`, "11 km N of Redwood Valley,
  CA 2026-06-24"). Its model block reads `"name":"Reasenberg-Jones (1989, 1994) aftershock
  model (Bayesian Combination)"` with `"magMain":5.59`, `"aSigma":0.0383` and `"Mcat":1.5`
  (`tests/golden/oaf_nc75382936_1791991293434.json:1`). An M5.59 mainshock in June 2026 is in
  the primary model's clean period, so I take this sequence to be in the primary set (not
  verified against the tables).
- The three values in the manuscript's sentence (3.5, 4.6, 3.0) include nothing below 3.0. I
  therefore read them as the lookup of the port (`magcomp_mcat`), not the `Mcat` that each
  product states. The protocol treats these as two different quantities: "the official
  product's own Mc (ETAS `Mc` or RJ `Mcat`) is at most 3.0, the regional completeness magnitude
  (`magcomp_mcat`) is at most 3.0" (`docs/preregistration-v2.md:371-372`). In a development
  sequence the product's value also moved between versions: "Mcat is 4.0–4.2"
  (`docs/research/data-availability.md:372`). Which column the manuscript's counts come from
  is not verified.

Why a seismologist objects. Where a regional network is complete to M1.5 or M2, the official
Bayesian or sequence-specific model fits its productivity on the events above that magnitude.
An `aSigma` of 0.038 against a generic value near 0.5 (`docs/adr/0009-generic-rj-parameters.md:44-56`)
means the official productivity was fixed by many events. The prompt for the same issue can
hold none of them. This is a seventh gap. It runs against the language model and against every
baseline, and it sits in the regional-network sequences (California, Nevada and similar),
which are the only ones in the set with enough small aftershocks for a forecaster to show
skill specific to a sequence. In the opposite direction, where the official `Mcat` is 3.5 or
more, the prompt shows events between M3.0 and `Mcat` that the official model did not use;
that also breaks parity and is worth one sentence.

What would answer it.

1. A table, by issue slot, of the product's own `Mcat`, model variant (Generic, Bayesian
   Combination, Sequence Specific, ETAS) and radius, for the primary set. All of it is forecast
   input and uses no outcome.
2. The count of primary sequences and cells with a product `Mcat` below 3.0, stated as a gap in
   Section 2.4 and in Section 4.1.
3. A sensitivity analysis that leaves those sequences out, or the primary estimate on them
   alone as an estimate without a verdict.

Fix type: text and an outcome-blind count; item 3 is a new analysis (deviation).

### 3. The comparator is the automatic Reasenberg-Jones forecast for moderate events, and the framing does not say so where readers will look

What the manuscript says. The title asks "Can general-purpose language models forecast
aftershocks?" and names "the USGS operational aftershock forecast". The introduction describes
the product and its two model families (`manuscript.md:76-86`). Section 4.1 then states the
population: "no mainshock is M6.5 or larger and 61 of 89 are below M5.5; 36 are in Alaska, 35
in the Marianas region [...] 20 are at 70 km or deeper [...] 72 were located by the global
network (`us`) and 19 have a body-wave magnitude (mb); the official forecast is a
Reasenberg–Jones product at 463 of 472 issue times and the generic one at the first issue of 76
sequences" (`manuscript.md:727-733`).

Why a seismologist objects.

- The system is not described. The draft does not say that USGS runs three Reasenberg-Jones
  variants (Generic, Bayesian Combination, Sequence Specific; the names are in the products,
  `docs/research/data-availability.md:98`), how the system chooses among them, that forecasts
  for moderate events in the United States and its territories are automatic, on what schedule
  versions are issued, or how the circle is set. "for a circle around the mainshock"
  (`manuscript.md:232`) is all the reader gets, and almost all circles are 10 km
  (`manuscript.md:768-770`). A reader cannot judge the comparator without these.
- The generic parameters are used outside their support. The port takes the regime from the
  epicenter alone: "depth is not used outside the California special regions (same as the
  operational code)" (`docs/adr/0009-generic-rj-parameters.md:66-67`), while 20 of the 89
  mainshocks are at 70 km or deeper. The magnitude term of the productivity spread is clamped
  at M6 (`m = max(mag_main, 6.0)`, `src/laf/generic_rj.py:60`), which suggests that the
  parameters were fitted on mainshocks of M6 and larger. A related USGS study drew on "2,807
  global sequences of M≥6 mainshocks" (van der Elst and Page 2018, from a search summary). The
  mainshock range of Page et al. (2016) itself is not verified: the search results did not show
  it, and the manuscript should state it. If it is M≥6, then for 61 of 89 sequences the
  reference is an extrapolation of a productivity law by about one magnitude unit, to depths it
  does not model, into a circle the size of the location error.
- The target for those 61 is not an aftershock in the usual sense. The draft says so: "the
  target is then a doublet or foreshock probability more than an aftershock one"
  (`manuscript.md:388`). The literature on that probability is not cited. Jones (1985) found
  that an M≥3 earthquake in southern California is followed by a larger one within 5 days and
  10 km about 6% of the time, and Reasenberg and Jones (1989) extend their rate to events
  larger than the mainshock. The development base rate here, 4.1% of cells
  (`manuscript.md:487-488`), is of that order.
- Nine issue times are ETAS products made with an analyst. They are a different comparator
  from the other 463 and the draft does not say whether they are kept or how much they weigh.

The result of the primary test will therefore be read as a statement about the forecast that
seismologists and the public know from M7 earthquakes, with ETAS and analysts in the loop. It
is a statement about an automatic generic forecast on events that mostly have no M≥5
successor. The largest sequences are development data (`manuscript.md:726-727`).

What would answer it.

1. A paragraph in Section 2.3 that describes the OAF system as operated for this population,
   with sources, and the table asked for in concern 2.
2. A title and a first paragraph that carry the population. For example: "…for moderate
   mainshocks: a pre-registered comparison with the automatic USGS aftershock forecast".
3. The mainshock magnitude and depth range on which the generic parameters were fitted, from
   Page et al. (2016), beside the range of the primary set.
4. After the gates open, a calibration table of the official forecast itself on the primary
   set: expected and observed numbers of sequences with at least one M≥5 event in the first
   day, week and month, by region, depth class and mainshock magnitude class. This is the
   sequence-level number test, and it tells a seismologist more about "the reference's own
   effect" (`manuscript.md:490-494`) than the contrast with a constant does. The expected
   numbers can be tabulated now.
5. The primary estimate with the nine ETAS issue times left out, as one line of the
   sensitivity table.

Fix type: text; items 4 and 5 are descriptive analyses (item 4 after unsealing).

### 4. Sequence selection: the exclusion rule is far narrower than standard declustering, and neighbors are scored as independent mainshocks

What the manuscript says.

- "I excluded [...] 10 events that are foreshocks or aftershocks of a larger event, defined as
  lying within 365 days and within 1.5 subsurface rupture lengths [@Wells_1994] (at least 10
  km) of a larger event." (`manuscript.md:203-205`)
- "an aftershock of a smaller event without an OAF product stays in as a mainshock."
  (`manuscript.md:207`)
- "by a reviewer's count from locations and times alone, 23 of the primary set's 89 mainshocks
  have another within 20 to 100 km and 30 days." (`manuscript.md:435-437`)

Why a seismologist objects.

- The radius is `max(10.0, 1.5 * 10 ** (-2.44 + 0.59 * magnitude))`
  (`src/laf/catalog.py:46`): 10 km for every event up to about M5.5 and about 19 km at M6.0.
  The windows of Gardner and Knopoff (1974) at M5 to M6 are several tens of kilometers and
  months to more than a year (values from memory, not verified). With epicenters located
  teleseismically for 72 of 89 events, a 10 km test will miss real aftershocks.
- The rule needs a strictly larger event: `(context["mag"] > r["mag"])`
  (`src/laf/e3.py:49`). Two events of equal magnitude a few kilometers apart are both
  mainshocks, and the second is the first one's positive outcome.
- Twenty-three of 89 is a quarter of the set. Alaska-Aleutian and Mariana seismicity is
  swarm-prone, and six events are "in or off Oregon" (`manuscript.md:729-730`). If those are
  on the Blanco transform, oceanic transform faults are known for high foreshock rates and low
  aftershock productivity (McGuire et al. 2005). The draft treats the dependence as a
  bootstrap problem. It is first a problem of what a "mainshock" is.
- The cluster rule of the sensitivity analysis (100 km, 30 days, single linkage;
  `manuscript.md:437-439`) is not a declustering method a reader will recognize, and the
  analysis "cannot overturn the primary result" (`manuscript.md:719`).
- One earthquake can be a positive outcome in a neighbor's cells and the mainshock of its own
  sequence. The draft does not say how often that can happen.

What would answer it.

1. Text: call the units "events that received an official forecast", not mainshocks, where
   independence matters, and state the equal-magnitude case.
2. Outcome-blind count now: how many primary events a standard method flags as dependent on an
   earlier event, using only seismicity before each event (the backward half of
   Gardner-Knopoff windows, or the nearest-neighbor distance of Zaliapin and Ben-Zion 2013 with
   earlier parents only). Looking forward in time would use outcomes and must be avoided.
3. New analysis (deviation): the primary estimate on the events that the backward declustering
   keeps.
4. After unsealing: the number of positive cells whose M≥5 event is itself a member of the
   primary set.

Fix type: text; items 2 to 4 are new analyses (deviations).

### 5. The outcome is a threshold on mixed magnitudes inside a circle the size of the location error, and the draft says the radius analyses "bound" it

What the manuscript says. "Almost all circles in the primary set have a radius of 10 km (448
of its 472 issue times; the largest is 100 km), the order of the location uncertainty of events
located teleseismically, and M5.0 is a threshold across mixed magnitude types, so whether an
aftershock counts can turn on a small difference in location or magnitude. Every forecaster is
scored on the same outcome, so this adds noise, which the radius analyses bound."
(`manuscript.md:768-774`)

Why a seismologist objects.

- It is not only noise. The generic parameters describe aftershocks in zones that scale with
  rupture length for large mainshocks. If a third or a half of the true M≥5 successors of an
  M5.2 event are located outside a 10 km circle, the official forecast is biased high inside
  it, in the regions with the poorest locations, and a forecaster that has learned "few of
  these have a recorded successor nearby" gains for a reason that has nothing to do with
  aftershock physics. That is a property of the target, and it belongs in the interpretation.
- The radius analyses (half and 1.5 times; `manuscript.md:619-620`) rescore the outcome in a
  circle for which no forecaster stated a probability. They show sensitivity. They do not
  bound anything.
- With about 11 sequences expected to have an M≥5 event (`manuscript.md:733-734`), one or two
  events at M5.0 or 5.1, or within a few kilometers of the edge, can decide the mean. Magnitude
  uncertainty of a tenth to a few tenths of a unit is ordinary for mb and ml near M5 (Werner
  and Sornette 2008 for the effect on forecasts and tests).
- What the target cannot show should be in one place: rates and counts (the count score is
  degenerate in 71% of cells, `manuscript.md:407-409`), spatial forecasts, magnitudes of 6 and
  above (descriptive only), horizons beyond a month (the year window of the product is dropped
  at `manuscript.md:234` without a reason), and large sequences.

What would answer it.

1. Text: replace "bound" (Section 5 below), and move the target's limits into one paragraph.
2. Outcome-blind now: the ComCat horizontal error and magnitude type of the primary events,
   and the number of expected positive sequences per window under the official and the generic
   forecasts.
3. After unsealing: for every positive cell, the magnitude, magnitude type and distance from
   the circle's edge of the event that makes it positive, and the count of M≥5 events between
   1 and 1.5 radii. With so few positives a table of all of them is the honest display.

Fix type: text and descriptive tables; no design change.

### 6. Hindsight remains in the mainshock description and in the choice of versions, and its direction is not stated

What the manuscript says. "The mainshock's location, depth, magnitude type and place name in
the prompt are those of the catalog snapshot; only its magnitude is the official version's. An
official version is matched to its event by today's mainshock magnitude and location, which
matters at about 1% of issue times." (`manuscript.md:263-266`)

Why a seismologist objects.

- Depth. The first origin of a teleseismically located event often has a default or poorly
  constrained depth, and the reviewed depth comes later. Depth is among the properties that
  track aftershock productivity (Dascher-Cousineau et al. 2020), and it is the one the official
  generic model does not use (concern 3). The prompt therefore gives the language model a
  reviewed depth for an event that the official forecast treated without depth, minutes after
  the origin. For the 20 events at 70 km or deeper this gap favors the model. The draft lists
  the gap and not its direction.
- Version matching. The data-splits record says the rule "rejects 122 of 11,694 versions. 117
  of the 119 magnitude rejections match the magnitude as ComCat showed it when they were
  issued: these are later revisions of 0.3-0.8 units, mostly in US-network M4-6 events."
  (`docs/adr/0013-data-splits.md:90-92`). Those are official forecasts computed from a
  preliminary magnitude that was later revised. Dropping them removes the operational
  forecast's worst inputs from the comparison. This favors the official forecast, and it is
  part of what "operational" means.
- Set membership uses the snapshot's magnitude in the retrospective arm and the magnitude at
  first detection in the prospective arm (`manuscript.md:225-226`). An event first reported at
  M4.8 and revised to M5.0 is in one arm's definition and not the other's.

What would answer it. Outcome-blind counts from the version histories already on disk: how
many primary mainshocks changed depth by more than 20 km or crossed 70 km, changed magnitude
type, or moved by more than the circle radius between their first origin and the snapshot; and
how many first versions were rejected by the magnitude rule, by sequence. Then one sentence per
gap that says which forecaster it favors.

Fix type: text and outcome-blind counts.

### 7. The catalog check does not test the catalog the forecasters were given

What the manuscript says. "for each event I kept the versions indexed by the cutoff and took
the preferred origin among them. As a check, each official ETAS and RJ product records how many
events above several magnitudes it had fetched. On 194 of the 195 candidates the rebuilt
catalog reproduces those counts exactly in 99.05% of 23,264 checks"
(`manuscript.md:253-257`).

What the code does. The check rebuilds the catalog at the product's creation time:
`now = as_of(versions, created - lag_ms, clock)` (`src/laf/asof.py:260`), and keeps events with
origin before `end = min(int(r["time_start_ms"]), created)` (`src/laf/asof.py:259`). The
forecasters' catalog is rebuilt at the information cutoff:
`seen, fallback = as_of_or_hindsight(hist, cat, pick.issue_ms)` (`src/laf/tables.py:317`),
where the issue time is the earlier of creation time and window start.

The two agree when a product's windows start at or after its creation. They differ in the
case the draft itself calls frequent: "in many versions the windows start before the forecast
was created" (`manuscript.md:242-243`). There the official model could use every origin
indexed up to its creation, and the forecasters get only those indexed by the window start. An
aftershock that occurred before the window start and reached ComCat between the two times is in
the official input and not in the prompt. The 99.05% says nothing about those cells.

Two further limits of the rebuild are in the code and not in the text.

- The rebuilt catalog can only contain events that today's catalog holds at M≥3.0 inside the
  query circle of 1.5 radii (`src/laf/usgs.py:165`, `src/laf/usgs.py:214`;
  `src/laf/asof.py:79`). An event that stood at M3.1 then and is M2.9 today, or that was
  inside a 10 km circle then and is 20 km away today, is missing just as a deleted event is.
  The record says "all 222 misses are undercounts of 1-4 events (consistent with deleted
  events)" (`docs/adr/0011-asof-catalog.md:86`); revision below the floor and relocation out of
  the query circle fit the same pattern.
- "ComCat's index time lags the feed USGS uses" (`docs/adr/0013-data-splits.md:94`). The
  official system can have had an origin before the time at which the rebuild makes it
  visible.

What would answer it. State how many of the 472 issue times have a window start before the
creation time and by how much. Rerun the check at the information cutoff, or restrict the
sentence to what was checked. This touches official observation counts again, the same kind of
exposure as the first item of Supplement S1, and should be logged as such. Add the two limits
to the first of the six gaps.

Fix type: text; a small analysis that must be logged as an exposure.

### 8. Three diagnostics carry CSEP names and are not the CSEP quantities

What the manuscript says. "Diagnostics per forecaster: the number test of the Collaboratory
for the Study of Earthquake Predictability (CSEP) [@Zechar_2010; @Savran_2022], probability
integral transform histograms for counts [@Czado_2009], and the information gain per earthquake
[@Rhoades_2011]." (`manuscript.md:629-632`)

What the code does. The gain is the official log score minus the forecaster's, on count
distributions rebuilt from nine quantiles, summed over cells and divided by
`quakes = sum(y5[k] for k in gain)` (`src/laf/sensitivity.py:343`). The cells include the three
nested windows of every issue and the successive issues of a sequence, so one earthquake is
counted in the divisor once for every cell that contains it. The number test is evaluated cell
by cell, and the reported figure is the share of cells with either tail below 0.025
(`src/laf/sensitivity.py:338-339`; `docs/adr/0015-seismologist-scoring.md:70-73`).

Why a seismologist objects.

- The information gain per earthquake of Rhoades et al. (2011) is defined for rate forecasts
  on disjoint space-time-magnitude bins under a Poisson likelihood. It includes the difference
  of the forecast totals, and it comes with the T-test. The statistic here has overlapping
  cells, a reconstructed distribution and no such test. A CSEP reader will take the number at
  face value and compare it with published values of a different thing.
- The CSEP number test compares the total forecast with the total observed over a testing
  region and period. A per-cell share over dependent cells is a calibration summary. It is
  also nearly empty here: where all nine quantiles are zero (71% of cells), the rebuilt
  distribution gives every forecaster the same tail, so the "test" counts events in cells where
  the quantiles were zero.
- The primary quantity, nats per cell averaged over sequences, is not on a scale seismologists
  use. The draft should give the conversion to gain per event on non-overlapping windows, even
  if only approximately.

What would answer it. Rename the two statistics for what they are, compute the gain on the
registered non-overlapping windows as well, and add the sequence-level number test of concern
3. For the tail of the rebuilt count distribution, the recent discussion of power-law
extrapolation against a probability floor is relevant (Li et al., AoyuX, Section 4.2).

Fix type: text; a small descriptive analysis.

### 9. Prospective arm: the comparison with the official forecast is made after that forecast is public, and has almost no first-day cells

What the manuscript says. "A matched item counts as *on time*, and enters test B, only if that
recorded push preceded the opening of the item's first window." (`manuscript.md:561-563`) "In a
dry run [...] 11 versions were on time: none of 3 first versions, none of 3 at one day, 2 of 3
at three days, 3 of 5 at seven, 3 of 4 at fourteen and 3 of 6 at twenty-eight."
(`manuscript.md:571-574`) "the official probability has a median of 8.4% in the first day and
0.3% after day 7" (`manuscript.md:614-615`).

Why a seismologist objects.

- The value of an aftershock forecast, and the difficulty of making one, is in the first hours
  and days, when the rate is highest and the catalog least complete. The only comparison free
  of contamination will consist mostly of cells a week or more after an M5 event, where the
  official probability is a few tenths of a percent and "at or below 0.001 in 15% of the
  primary test's cells" (`manuscript.md:419-420`). In those cells both forecasters sit at or
  near the clip and the score difference measures the clip.
- The matched forecast is always produced after the official version is published. The draft
  says the catalog fetched at detection can be later than the official one
  (`manuscript.md:267-269`). It should also say that which versions are on time depends on how
  long before its window start USGS posts a version, a property of the official system that
  may go with model variant and analyst involvement.
- The strict item, whose windows open after detection, is compared with the baselines only
  (`manuscript.md:554-556`). For Reasenberg-Jones products this loses a comparison that seems
  available: the product publishes its parameters (a, b, p, c, `aSigma`, `magMain`), so the
  official model's probability for any other window can be recomputed from the sealed product
  with `forecast.rj_mixture`. That would give an on-time comparison with the official model
  that includes first-day cells. It is a recomputation and not the published number, and it
  would have to be labeled so; whether the product's `aSigma` fully describes the official
  predictive distribution is not verified.

What would answer it. Report the latency from the official creation time to the sealed answer,
by slot. Add the recomputed official Reasenberg-Jones forecast on the strict windows as an
exploratory analysis (deviation; outcome-blind if defined before the gates open). State in the
abstract plan that the prospective comparison covers late cells.

Fix type: text; one new analysis (deviation).

### 10. What an agency may conclude from "non-inferior" is narrower than the pre-written sentences

What the manuscript says. If the primary test is supported and the controls behave: "the
primary model is non-inferior to the official forecast at the margin, on moderate sequences"
(`manuscript.md:53-54`). On the margin: "It is not symmetric: it admits a threefold
under-forecast and rejects a threefold over-forecast." (`manuscript.md:464-465`)

Why a seismologist objects. An agency reader needs the following in the same breath, and the
planned sentences carry only "moderate sequences".

- The quantity is one number per window, the probability of at least one M≥5 event. Nothing
  is shown about expected numbers, the spatial distribution, larger magnitudes or the year
  window, all of which the official product delivers.
- The errors are not equally costly. For hazard, stating a third of the right probability
  before a damaging successor is the error that matters, and the margin admits it. The
  protocol reports that in development the primary model stated "a fifth of it at the median"
  (`docs/preregistration-v2.md:253`). Any sentence that says "non-inferior" should be followed
  by the model's median ratio to the official probability and by its score on the cells with an
  event.
- The tested model cannot be used. "The primary model is withdrawn by its vendor in April 2027.
  Its answers are archived, but they cannot be regenerated." (`manuscript.md:801-802`) A result
  about one snapshot of one model says little about the next one, and the study has no evidence
  on stability across model versions.
- Nothing is shown about operation: latency, failures, the invalid-answer rate under load, or
  what happens in a large sequence with thousands of events, which is development data here.
- If the generic model also passes, as the draft expects, the plain reading is that the test
  could not separate a language model from a table of generic parameters. The draft says this.
  It should also say that such a table is public and may be in the training data, so that
  "within the margin" could mean recitation of the Reasenberg-Jones formula with generic
  values. That is knowledge, and it is not forecasting skill. Item 4 of concern 1 would show it.

Contamination, for the same reader. The mainshocks of the retrospective arm postdate the
documented cutoff, and for unremarkable M5 events there is little later text to leak, so I
agree the risk is small for this population. That argument does not carry to large events,
which is one more reason not to generalize. The prompt gives the place name and date
(`prompts/user_context.txt:2-3`), so recall is possible wherever the cutoff is wrong.

Fix type: text only.

### 11. The negative controls and the "rule of thumb" are not reference forecasts a seismologist would choose; two baselines are described incompletely

What the manuscript says. "*Rule of thumb.* The number of M≥5 events so far, extended with an
Omori decay with *p* = 1 and *c* = 0.05 days, Poisson counts, and a Gutenberg–Richter *b* of 1
for the other magnitudes." (`manuscript.md:353-355`) "The contrast with the rule of thumb is
the one analysis with power, and its meaning is limited, because the rule of thumb states a
probability of zero in almost every cell." (`manuscript.md:531-533`) "*RJ refit.*
Maximum-likelihood Omori–Utsu parameters from the M≥4.95 events of the sequence"
(`manuscript.md:360-361`).

Why a seismologist objects.

- No seismologist's rule of thumb gives a probability of exactly zero after an M5 earthquake.
  The rules in use are Båth's law (the largest aftershock is about 1.2 units below the
  mainshock; Shcherbakov and Turcotte 2004 for a modern form) and the foreshock rule of Jones
  (1985), a few percent for an equal or larger event within days. The second is nearly the
  constant control. The one analysis with power is thus a contrast with a forecaster nobody
  would field, and the draft half says so. Calling it a "persistence forecast" would be
  accurate.
- The constant 0.041 is "the share of scored development cells with an M≥5 earthquake"
  (`manuscript.md:488`), from sequences that included the large ones. A constant per window
  length from the literature, or a Båth-law forecast, would be a control with a seismological
  meaning. Either can be added as exploratory, outcome-blind.
- The code of the RJ refit has choices the text omits (`src/laf/forecast.py:112-155`): c is
  bounded to [1e-4, 2] days and p to [0.5, 2]; b is 1.0 unless at least 50 events are
  available; only the uncertainty of the productivity is carried into the forecast, with p and
  c at their estimates; and the fitted rate of M≥4.95 events is used as the rate of M≥5
  (`a = lnk / math.log(10) - b * (mag_main - M5)  # rate of M >= 5 is K`,
  `src/laf/forecast.py:154`), which is exact only if catalog magnitudes are binned at 0.1.
  The fit follows Ogata (1983), which should be cited (from memory, not verified).
- The rule of thumb counts events after the mainshock and excludes it
  (`ev = ev[(ev["t_days"] > 0) & (ev["id"] != c["sequence_id"])]`, `src/laf/analysis.py:114`).
  "The number of M≥5 events so far" reads as if the mainshock were counted.

Fix type: text; optional exploratory baselines (deviation).

## 3. Minor concerns

1. `manuscript.md:82-83`: "with generic parameters by tectonic region that are updated as a
   sequence unfolds [@Page_2016; @Hardebeck_2019]". It is the productivity that is updated; b,
   p and c usually stay generic (USGS background page, Section 4.2). Hardebeck et al. (2019)
   is the source of the California values and does not support the updating.
2. `manuscript.md:87`: "Both are simple, well understood and hard to beat." The sentences
   that follow are about ETAS and machine learning. For the Reasenberg-Jones product the
   nearest evidence points the other way: the search summary of van der Elst et al. (2022)
   says a retrospective comparison found ETAS "a substantial improvement" over it. Say which
   model is hard to beat by what.
3. `manuscript.md:90-91`: "gains over ETAS or the operational forecast are only now being
   reported for models trained for the task [@Xiong_2026; @Zhu_2026]". Both are preprints.
   Earlier peer-reviewed comparisons of trained models with ETAS exist (Zlydenko et al. 2023,
   whose result I recall as a gain, from memory; Stockman et al. 2023, already in
   `references.bib` and uncited, whose result I did not check). "Only now" needs checking
   against them.
4. `manuscript.md:117-118`: "most moderate mainshocks have no large aftershock at all". Define
   "large" and cite Båth's law or the generic probabilities.
5. `manuscript.md:113-115`: the second problem ("hindsight in the data") has no citation.
   Omi et al. (2016) tested automatic aftershock forecasts on a real-time catalog against the
   final one and is the direct precedent; Omi et al. (2013) is in `references.bib`, uncited.
6. Short-term incompleteness is central to Section 2.4 and to the sixth gap, and no source is
   cited for it. `references.bib` holds Helmstetter_2006, Hainzl_2016 and Mizrahi_2021,
   uncited. Page et al. (2016) is the source of the operational formula.
7. `manuscript.md:205`: the Wells and Coppersmith regression is for continental crustal
   earthquakes. It is applied here to subduction and intermediate-depth events. One sentence.
8. `manuscript.md:224-225`: the secondary set (M4.0 to 4.9 mainshocks) has a target, M≥5, that
   is always larger than the mainshock. Say that this is a foreshock probability outright.
9. `manuscript.md:234`: "I used the day, week and month windows." Give the reason for dropping
   the year window (the study's calendar, presumably).
10. `manuscript.md:386`: "M≥5 counts are still revised for weeks". Give the evidence (the
    development sequences in `docs/research/data-availability.md` section 6 would do) or a
    source.
11. `manuscript.md:616-617`: region strata by place name (Alaska; Marianas; elsewhere). The
    reference model is keyed on tectonic regime. Strata by the Garcia class of the epicenter
    and by depth class would line up with what the comparator does. Both use no outcome.
12. `manuscript.md:369-374`: the forecast of the legacy ETAS model at M≥5 depends on the
    minimum simulated magnitude, a rule that changed during the study period
    (`docs/adr/0010-etas-refit.md:58-67`). One sentence in Section 2.6.
13. `manuscript.md:731`: 19 mainshocks have a body-wave magnitude. The generic model takes
    the preferred magnitude as it comes. An mb of 5.0 and an Mw of 5.0 are different sizes of
    earthquake for a productivity law. State it under "Population".
14. Terminology: the draft says "aftershock" for the M≥5 target and "earthquake" in the
    prompt (`prompts/v3/system_A.txt:3-4`). Since the target can exceed the mainshock,
    "earthquake in the forecast region" is the accurate term throughout Section 2.7.
15. The paraphrased system prompt calls every mainshock "a large earthquake"
    (`prompts/v3/system_B.txt:2`), for M5.0 events. It is frozen; mention it where the
    paraphrase result is discussed.
16. Blindness hygiene. `tests/golden/oaf_nc75382936_1791991293434.json` is the full product of
    a confirmatory candidate and is tracked in the public tree. Its `observations` block holds
    event counts that bound that sequence's outcomes in earlier windows. A search of `tests/`
    for another string printed the head of that file in my session, so I saw two of its
    counts; I do not repeat them and used only the model block above. The file belongs in the
    list of prior exposures in Supplement S1, and agents working in the repository will meet
    it.
17. Data citation. The manuscript should cite ComCat and the OAF product archive as data
    sources with their identifiers in the reference list, not only in the availability
    statement (`manuscript.md:818-820`).

## 4. Citation check

### 4.1 Citations in the draft

| Citation and use | Finding |
|---|---|
| `van_der_Elst_2022`, for "USGS also issues ETAS-based forecasts" (`manuscript.md:85`) and "its public forecasts are evaluated in" (`manuscript.md:365`) | Right source. A search summary of the abstract says the public Puerto Rico forecast was an automated Reasenberg-Jones forecast at first and ETAS from 11 January 2020, evaluated prospectively. The project's own notes mark the paper "Not read" (`docs/research/novelty-and-literature.md`, section E). It is the closest precedent for scoring the public forecast and should be read before submission. Full text not read by me either. |
| `Barall_2025`, the operational code | A USGS software page with the title "Operational Aftershock Forecasting" exists (search result). The DOI in `references.bib` is not verified. The entry should carry the commit the port follows (`08a274bd`, `docs/adr/0009-generic-rj-parameters.md:15`). |
| `Page_2016`, generic parameters, completeness, spread of productivity | Right source for all three. The mainshock magnitude range of its fit is not stated in the draft and I could not verify it (concern 3). |
| `Hardebeck_2019` at `manuscript.md:83` | Weak for "updated as a sequence unfolds" (minor 1). Right source for California parameters, which the draft does not otherwise mention although the port has California special regions. |
| `Michael_2020`, `Hardebeck_2024` | Right sources for the product. Neither is cited for how the automatic system works, which is what Section 2.3 lacks. |
| `Reasenberg_1989`, `Reasenberg_1994`, `Utsu_1995`, `Ogata_1988`, `Garcia_2012`, `Wells_1994` | Correct. The Wells-Coppersmith coefficients in the code (-2.44, 0.59) are those of subsurface rupture length for all slip types (from memory, not verified against the paper). |
| `Stockman_2024` | Described correctly. The project's notes say it is accepted at TMLR; the entry is still an arXiv `@misc`. |
| `DeVries_2018`, `Mignan_2019` | Described correctly. |
| `Xiong_2026`, `Zhu_2026` | Preprints carrying the claim "gains [...] are only now being reported" (minor 3). Weak. |
| `Zechar_2010`, `Savran_2022`, `Rhoades_2011` | Right sources; the statistics computed differ from theirs (concern 8). |
| `Serafini_2022`, `Brehmer_2023` | Appropriate for a proper score of a rare binary event. |
| `Nandan_2019` at `manuscript.md:412` | Its abstract is about forecasting the full distribution of numbers against a Poisson mean. It is a loose fit for "counts carry information that the probability of at least one event discards", and the draft says it was cited from the abstract only. |
| `Schorlemmer_2007`, `Schorlemmer_2018`, `Jordan_2011` | Appropriate for prospective testing. |
| Uncited seismology entries in `references.bib`: `Helmstetter_2006`, `Hainzl_2016`, `Mizrahi_2021`, `Woessner_2005`, `Omi_2013`, `Savran_2020`, `Mizrahi_2024`, `Brehmer_2024`, `Stockman_2023`, `Schneider_2024` | Several belong in Sections 1 and 2.4 (minors 5 and 6). |

### 4.2 Related work a seismologist will expect

"Verified" means a search result in this session showed the work with the details given.
Otherwise the entry is marked "from memory, not verified".

| Work | Why it belongs | Mark |
|---|---|---|
| Jones, L. M. (1985). Foreshocks and time-dependent earthquake hazard assessment in southern California. BSSA 75(6), 1669–1679. [doi:10.1785/BSSA0750061669](https://doi.org/10.1785/BSSA0750061669) | The probability of an equal or larger event after a moderate earthquake, within 5 days and 10 km: the target of 61 of the 89 sequences | verified |
| Felzer, K. R., Abercrombie, R. E., and Ekström, G. (2004). A common origin for aftershocks, foreshocks, and multiplets. BSSA 94(1), 88–98. [doi:10.1785/0120030069](https://doi.org/10.1785/0120030069) | Doublets and foreshocks as one triggering process; supports scoring a successor larger than the mainshock with an aftershock model | verified |
| Shcherbakov, R., and Turcotte, D. L. (2004). A modified form of Båth's law. BSSA 94(5), 1968–1975 | The rule of thumb for the largest aftershock | verified (DOI not shown) |
| Båth, M. (1965). Lateral inhomogeneities of the upper mantle. Tectonophysics 2, 483–514 | Original statement of Båth's law | from memory, not verified |
| Gardner, J. K., and Knopoff, L. (1974). Is the sequence of earthquakes in Southern California, with aftershocks removed, Poissonian? BSSA | Window declustering, against which the exclusion rule should be compared | verified (title and year; volume and pages not shown) |
| Zaliapin, I., and Ben-Zion, Y. (2013). Earthquake clusters in southern California I: Identification and stability. JGR Solid Earth 118, 2847–2864. [doi:10.1002/jgrb.50179](https://doi.org/10.1002/jgrb.50179) | Nearest-neighbor declustering | verified |
| McGuire, J. J., Boettcher, M. S., and Jordan, T. H. (2005). Foreshock sequences and short-term earthquake predictability on East Pacific Rise transform faults. Nature 434, 457–461. [doi:10.1038/nature03377](https://doi.org/10.1038/nature03377) | Oceanic transform sequences depart from aftershock-model behavior; relevant if the events off Oregon are on the Blanco transform | verified |
| Dascher-Cousineau, K., Brodsky, E. E., Lay, T., and Goebel, T. H. W. (2020). What controls variations in aftershock productivity? JGR Solid Earth 125(2). [doi:10.1029/2019JB018111](https://doi.org/10.1029/2019JB018111) | Depth and setting track productivity; the comparator does not use depth | verified |
| van der Elst, N. J., and Page, M. T. (2018). Nonparametric aftershock forecasts based on similar sequences in the past. SRL 89(1), 145–152. [doi:10.1785/0220170155](https://doi.org/10.1785/0220170155) | A forecast drawn from similar past sequences, the closest statistical analogue of what a language model may be doing | verified |
| Omi, T., Ogata, Y., Shiomi, K., Enescu, B., Sawazaki, K., and Aihara, K. (2016). Automatic aftershock forecasting: A test using real-time seismicity data in Japan. BSSA. [doi:10.1785/0120160100](https://doi.org/10.1785/0120160100) | Precedent for testing forecasts on the catalog as it stood in real time | verified |
| Lippiello, E., Petrillo, G., Godano, C., Tramelli, A., Papadimitriou, E., and Karakostas, V. (2019). Forecasting of the first hour aftershocks by means of the perceived magnitude. Nature Communications. [doi:10.1038/s41467-019-10763-3](https://doi.org/10.1038/s41467-019-10763-3) | Forecasting in the first hour under incompleteness, the cells the prospective arm loses | verified |
| Gerstenberger, M. C., Wiemer, S., Jones, L. M., and Reasenberg, P. A. (2005). Real-time forecasts of tomorrow's earthquakes in California. Nature 435, 328–331 ([PubMed 15902254](https://pubmed.ncbi.nlm.nih.gov/15902254/)) | The first operational short-term forecast built on Reasenberg-Jones | verified (title, authors, year; volume and pages from memory) |
| Bondár, I., Myers, S. C., Engdahl, E. R., and Bergman, E. A. (2004). Epicentre accuracy based on seismic network criteria. GJI 156(3), 483–496. [doi:10.1111/j.1365-246X.2004.02070.x](https://doi.org/10.1111/j.1365-246X.2004.02070.x) | Source for "the order of the location uncertainty of events located teleseismically" (`manuscript.md:770`) | verified |
| "Revising the Seismic Ground Truth Reference Event Identification Criteria", Seismica, [article 1536](https://seismica.library.mcgill.ca/article/view/1536) | A recent source in the target journal for the same point | verified (title and venue; authors and year not shown) |
| Werner, M. J., and Sornette, D. (2008). Magnitude uncertainties impact seismic rate estimates, forecasts, and predictability experiments. JGR. [doi:10.1029/2007JB005427](https://doi.org/10.1029/2007JB005427) | Magnitude noise at a threshold, for concern 5 | verified |
| Bayona, J. A., Serafini, F., Silva, F., Iturrieta, P., Savran, W. H., Herrmann, M., Marzocchi, W., Maechling, P. J., and Werner, M. J. (2026). Select earthquake forecasting models demonstrate consistency with prospective decadal observations in California. Nature Communications. [doi:10.1038/s41467-026-76243-7](https://doi.org/10.1038/s41467-026-76243-7) | The current state of prospective CSEP testing of operational-type models | verified |
| Li, J., Zhang, Q., and Sornette, D. (2026). Design and implementation of a 25-yr pseudoprospective earthquake forecasting experiment in China (AoyuX). SRL. [doi:10.1785/0220260090](https://doi.org/10.1785/0220260090) | Log scores of count distributions with heavy tails: power-law extrapolation against a probability floor, the choice made in Section 2.7 | verified |
| Zlydenko, O., and others (2023). A neural encoder for earthquake rate forecasting. Scientific Reports. [doi:10.1038/s41598-023-38033-9](https://doi.org/10.1038/s41598-023-38033-9) | An earlier trained model compared with ETAS (minor 3) | verified (existence; its result from memory) |
| Schneider, M., and others. Evaluating the forecasting performance of U.S. Geological Survey aftershock forecasts. SSA meeting abstract ([link](https://seismosoc.secure-platform.com/a/gallery/rounds/43/details/12304)); and a 2025 poster ([link](https://hazards.colorado.edu/uploads/poster_session/Schneider_2025NHWPoster.pdf)) | A USGS evaluation of the operational system over many sequences. The poster's summary says accuracy improves when parameters are fitted to the ongoing aftershocks, which bears on concern 1. Not peer reviewed | verified (as abstract and poster; coauthors not shown) |
| USGS, Aftershock Forecast Scientific Background, [earthquake.usgs.gov/data/oaf/background.php](https://earthquake.usgs.gov/data/oaf/background.php) | The agency's own description of the generic, sequence-specific and Bayesian models | verified (search summary of the page) |
| Ogata, Y. (1983). Estimation of the parameters in the modified Omori formula for aftershock frequencies by the maximum likelihood procedure. J. Phys. Earth 31, 115–124 | The method of the RJ refit (`src/laf/forecast.py:115`) | from memory, not verified |
| Kagan, Y. Y. (2004). Short-term properties of earthquake catalogs and models of earthquake source. BSSA 94, 1207–1228 | Short-term incompleteness after large events | from memory, not verified |
| Reasenberg, P. A. (1999). Foreshock occurrence before large earthquakes. JGR 104, 4755–4768 | Global foreshock rates | from memory, not verified |
| Taroni, M., and others (2018). Prospective CSEP evaluation of 1-day, 3-month, and 5-yr earthquake forecasts for Italy. SRL 89 | Prospective tests of short-term forecasts | from memory, not verified |
| Milner, K. R., and others (2020). Operational earthquake forecasting during the 2019 Ridgecrest, California, earthquake sequence with the UCERF3-ETAS model. SRL 91 | The other USGS operational forecast model; companion of `Savran_2020` | from memory, not verified |
| U.S. Geological Survey, ANSS Comprehensive Earthquake Catalog (ComCat), doi:10.5066/F7MS3QZH | Data citation | from memory, not verified |

## 5. Text fixes, verbatim

Each is safe in the sense that it changes no method. Bracketed [TBD] items need a count that I
could not make.

1. `manuscript.md:82-83`
   - Old: "with generic parameters by tectonic region that are updated as a sequence unfolds [@Page_2016; @Hardebeck_2019]."
   - New: "with generic parameters by tectonic region [@Page_2016; @Hardebeck_2019]; as a sequence unfolds, its productivity is updated from the aftershocks recorded above the completeness magnitude, while the other parameters usually stay generic [@Page_2016]."

2. `manuscript.md:232-233`
   - Old: "Each OAF product version gives, for a circle around the mainshock and for windows of a day, a week, a month and a year,"
   - New: "Each OAF product version gives, for a circle that USGS sets for the sequence [TBD: the rule and its source; the radius is 10 km at 448 of the primary set's 472 issue times] and for windows of a day, a week, a month and a year,"

3. `manuscript.md:254-257`
   - Old: "As a check, each official ETAS and RJ product records how many events above several magnitudes it had fetched. On 194 of the 195 candidates the rebuilt catalog reproduces those counts exactly in 99.05% of 23,264 checks, against 96.85% for the catalog as it stands today."
   - New: "As a check, each official ETAS and RJ product records how many events above several magnitudes it had fetched. On 194 of the 195 candidates the catalog rebuilt at each product's creation time reproduces those counts exactly in 99.05% of 23,264 checks, against 96.85% for the catalog as it stands today. The forecasters' catalog is rebuilt at the information cutoff, which is earlier than the creation time where a product's windows start before it was created [TBD: at how many of the 472 issue times, and by how much]; the check does not cover that difference."

4. `manuscript.md:262-263`
   - Old: "Events that existed at the time and were later deleted cannot be rebuilt."
   - New: "Events that existed at the time and were later deleted cannot be rebuilt, and neither can events that have since been revised below M3.0 or relocated outside the catalog query, which reaches 1.5 times the circle."

5. `manuscript.md:269-272`
   - Old: "And the prompt lists the catalog from M3 without saying where it is complete: the regional completeness magnitude of the official model is 3.5 for 47 of the primary set's 89 sequences, 4.6 for 39 and 3.0 for 3, so for 86 of them the absence of small events from the list is not evidence of quiet, and the model is not told."
   - New: "And the prompt lists the catalog from M3 without saying where it is complete: the completeness magnitude that the operational code assigns to the region is 3.5 for 47 of the primary set's 89 sequences, 4.6 for 39 and 3.0 for 3, so for 86 of them the absence of small events from the list is not evidence of quiet, and the model is not told. The completeness magnitude that each product states can differ from that regional value. Where it is below 3.0 [TBD: number of sequences and cells], the official model was fitted on events that no other forecaster was given; where it is above 3.0, the prompt lists events that the official model did not use."

6. `manuscript.md:351`
   - Old: "Four statistical forecasts were computed for every cell from the same catalog the LLMs saw."
   - New: "Four statistical forecasts were computed for every cell from the same catalog the LLMs saw. None of them is fitted to the events below M5: the rule of thumb and the RJ refit read only events of M≥5, the generic RJ forecast reads none, and the ETAS refit, where the official product is an RJ product, reads the smaller events only as parents in its simulated catalogs."

7. `manuscript.md:353`
   - Old: "The number of M≥5 events so far, extended with an Omori decay"
   - New: "The number of M≥5 events in the circle since the mainshock, the mainshock itself not counted, extended with an Omori decay"

8. `manuscript.md:368-369`
   - Old: "It is refitted at each issue on the as-of catalog and forecast with 10,000 simulated catalogs."
   - New: "It is refitted at each issue on the as-of catalog and forecast with 10,000 simulated catalogs. Its completeness magnitude and b-value are those of the official product where that is an ETAS product; where it is an RJ product (463 of the primary set's 472 issue times) they are 4.95 and 1, so only events of M≥4.95 enter the fit."

9. `manuscript.md:388`
   - Old: "the target is then a doublet or foreshock probability more than an aftershock one."
   - New: "the target is then a doublet or foreshock probability more than an aftershock one [TBD: cite Jones 1985 and @Reasenberg_1989]."

10. `manuscript.md:631-632`
    - Old: "and the information gain per earthquake [@Rhoades_2011]."
    - New: "and the log-score gain over the official forecast per counted earthquake, after the information gain per earthquake of @Rhoades_2011; it differs from theirs in that an earthquake inside several nested windows or successive issues is counted once in each, and in that the count distributions are rebuilt from nine quantiles."

11. `manuscript.md:630-631`
    - Old: "the number test of the Collaboratory for the Study of Earthquake Predictability (CSEP) [@Zechar_2010; @Savran_2022],"
    - New: "the share of cells in which the observed count falls in either 2.5% tail of the forecast distribution, the cell-level analogue of the number test of the Collaboratory for the Study of Earthquake Predictability (CSEP) [@Zechar_2010; @Savran_2022],"

12. `manuscript.md:773-774`
    - Old: "Every forecaster is scored on the same outcome, so this adds noise, which the radius analyses bound."
    - New: "Every forecaster is scored on the same outcome, so this adds noise to the outcome; it can also bias a forecast whose parameters were fitted on larger aftershock zones. The radius analyses show how far the result depends on the circle. They do not bound the effect, because no forecaster stated a probability for the other circles."

13. `manuscript.md:90-91`
    - Old: "and gains over ETAS or the operational forecast are only now being reported for models trained for the task [@Xiong_2026; @Zhu_2026]."
    - New: "and gains over ETAS or the operational forecast have been reported for models trained for the task, so far mostly in preprints [@Xiong_2026; @Zhu_2026]."

## 6. What I did not cover

- I ran no code and opened nothing under `data/` or `runs/`. Every count quoted from the
  manuscript (89, 472, 463, 448, 76, 61, 23 and the like) is taken as written.
- I did not read `docs/reviews/` or `docs/proposals/`.
- The statistics of the test (the bootstrap-t bound, the size and power simulations, the
  hierarchical model, the handling of invalid answers), the language-model settings, the
  time-stamp evidence and the budget rules are outside this report. I read them only as far as
  the seismology needed.
- Of the protocol I read sections 1, 2, 4 and 5 and searched the rest; of the decision records
  I read 0002, 0003, 0004, 0009, 0010, 0011, 0013 (in part) and 0015. I did not read 0014,
  0016, 0017 or 0018, the freeze runbook or the deviations log beyond the supplement's summary.
- Of the code I read `forecast.py`, `generic_rj.py`, `oaf.py`, `tables.py`, `asof.py`,
  `catalog.py`, `items.py`, `scoring.py`, and parts of `etas.py`, `analysis.py`,
  `sensitivity.py`, `countdist.py`, `e3.py`, `prospective.py` and `usgs.py`. I did not read
  the live detector, the confirmatory analysis or the outcome code.
- I did not compare the port with the USGS Java code, and I did not read the reference files
  of the operational code, which are under `data/`.
- I read no cited paper in full. Statements about Page et al. (2016), van der Elst et al.
  (2022), Jones (1985) and the USGS background page rest on search summaries, as marked. The
  mainshock range of the generic parameters, the rule by which USGS sets the forecast circle
  and chooses among its model variants, and the Gardner-Knopoff window sizes are not verified.
- The literature search was a targeted check of the points above, not a systematic review.
