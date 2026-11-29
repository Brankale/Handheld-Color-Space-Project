# Game Boy Advance panel manufacturers

## Index

- [Introduction](#introduction)
- [Evidence on Sharp and Panasonic displays](#evidence-on-sharp-and-panasonic-displays)
- [Board revisions and connectors](#board-revisions-and-connectors)
- [Shell colours and regional editions](#shell-colours-and-regional-editions)
- [Serial numbers and dating limits](#serial-numbers-and-dating-limits)
- [Conclusions and chronological recap](#conclusions-and-chronological-recap)
- [References](#references)

## Introduction

Online information about **Sharp and Panasonic displays in the Game Boy Advance AGB-001** is fragmented, making the overall picture unclear. This article brings those sources together to identify characteristics that can help assign display measurements to either supplier. Replacement displays are outside its scope.

For example, **40-pin = Sharp and 32-pin = Panasonic** is a claim to verify, not an assumed rule.

Evidence is assessed per claim:

- **High:** directly documented observations or primary records.
- **Medium:** secondary reporting or interpretations with limitations.
- **Low:** recollections and uncontrolled comparisons.
- **Unverified:** required evidence is missing.

A source's reliability for one claim does not establish its reliability for another.

## Evidence on Sharp and Panasonic displays

### Supplier reporting and the Black/Orange claim

**Nintendo World Report (NWR), 3 August 2001** ([R1](#r1)), reports that Sharp was supplying GBA LCDs and that Panasonic had already shipped samples to help meet demand. Nintendo reportedly expected approximately **5%** of the **24-25 million** GBAs shipped by **31 March 2002** to contain Panasonic screens.

This is **Medium-reliability contemporary supplier reporting**, not a supplier contract or an audited shipment result. The ~5% figure is a **forecast**: it implies roughly 1.2-1.25 million units if achieved, but does not establish actual volumes or a connector type.

Nintendo's historical regional sales workbook ([R17](#r17)) records **18.16 million cumulative GBA hardware units through 31 March 2002**, below that forecast. These are Nintendo's consolidated unit sales, not a count of purchases by end users. Neither source identifies individual panels or serial ranges; the regional figures and serial comparison are examined below.

**Oliver Dean's GameFAQs hardware FAQ**, listed as updated on **27 March 2003** ([R2](#r2)), attributes improved screens to Matsushita (aka Panasonic). It describes Black and Orange units as guaranteed to have them, with other colours receiving them sometimes, and claims improved sharpness and appearance with an Afterburner frontlight modification.

The FAQ is **Low reliability for manufacturer identification**: it supplies no panel markings, teardown evidence, regional boundaries, or measurement method.

**Retrogameboards, February 2024** ([R3](#r3)), revisits these sources and recalls magazine coverage of brighter displays starting with Black units, tentatively associating their European launch with **April 2002**. That recollection is **Low reliability for dating** and explicitly uncertain.

### Screen appearance and colour reproduction

The **40-pin and 32-pin labels describe the LCD connector**, not a manufacturer. Their relationship to motherboard revisions is examined in the next section.

The Reddit thread **"Why was the original model GBA's screen so dark?"** ([R7](#r7)) asks why the GBA appears darker than the GBC even without considering a backlight. Its text was supplied by the contributor after direct Reddit access failed; the following summarizes that supplied text, not an independently retrieved copy.

- **r1ggles** reports comparing more than twenty systems, finding clearer, brighter 40-pin screens and darker, warmer-tinted 32-pin screens. Different responses when rotated against a polarized LCD are attributed to different polarizers: optical layers that select the light's polarization. The supplied text includes a comparison-photo link, but that URL returned **404** when checked, so the photograph could not be examined.
- **delphiprogrammer** reports greater reflectivity on a powered-off GBC beside a GBA under the same light, suggesting pixel density or polarizers as possible causes.
- Other comments propose pixel density, pixel gaps, TFT structures and the readability of more detailed graphics as explanations. These are **Unverified causal hypotheses**, not measured panel properties. The TN/IPS explanation in particular is not treated as an authoritative description of electrode geometry or light transmission.

These are **Low-reliability visual observations**, useful leads but not proof of their cause or supplier. The supplied text provides no verified panel markings, measurements, or complete inventory linking each tested unit to its connector. The GBC comparison also does not isolate differences between GBA suppliers.

The June 2024 Retrogameboards thread ([R6](#r6)) quotes the same r1ggles account: it is **not independent corroboration**. It also links power-consumption testing ([R15](#r15)); this is a lead, not independently verified measurements here.

**Gamma** describes the relationship between input level and displayed luminance; **colour primaries** describe the red, green and blue colours a panel can produce. Neither is determined by perceived brightness alone.

The text of **"GBA vs GBA color difference - follow up post"** ([R8](#r8)) was also supplied by the contributor after direct access failed. The contributor clarified that the comparison distinguishes **three GBA units**: Glacier and Indigo have the washed-out appearance, while the **opaque Midnight Blue Toys"R"Us edition**, called simply "blue" in the post, has more vibrant, darker colours. Blue and Indigo must not be treated as the same unit. The Pokemon Blue logo is used as an example; an older panel or a fault is proposed, not established.

In the supplied comments, **Tractorface123 reports `02 3-2` for the Indigo and `02 4-2` for the Glacier**. These markings are important context for the comparison; their hardware meaning is discussed below. ElectricMouseOG's separate `03 1-2` example describes their own console, not either of those two units.

Pokefan531 initially assumes that the blue unit is a later revision and proposes Sharp for `0`-starting markings and Panasonic for `1`-starting markings. **No board marking is supplied for the Midnight Blue unit**, so that assumption cannot be tested using the Indigo and Glacier markings. The comment also suggests comparing red and yellow palettes to investigate colour differences separately from gamma; no results of that proposed test are included in the supplied text.

This is **Low-reliability evidence of visual variation**, with **Unverified supplier attribution**. No photographs accompanied the supplied text, and lighting, viewing geometry, adjustments, ageing and original panel/board pairing are not established. The observations do not distinguish different panel models from different condition or calibration of otherwise similar screens.

The Libretro discussion ([R9](#r9)) contains more detailed colour observations:

- In post 244, Pokefan531 identifies his measured AGB-001 as Sharp, 40-pin, with a rear board marking of `02`. However, the explanation relies on the connector/board association rather than a photographed supplier identifier. **The manufacturer's identity remains Unverified**, even though the reported unit type is useful context.
- Post 279 reports unit-to-unit variation in white balance and gamma, including within an attributed manufacturer/type. It describes darker gamma, reaching about 4.0 under overhead illumination, on screens attributed to Panasonic.
- Post 328 describes an attributed Panasonic AGS-001 screen with slightly warmer red/green, wider blue approaching BT.2020, and darker gamma than the attributed Sharp screen. These are **Medium-reliability reports about the tested samples**, with unresolved supplier attribution and measurement geometry; they are not measurements of a verified Panasonic AGB-001.

The SP observations are included only to explain the origin and limits of the supplier hypothesis, not to extend this article's hardware scope. The attribution of Panasonic to every 32-pin screen is an assumption in the discussion, not an independently established identification.

Reflective-screen measurements also depend on illumination spectrum and angle, viewing geometry, screen layers, ageing, and adjustment of the display-drive potentiometer.

The local [40-pin AGB-001 measurement report](./%5B2026-11-16%5D%5BPokefan531%5D/measurements/README.md) documents a ColorMunki Photo spectrophotometer and a screen protector left in place. All five Pokefan531 AGB-001 measurement reports record **AGB-CPU-02 and Sharp as the probable display manufacturer**. This attribution **does not independently identify the panel supplier**. Consequently, the current evidence does not isolate a manufacturer-specific AGB-001 colour space or establish that all panels from one supplier share the same output.

## Board revisions and connectors

### What the board identifies

`AGB-CPU-xx` is the **motherboard revision**, not the LCD model or the date of a CPU revision's retail introduction. Gekkio's hardware database ([R4](#r4)) records board markings, components, assembly dates and photographs.

The documented early revisions **CPU-01 through CPU-04 use 40-pin LCD connections**; **CPU-10 uses 32 pins**. No CPU-05 through CPU-09 appears in the inspected dataset; this does not prove that they never existed.

The board marking visible near the battery-cover latch is useful for connector identification: `0` as the first digit corresponds to the early 40-pin group, and `1` to the 32-pin group in these examples. The illustrated guides ([R10](#r10), [R11](#r11)) corroborate this rule (**Medium**); direct PCB markings and photographs are stronger evidence than a serial-based guess.

Applied to the Reddit comparison introduced above ([R8](#r8)):

| Reported console | Reported marking | Interpretation if accurate and original |
|---|---|---|
| Indigo, washed-out appearance | `02 3-2` | CPU-02 motherboard, expected 40-pin connection |
| Glacier, washed-out appearance | `02 4-2` | CPU-02 motherboard, expected 40-pin connection |
| Midnight Blue Toys"R"Us, more vibrant/darker appearance | Not supplied | Board revision and connector type unknown |

The shared `02` identifies the same reported motherboard revision for the **two washed-out units**; `3-2` and `4-2` are additional board number pairs, **not established manufacture dates or panel-supplier codes**. The visibly different Midnight Blue unit has no reported marking. Consequently, this account demonstrates neither a difference within the same connector category nor a 40-pin versus 32-pin difference. It does not establish any of the three panel manufacturers.

The separately photographed Toys"R"Us serial discussed later is not established as belonging to the Reddit unit; its serial or estimated revision must not be transferred to this comparison.

### Observed revisions and assembly dates

The following are the **17 submissions in the inspected Gekkio export**, not a representative production survey. Dates come from its **Assembly date** field; motherboard and chip manufacture dates are separate. The records are useful evidence for individual units (**High** for recorded markings, **Medium** for decoded dating and wider historical inference).

| Board revision | LCD pins | Earliest / latest recorded assembly week | Samples |
|---|---|---|---:|
| AGB-CPU-01 | 40 | W06/2001 / W10/2001 | 2 |
| AGB-CPU-02 | 40 | W11/2001 / W30/2001 | 4 |
| AGB-CPU-03 | 40 | W49/2001 / W08/2002 | 2 |
| AGB-CPU-04 | 40 | W27/2002 only | 1 |
| AGB-CPU-10 | 32 | W32/2002 / W41/2003 | 8 |

| Submission | Shell colour | Assembly week | Board revision |
|---|---|---|---|
| [AJ10005957](https://gbhwdb.gekkio.fi/consoles/agb/AJ10005957.html) | Indigo | W06/2001 | CPU-01 |
| [AH10045235](https://gbhwdb.gekkio.fi/consoles/agb/AH10045235.html) | Indigo | W10/2001 | CPU-01 |
| [AJ10777586](https://gbhwdb.gekkio.fi/consoles/agb/AJ10777586.html) | Arctic | W11/2001 | CPU-02 |
| [AU50759741-6](https://gbhwdb.gekkio.fi/consoles/agb/AU50759741-6.html) | Indigo | W19/2001 | CPU-02 |
| [AJ12569065](https://gbhwdb.gekkio.fi/consoles/agb/AJ12569065.html) | Glacier | W28/2001 | CPU-02 |
| [AU52407682-6](https://gbhwdb.gekkio.fi/consoles/agb/AU52407682-6.html) | Glacier | W30/2001 | CPU-02 |
| [AU55931008-7](https://gbhwdb.gekkio.fi/consoles/agb/AU55931008-7.html) | Indigo | W49/2001 | CPU-03 |
| [AJ14804298](https://gbhwdb.gekkio.fi/consoles/agb/AJ14804298.html) | Black | W08/2002 | CPU-03 |
| [AJ15529163](https://gbhwdb.gekkio.fi/consoles/agb/AJ15529163.html) | Spice | W27/2002 | CPU-04 |
| [AC16033420](https://gbhwdb.gekkio.fi/consoles/agb/AC16033420.html) | Platinum | W32/2002 | CPU-10 |
| [AU11463067-4](https://gbhwdb.gekkio.fi/consoles/agb/AU11463067-4.html) | Black | W41/2002 | CPU-10 |
| [AU61806447-0](https://gbhwdb.gekkio.fi/consoles/agb/AU61806447-0.html) | Arctic | W42/2002 | CPU-10 |
| [AC17078684](https://gbhwdb.gekkio.fi/consoles/agb/AC17078684.html) | Platinum | W45/2002 | CPU-10 |
| [AJ16889117](https://gbhwdb.gekkio.fi/consoles/agb/AJ16889117.html) | Black | W51/2002 | CPU-10 |
| [Unit #1 (tobiasvl)](https://gbhwdb.gekkio.fi/consoles/agb/tobiasvl-1.html) | Black | W02/2003 | CPU-10 |
| [AH12465671](https://gbhwdb.gekkio.fi/consoles/agb/AH12465671.html) | Gold | W15/2003 | CPU-10 |
| [AJ17234390](https://gbhwdb.gekkio.fi/consoles/agb/AJ17234390.html) | Fuchsia | W41/2003 | CPU-10 |

For example, AJ15529163 was assembled in W27/2002, but its motherboard is dated May 2002. AC16033420 was assembled in W32/2002, while its motherboard is dated July 2002. Mixing those fields would produce a misleading revision timeline.

## Shell colours and regional editions

### Black and Orange

Nintendo's Japanese hardware page ([R5](#r5)) gives **14 December 2001** as the launch date for both Black (`AGB-S-KA(JPN)`) and Orange (`AGB-S-OA(JPN)`) (**High**). This is a Japanese retail date, not a worldwide launch date or a panel-supplier change date. The same page dates Gold and Silver to **27 September 2002**.

The database calls its orange sample **Spice**, not Orange. As documented above, it is CPU-04/40-pin, while Black samples include both CPU-03/40-pin and CPU-10/32-pin.

This matters to the FAQ claim: **if** its Black/Orange Panasonic guarantee is correct and the observed hardware is original, Panasonic cannot be restricted to 32-pin panels. It is a conditional challenge to the exclusive mapping, **not confirmation of a Panasonic 40-pin panel**. Shell colour alone cannot identify a supplier, particularly on reshelled or repaired consoles.

### Two different Toys"R"Us blue editions

| Edition | What the sources establish | Release-date evidence |
|---|---|---|
| Japanese Midnight Blue | Nintendo's archived December 2001 catalogue describes a **translucent** Toys"R"Us-exclusive shell sold in Japan ([R12](#r12), **High**). | Japanese Wikipedia lists **4 October 2001** ([R13](#r13), **Medium**). The cited catalogue detail page does not independently supply that exact date. |
| North American Midnight Blue | Consolevariations describes a **solid/opaque blue** shell with Toys"R"Us branding and US/Canada availability ([R14](#r14), **Medium**). Its Canadian listing shows bilingual packaging. | **Unknown** in the inspected sources. The Japanese date must not be applied to this edition. |

The Canadian packaging identifies `AGB-S-TNBA` and UPC `0 45496 71271 6`; these identify the packaged edition, not the LCD supplier or assembly date. The separate North American listing shows a Mario Kart: Super Circuit bundle. Neither listing establishes an exact retail launch date or that every photographed console and box originally belonged together.

Toys"R"Us operated in Japan as well as North America; the shared retailer and colour name do not make these the same hardware edition.

## Serial numbers and dating limits

### The photographed opaque-blue unit

The serial used in this research comes from the **rear-console photograph in the Canadian Consolevariations listing**, specifically [image 36750](https://cdn.consolevariations.com/36750/p3JR4XP2SNgM5Azqy5pHUqnZo4sYSf-metaNTAxLmpwZw==-.jpg) ([R14](#r14)).

The 480 x 314 image supports reading **`AU542334892`**, written here as **`AU54233489-2`** to distinguish the final check digit (**Medium**, because the label is small). It shows an opaque blue shell and a "Made in China" marking. The smaller release-code text is not clear enough to establish `C/AGB-USA-1`, and no motherboard photograph verifies the board revision.

### What the digits do and do not reveal

The five AU serials with documented trailing digits in the inspected Gekkio records have the form **`AU` + eight digits + one check digit**. All five match this arithmetic:

```text
S = d1 + 3*d2 + d3 + 3*d4 + d5 + 3*d6 + d7 + 3*d8
check digit = (10 - (S mod 10)) mod 10
```

| Eight-digit serial portion | Documented check digit |
|---|---:|
| AU50759741 | 6 |
| AU52407682 | 6 |
| AU55931008 | 7 |
| AU11463067 | 4 |
| AU61806447 | 0 |

For `54233489`, `S = 78`, giving check digit **2**, consistent with the photographed reading. The arithmetic match is **High-reliability, reproducible evidence for these examples**, not official documentation of Nintendo's serial scheme or independent proof of every blurred digit.

The recorded prefixes correlate with release codes:

| Prefix | Release codes observed in the inspected records |
|---|---|
| AJ | AGB-JPN, AGB-JPN-1 |
| AH | C/AGB-JPN, C/AGB-JPN-1 |
| AU | AGB-USA, C/AGB-USA, C/AGB-USA-1 |
| AC | C/AGB-EUR |

These are **Medium-reliability associations in a small dataset**, not an official letter-by-letter decoding. The ideas that `A` denotes the GBA family, `C/` denotes Chinese manufacture, or different leading numeric digits distinguish production streams remain **Unverified**. No verified year/week encoding was found in the numeric serial.

### The earlier Week 40/2001 hypothesis

| Serial | Assembly | Board | Evidence |
|---|---|---|---|
| AU52407682-6 | W30/2001 | CPU-02 | Recorded Gekkio unit |
| **AU54233489-2** | **~W40/2001: unverified estimate** | **CPU-02 or CPU-03: unverified estimate** | Earlier interpolation, not a teardown or decoded date |
| AU55931008-7 | W49/2001 | CPU-03 | Recorded Gekkio unit |

The estimate came from linear interpolation between the two known numeric serials:

```text
30 + ((54233489 - 52407682) / (55931008 - 52407682)) * (49 - 30)
= approximately 39.85
```

It assumes one steadily increasing numbering stream, approximately constant production, comparable serial allocation, and original shell/board pairing. None of those assumptions was established. The CPU-02/03 suggestion merely borrowed the revisions of the neighbouring examples.

**The opaque-blue unit's assembly date, board revision, panel supplier and retail release date therefore remain unknown.** The estimate cannot establish a holiday-2001 launch and is excluded from the dated recap.

### Can serials be compared with sales through 31 March 2002?

**Not as a worldwide counter, but as a conditional regional consistency check.** NWR's 24-25 million is a worldwide shipment forecast; the AU examples have US release codes, and their recorded dates concern assembly. Production, serial allocation, Nintendo's consolidated sales and final retail purchases need not happen at the same time.

Nintendo's workbook ([R17](#r17), **High** for the reported figures) uses units of **ten thousand**. Its annual columns must be added to obtain the cumulative total at the requested date:

| Region | FY ended March 2001 | FY ended March 2002 | Cumulative through March 2002 |
|---|---:|---:|---:|
| Japan | 1.06 million | 4.92 million | **5.98 million** |
| The Americas | 0 | 7.57 million | **7.57 million** |
| Other | 0.01 million | 4.60 million | **4.61 million** |
| Worldwide | **1.07 million** | **17.09 million** | **18.16 million** |

The small pre-launch overseas sales entries are retained as reported, not reinterpreted as retail launches. The Americas figure is a closer comparator for AU than the worldwide total, but is not specifically a US-only or AU-only count.

Raw serial numbers cannot be read as unit totals: `AU55931008` would imply 55.93 million units if counted from zero, already exceeding either worldwide figure. More importantly, the recorded AU serials include both `AU11463067-4` (W41/2002) and `AU61806447-0` (W42/2002). They do not support one simple, contiguous AU counter across all these units.

Differences within the observed AU50-55 million sequence are more informative:

| Recorded interval | Numeric increment | Interpretation |
|---|---:|---|
| AU50759741, W19/2001 -> AU55931008, W49/2001 | **5,171,267** | About 68.3% of the Americas' 7.57 million cumulative sales, **if** increments count individual units in one relevant stream |
| AU52407682, W30/2001 -> AU55931008, W49/2001 | **3,523,326** | About **185,438 serial increments/week** over 19 plotted weeks; not a verified production rate |

Those increments are not obviously incompatible in scale with the regional sales total, but compatibility does not establish consecutive allocation, a starting offset, or coverage of all sold consoles.

For illustration, **assuming** that stream starts at 50,000,000 would make the W49 sample's ordinal approximately **5.93 million**. Extending the W30-W49 rate another 16 weeks to W13/2002 would predict serial **AU58898019**, or approximately **8.90 million** above that assumed offset: about **1.33 million more** than the Americas' reported sales. This is an **Unverified model**, not a dated serial prediction. Unknown offsets, allocation gaps, multiple streams, changing production rates and unsold stock could all affect the comparison.

The sales figures therefore **do not validate the earlier Week 40 estimate**. A useful calibration needs several dated units near March 2002, evidence for each serial stream's allocation rules, and matching regional sales or shipment definitions. Serial ranges also contain no verified supplier identifier, so they cannot test the ~5% Panasonic share. Applying 5% to the actual 18.16 million would give **908,000**, but that is only arithmetic under an unverified share assumption, **not an observed Panasonic total**.

## Conclusions and chronological recap

### What can currently be concluded

- Contemporary reporting supports **Sharp and Panasonic as AGB-001 LCD suppliers**, but does not identify their connector variants.
- **CPU-01 through CPU-04 / 40-pin and CPU-10 / 32-pin** are supported hardware associations in the inspected records. **40-pin = exclusively Sharp and 32-pin = exclusively Panasonic are not established.**
- According to the GameFAQs FAQ ([R2](#r2)), **Black and Orange units had Matsushita/Panasonic displays**, with other colours sometimes receiving them too. This supplier attribution has not been independently verified.
- Reports suggest optical and colour differences between units, but **no controlled comparison of supplier-verified Sharp and Panasonic AGB-001 panels establishes manufacturer-specific colours or all existing supplier/connector combinations**.
- The Reddit comparison reports **CPU-02 markings for the washed-out Indigo and Glacier units**. The more vibrant Midnight Blue Toys"R"Us unit has no reported board marking, so its connector category and supplier remain unknown.
- Regional shell names, serials and sample dates provide context, not a dependable way to identify a panel supplier.
- Nintendo records **18.16 million cumulative units through March 2002**; regional serial increments allow only conditional consistency checks, not a confirmed production counter or Panasonic share.

Resolving the remaining questions requires linked photographs of the console serial, motherboard revision, LCD connector and panel/flex markings; evidence identifying the supplier behind those markings; confirmation that the hardware is original; and comparable measurements of multiple panels under controlled lighting and viewing geometry. Reflectivity, white point, primaries and gamma should be evaluated separately.

### Chronological table

This recap separates **assembly observations**, **retail events**, and **source claims**. To place recorded weeks on a date axis, the diagram uses the Monday of the corresponding ISO week as a plotting convention, **not an exact factory assembly day**.

| Date or observation span | Event / evidence | Meaning and limit |
|---|---|---|
| W06-W10/2001 (5 February-5 March) | CPU-01 / 40-pin samples | First and last observations, not production boundaries |
| W11-W30/2001 (12 March-23 July) | CPU-02 / 40-pin samples | Same limitation |
| 21 March 2001 | Japanese AGB-001 launch | Nintendo retail date |
| 3 August 2001 | NWR reports Panasonic samples already shipped | Report date; sample shipment happened by then, retail start unknown |
| 4 October 2001 | Japanese translucent Midnight Blue | Secondary-source date; not the opaque North American edition |
| W49/2001-W08/2002 (3 December-18 February) | CPU-03 / 40-pin samples | Observation span |
| 14 December 2001 | Japanese Black and Orange launch | Does not identify their panels |
| W08/2002-W02/2003 (18 February-6 January) | Observed Black/Spice units | Context for the FAQ claim, not a Panasonic-use period |
| 31 March 2002 | NWR forecast deadline: ~5% Panasonic | Target, not verified achieved shipments |
| 31 March 2002 | Nintendo: 18.16 million cumulative consolidated hardware sales | Actual reported total, not 24-25 million; no supplier breakdown or serial mapping |
| April 2002, uncertain | Retrogameboards recollection of European Black launch | Unverified recollection; no exact day or confirmed supplier change |
| W27/2002 (week starting 1 July) | CPU-04 / 40-pin Spice sample | One observed week, not two dated samples |
| W32/2002-W41/2003 (5 August-6 October) | CPU-10 / 32-pin samples | Observation span; not proof of the first or last manufactured unit |
| 27 September 2002 | Japanese Gold and Silver launch | Nintendo retail date |
| 27 March 2003 | GameFAQs listed update | Does not date the onset or duration of its supplier claim |
| Unknown | Opaque North American Toys"R"Us edition | No confirmed assembly/retail date or board/panel identity |

### Timeline

**Connector and board bars connect the earliest and latest sampled weeks only**; gaps are not evidence of uninterrupted production. CPU-04 is a point because there is only one sampled week. The NWR bar links a report to its forecast deadline, not a confirmed Panasonic commercialization interval.

The GameFAQs context bar covers the observed Black/Spice samples, **not verified Panasonic screens**. The Retrogameboards bar represents the whole recalled month, using its month boundaries solely to visualize uncertainty. It is not a confirmed retail or supplier event. No Sharp/Panasonic assignment is made to either connector bar.

```mermaid
%%{init: {"gantt": {"leftPadding": 330, "fontSize": 13}}}%%
gantt
    title GBA AGB-001 - evidence and chronological recap
    dateFormat YYYY-MM-DD
    axisFormat %m/%Y
    section Retail events
    Japan launch                         :milestone, 2001-03-21, 0d
    JP translucent blue - secondary date :milestone, 2001-10-04, 0d
    Black and Orange launch JP           :milestone, 2001-12-14, 0d
    Gold and Silver launch JP            :milestone, 2002-09-27, 0d
    section Connector - observed spans
    40 pin - CPU-01 to 04 samples         :2001-02-05, 2002-07-01
    32 pin - CPU-10 samples               :2002-08-05, 2003-10-06
    section Boards - observed assembly
    CPU-01                              :2001-02-05, 2001-03-05
    CPU-02                              :2001-03-12, 2001-07-23
    CPU-03                              :2001-12-03, 2002-02-18
    CPU-04 - one sample                  :milestone, 2002-07-01, 0d
    CPU-10                              :2002-08-05, 2003-10-06
    section Supplier reporting and context
    NWR - samples already shipped        :milestone, 2001-08-03, 0d
    NWR - forecast to ~5% by FY end       :2001-08-03, 2002-03-31
    GameFAQs - Black and Orange samples  :2002-02-18, 2003-01-06
    Retrogameboards - Apr recall uncertain :2002-04-01, 2002-05-01
    GameFAQs - listed update             :milestone, 2003-03-27, 0d
```

<details>
<summary>Editable Mermaid source</summary>

Copy this into a Mermaid editor or a fenced `mermaid` block. When editing, keep both copies synchronized.

```text
%%{init: {"gantt": {"leftPadding": 330, "fontSize": 13}}}%%
gantt
    title GBA AGB-001 - evidence and chronological recap
    dateFormat YYYY-MM-DD
    axisFormat %m/%Y
    section Retail events
    Japan launch                         :milestone, 2001-03-21, 0d
    JP translucent blue - secondary date :milestone, 2001-10-04, 0d
    Black and Orange launch JP           :milestone, 2001-12-14, 0d
    Gold and Silver launch JP            :milestone, 2002-09-27, 0d
    section Connector - observed spans
    40 pin - CPU-01 to 04 samples         :2001-02-05, 2002-07-01
    32 pin - CPU-10 samples               :2002-08-05, 2003-10-06
    section Boards - observed assembly
    CPU-01                              :2001-02-05, 2001-03-05
    CPU-02                              :2001-03-12, 2001-07-23
    CPU-03                              :2001-12-03, 2002-02-18
    CPU-04 - one sample                  :milestone, 2002-07-01, 0d
    CPU-10                              :2002-08-05, 2003-10-06
    section Supplier reporting and context
    NWR - samples already shipped        :milestone, 2001-08-03, 0d
    NWR - forecast to ~5% by FY end       :2001-08-03, 2002-03-31
    GameFAQs - Black and Orange samples  :2002-02-18, 2003-01-06
    Retrogameboards - Apr recall uncertain :2002-04-01, 2002-05-01
    GameFAQs - listed update             :milestone, 2003-03-27, 0d
```

</details>

## References

Ratings concern the **specific use listed below**, not the website as a whole. References that quote one another are not independent confirmations. Blocked pages and unverified leads are identified explicitly.

| ID | Online resource | Reliability and use |
|---|---|---|
| <a id="r1"></a>R1 | [Nintendo World Report: Panasonic begins GBA screen production](https://www.nintendoworldreport.com/news/6284/panasonic-begins-gba-screen-production) | **Medium:** contemporary report dated 3 August 2001; Sharp supply, Panasonic samples and ~5% forecast. No connector identification or verified shipment total. |
| <a id="r2"></a>R2 | [Oliver Dean / NekoFever: GBA hardware FAQ](https://gamefaqs.gamespot.com/gba/916598-game-boy-advance/faqs/10973), [archived page](https://web.archive.org/web/2024id_/https://gamefaqs.gamespot.com/gba/916598-game-boy-advance/faqs/10973) | **Low:** Black/Orange supplier guarantee and subjective display/Afterburner claims lack supporting hardware evidence. Listed update checked in the archive; no claim-specific date. |
| <a id="r3"></a>R3 | [Retrogameboards: AGB-001 Panasonic vs Sharp display](https://www.retrogameboards.com/t/game-boy-advance-agb-001-panasonic-vs-sharp-display/2917) | **Low:** retrospective magazine/European launch recollection; useful source pointers, not independent supplier verification. |
| <a id="r4"></a>R4 | [Gekkio: AGB hardware database and linked submissions](https://gbhwdb.gekkio.fi/consoles/agb/), [CSV export](https://gbhwdb.gekkio.fi/static/export/consoles/agb.csv) | **High:** photographed board/component markings and documented sample records. **Medium:** decoded assembly dates and inference from a small, non-random sample. Does not identify the LCD manufacturer. |
| <a id="r5"></a>R5 | [Nintendo Japan: GBA hardware and colour releases](https://www.nintendo.co.jp/n08/hardware/gba/) | **High:** primary Japanese retail dates and product codes; not a worldwide release calendar or supplier record. |
| <a id="r6"></a>R6 | [Retrogameboards: 40-pin LCD reflectivity discussion](https://www.retrogameboards.com/t/game-boy-advance-with-40-pin-lcd-display-cable-has-more-reflective-viewable-display/2935) | **Low:** visual/polarizer reports and quoted comparisons, without controlled colourimetry or supplier identification. |
| <a id="r7"></a>R7 | [Reddit: Why was the original model GBA's screen so dark?](https://www.reddit.com/r/Gameboy/comments/15g7c71/) | **Low:** contributor-supplied thread text and r1ggles account quoted by R6; not independent corroboration. Direct Reddit retrieval remains **Unverified**; photo returned 404. No measured supplier identification; proposed optical causes remain **Unverified**. |
| <a id="r8"></a>R8 | [Reddit: GBA vs GBA colour difference, follow-up](https://www.reddit.com/r/GameboyAdvance/comments/1gwz8kj/gba_vs_gba_color_difference_follow_up_post/) | **Low:** contributor-supplied text and clarification distinguishing three GBA units, without accompanying photographs or controlled measurements. Indigo and Glacier are reported washed-out with `02` markings; the more vibrant Midnight Blue has no reported marking. Direct retrieval and supplier attribution remain **Unverified**. |
| <a id="r9"></a>R9 | [Libretro: Real GBA and DS Phat colors](https://forums.libretro.com/t/real-gba-and-ds-phat-colors/1540), especially [post 244](https://forums.libretro.com/t/real-gba-and-ds-phat-colors/1540/244), [279](https://forums.libretro.com/t/real-gba-and-ds-phat-colors/1540/279) and [328](https://forums.libretro.com/t/real-gba-and-ds-phat-colors/1540/328) | **Medium:** first-hand sample/measurement reports with geometry limitations. **Unverified:** manufacturer attribution and generalization to all 32-pin AGB-001 panels. SP results cannot substitute for an AGB-001 comparison. |
| <a id="r10"></a>R10 | [Nathan Dickman: identifying 40-pin or 32-pin AGB-001](https://www.nathandickman.com/40-pin-or-32-pin-game-boy-advance-agb-001-screen-type-how-to-tell/) | **Medium:** illustrated board-marking rule corroborated by Gekkio photographs; no supplier identification. |
| <a id="r11"></a>R11 | [God of Gaming: difference between 32-pin and 40-pin](https://godofgamingshop.com/blogs/news/difference-between-32-pin-40-pin), July 2018 | **Medium:** corroborates the marking rule for choosing mod adapters; not evidence about factory LCD colour or suppliers. |
| <a id="r12"></a>R12 | [Nintendo Online Magazine, December 2001: Midnight Blue](https://web.archive.org/web/20030215092746id_/http://www.nintendo.co.jp/nom/0112/catalog/hard/gba/gba_14.html) | **High:** archived primary description of the translucent Japanese Toys"R"Us edition. Does not provide its exact release day; Shift-JIS encoding. |
| <a id="r13"></a>R13 | [Japanese Wikipedia: Game Boy Advance limited editions](https://ja.wikipedia.org/wiki/ゲームボーイアドバンス) | **Medium:** lists 4 October 2001 for Japanese Midnight Blue, citing the catalogue; exact date not independently confirmed by the inspected primary page. |
| <a id="r14"></a>R14 | [Consolevariations: North American blue Toys"R"Us console](https://consolevariations.com/collectibles/nintendo-game-boy-advance-blue-toys-r-us-console), [Canadian Midnight Blue listing](https://consolevariations.com/collectibles/nintendo-game-boy-advance-toys-r-us-exclusive-midnight-blue-can), [rear image 36750](https://cdn.consolevariations.com/36750/p3JR4XP2SNgM5Azqy5pHUqnZo4sYSf-metaNTAxLmpwZw==-.jpg), [Canadian box label](https://cdn.consolevariations.com/36748/l9R5lRWht5mVLE88TN24drd2PxCZ4R-metaNDAwLmpwZw==-.jpg), [Mario Kart bundle box](https://cdn.consolevariations.com/253/game-boy-advance-toys-r-us.webp) | **Medium:** edition descriptions and photographed packaging/serial. Release date, board/panel identity and original box/console pairing remain **Unverified**. |
| <a id="r15"></a>R15 | [Imgur power-test image](https://imgur.com/Mb1TgQC) | **Unverified:** supplementary link from R6; not used as independent proof of power consumption, supplier identity or colour differences. |
| <a id="r16"></a>R16 | [Consolemods: Game Boy Advance Model Differences](https://consolemods.org/wiki/GBA:Game_Boy_Advance_Model_Differences), [archived page](https://web.archive.org/web/2024id_/https://consolemods.org/wiki/GBA:Game_Boy_Advance_Model_Differences) | **Medium:** secondary connector/modding overview, checked through the archive after a live 403. Its adapter discussion does not establish a factory supplier/colour mapping. Migrated from the root README. |
| <a id="r17"></a>R17 | [Nintendo: Consolidated Sales Transition by Region](https://www.nintendo.co.jp/ir/en/finance/historical_data/index.html), [workbook as of March 2026](https://www.nintendo.co.jp/ir/finance/historical_data/xls/consolidated_sales_e2603.xlsx) | **High:** primary historical regional unit-sales data. Sheet "NES to Nintendo GameCube", GBA hardware rows 48-51, FY3/2001 and FY3/2002 columns I/J; units in ten thousands. No serial mapping, end-user purchase count or panel-supplier breakdown. |
