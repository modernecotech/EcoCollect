# Baghdad metropolitan reference study

**Understand your city, explore improvements, and see the practical steps and costs of delivering them.**

Open [the Arabic and English workbench](results/index.html). It runs offline, starts in Arabic and prints from either language. This standalone December 2026 edition combines the active metropolitan railway design with the 17-area collection series, municipal service options, workshop demand, a records workload and public accounts for 2027–2066. The physical and financial events in those years are simulations.

## Where to start

| Reader | A first question | Evidence to open |
|---|---|---|
| Resident or community group | How far would I walk, and how much material would wait during a closure? | [Network and tested origins](results/index.html#city), [district and daily comparisons](results/index.html#year) |
| Journalist | When does the budget breach occur and can I reproduce the figure? | [Printable comparison](results/index.html#compare), [press figure](results/baghdad-comparison.png), [annual CSV](results/annual.csv) |
| Planner or engineer | How does an eight-year draw profile compare with twelve years for the same assets? | [Editable scenario](scenario.json), [rail geometry](inputs/rail.geojson), [planning quantities](inputs/rail.json) |
| Government finance team | In which years do capital, operation, renewals and unsettled invoices fall due? | [Annual accounts](results/annual.csv), [108 price and uptake cases](results/sensitivity.csv) |
| Workshop or supplier | What equipment or skills would constrain local work? | [Worked production example](#build-and-maintain-it-locally), [source quantities by beam family](inputs/rail.json) |
| Researcher or university | Can I rerun the result or reverse a conclusion? | [Replay instructions](#replay-and-investigate), [machine-readable sources](sources.json), [execution receipt](results/run-receipt.json) |

## Three experiments

### A year in Baghdad

Select 13 July 2028 on the workbench. The scenario closes normal receiving capacity on 10–16 July and takes the digital records service offline on 12–13 July. The reference service accumulates material. The upgraded service can divert 35% of its normal receiving capacity. Positive accepted loads produce an invoice per reporting area and day. Offline invoices enter the posting queue when the system returns. After the year ends, both material and cash balances carry into the next year.

In the reference run, about 61,148 tonnes remain in the city queue at the end of 2028. The improved option clears its queue before year end. Both have periods of delay. The daily ledger and cumulative tonne-days reveal that difference. The 35% diversion rate, 12% and 23% recovery shares and uniform daily inflows are hypotheses. Facility inventories, travel times and records of rejected loads could change the finding. Material in this study enters at the **collection gate**. Total waste generated, prevention and informal recovery before that gate remain unknown.

The earlier EcoCollect district ensemble offers a complementary experiment with stochastic vehicle failures, rejected loads, disputes and alternative investments. Its [18 archived scenarios](inputs/district-ensemble.json) use a separate airport-service candidate and 128 trials per option. The [original receipt](inputs/district-receipt.json) identifies its code, inputs and hashes. Metropolitan totals in this release use one copy of the full railway.

### What can the next investment achieve?

At a fixed USD 2 billion annual public envelope, the eight-year construction assumption exceeds the envelope in nine years. The twelve-year assumption exceeds it once. Both include the full published base installed allowance of about USD 17.53 billion. A major fleet and traction renewal in the 25th operating year drives peak annual cash to about USD 2.27 billion in 2059 or 2063, respectively. This scenario continues to show the unfunded obligation. Actual funding, authorisation and opening dates remain open.

At the assumed USD 35 sale price per recovered tonne, discounted public cash for improved recovery is about USD 97.6 million lower over 40 years. At USD 0 it is higher. The switching price is USD 22.88/t under these quantities, sorting costs and capital assumptions. The sale-price control reproduces this calculation. It gives a fiscal comparison for the simulated operator and government. Passenger benefits, access to jobs, pollution, displacement and terminal asset value would be needed for a broader investment ranking.

The rail source includes independent low, base and high engineering cases. The sensitivity grid crosses each with 0, 35 and 70 USD per recovered tonne and 0.5×, 1× and 1.5× assumed fare-paying journeys. These are conditional experiments without assigned probabilities. Across the grid, the eight-year option's peak annual cash ranges from about USD 1.85bn to USD 3.44bn. Shared source quantities and re-pricing rules are in [the sensitivity calculation](sensitivity.py).

### Build and maintain it locally

The full network study identifies 862 curved U-girders in 431 bays for the regular curved family. Source planning quantities include roughly 18,130 m³ concrete, 2,591 tonnes of rebar and 543 tonnes of strand for that family. These figures describe a component of the network. The study also identifies about 34.68 service-route km on hold for geometry or interfaces. Price and quantity for held works remain open. The [rail production register](inputs/rail.json) contains the source revision, evaluation IDs, other families, role hours and route-level outputs. The working reference is the [pinned engineering programme](https://github.com/modernecotech/OpenSourceRail/blob/b09c4baba5da2f2bd29751f7176107cfa57427a6/cities/Baghdad/engineering/mechanical/civil/CURVED-BEAM-PROGRAMME.md).

A prospective workshop can compare its moulds, shifts, available technicians, inspection equipment and repair capacity against those quantities. The **separate shared-workshop experiment** books collection-vehicle support first. It assigns eligible spare workshop time to a 400,000-hour rail support package across the chosen construction period. At 85,000 available hours annually and 70% assumed rail eligibility, 13,580 h/year can be assigned locally during the base build. A longer build allows more of the same package to be supplied locally. Remaining hours require external supply. The package hours are a subset of the rail work allowance. Multiplying assigned local hours by the assumed wage estimates one domestic wage component. Supplier prices, origin of materials, other domestic value added, import content and any actual qualification still require data. External hours need not be foreign hours.

For a supplier review, record the revision and family, offered quantity, tooling, training, material origins, first-article inspection conditions, capacity by year, maintenance obligations, exclusions and who can repair the equipment. The planning publication carries open engineering acceptance checks. A simulated package supplies no authority to fabricate or build.

## Model boundaries and accounts

| Model owner and clock | Input → calculation → exchange | Interpretation |
|---|---|---|
| OpenSourceRail, network and operating year | Pinned full design → 8 services, 256 sites, 197 working and 30 reserve sets, 3 depot allowances, 978.28 GWh/year and approximately 46.02m train-km/year under the six-minute costing offer → one citywide capital/operation/renewal ledger | Access comparison uses the source's **separate fixed train-km service test**. Five service and coverage checks remain open. Operating timetable, land and procurement status are recorded in the source. |
| EcoCollect, district-day | 2025 reported annual collected mass → exact annual kg distributed across the study calendar → heat-adjusted receiving capacity, closure/diversion, queue, recovered and disposed mass → billable tonnes and records | District-level tonnage proxies new collection requests. Daily variation comes from capacity, weather and disruption. The rail population study and municipal administrative areas have different boundaries. There is no inferred district ridership. |
| Cylinder Seal, invoice and year | Daily accepted tonnes → invoice and payment-delay rule → provider receivables, cash paid, public account; crew-hours → illustrative roster lower bound using the civic prototype weekly ceiling | Wages are a component of service spending. The 24-hour weekly rule applies only to the hypothetical civic roster calculation. Worker-level eligibility, shift matching, tax and household heterogeneity are open. |
| OpenSourceDataCentre, record and year | Positive invoices → workload, annual storage increments for three copies, IT idle and active electricity × example PUE → support, energy and replacement expenditure | Represents the simulated records service. The analysis workstation's measured runtime, energy use, and operator staffing are separate. Delayed posting tests logical continuity only. |
| Shared tooling | Versioned source bytes and config → deterministic scenario, accounting checks, CSV/JSON/Parquet, receipt → local MCP queries | The included platform-automation schema governs the earlier public-dossier receipt. This simulation uses its own identified receipt scope. |

**Economic treatment.** The analytical numeraire is constant 2026 USD. Rail costs use their stated price basis. Illustrative environmental and hosting dollar rates are carried onto that basis as assumptions without a measured Iraqi deflator. Calendar years include leap days. A missing 29 February weather observation uses 28 February. Nominal train service repeats the source's standard annual offer. Each rail option incurs the published installed allowance once, scheduled linearly over construction. The operating and renewal clocks start on opening. The model discounts end-of-year public cash at the rail source's real 4% rate. The 40-year common calendar gives later openings fewer operating years. The source's 30-year engineering present cost has a different scope and clock.

The public account pays collection invoices, extra sorting, city IT, assets, operations and renewals and retains material receipts and net fares. The reference service includes an assumed baseline sorting/recovery capability inside its contract rate. Financing is an envelope test with no financing charges, taxes, borrowing proceeds or committed sponsor. Backlogs and unpaid invoices at the horizon are reported. Residual values and decommissioning are open. Ongoing collection labour and temporary construction job-years are separate. The deck figure uses 2,000 paid hours per job-year and covers specified stock work. Wage income in the household view and payments in the operator view describe the same funds. Forecasting net jobs, net domestic value added or welfare would require additional data on imports, displacement and household alternatives. The price sensitivity grid holds the schedule and physical quantities fixed.

## Evidence, uncertainty and correction

- **Reported.** The 17 Mayoralty figures for 2025 reconcile to **3,698,749 tonnes**. This release uses EcoCollect's pinned transcription and source-page reference. Direct download of the municipal PDF could not be repeated during preparation. The [national survey extract](inputs/official-survey.json) reports **3,881,997.2 tonnes** for the Mayoralty. The difference of 183,248.2 tonnes is an unresolved source discrepancy. It supplies no estimate of uncollected waste.
- **Observed and gap-filled.** The airport temperature series has 235 days from GSOD and 130 filled with Meteostat/DWD data, documented in EcoCollect. The model repeats this mixed historical year as a stress input. Neighbourhood weather differences and future warming are outside this run.
- **Derived from geography.** The full plan's 1.3 km walk measure reaches 53.52% with WorldPop versus 52.77% with GHSL. The map overlays the proposed network on generalised road and water context. Streets and rivers are geographic context; route suitability for a specific truck or exact crossing location requires better geometry. Map credit goes to OpenSourceRail, © OpenStreetMap contributors, Natural Earth and Protomaps. [OpenStreetMap terms](https://www.openstreetmap.org/copyright)
- **Transferred or assumed.** Capacity, workshop qualification, material prices, revenue, demand, general-purpose PUE, local transfer of a Karrada investment, working hours, hosting workload and funding envelope are explicit in the input files. The numbers can be edited and the resulting balances checked.
- **Simulated.** Access estimates, quantities, costs, forecasts, repair capacity, material sales and payment dates have the status reported by their source or scenario. Held-back independent daily data on households, workshops, materials, facilities and finance were unavailable. There has been no field validation or independent methodological or Arabic-language review of this standalone study.

For a correction, quote the release ID, source URL, file/field, unit and affected dates. Preserve the original release. A data steward verifies the proposed source, a domain owner checks its meaning, and an editor records any changed conclusion in the next release. Programme editor and technical maintainer are proposed roles for the sole maintainer. Independent methodological and local-language reviewer roles remain vacant. No names, appointments or partnerships are inferred.

## Replay and investigate

The offline workbench and reference replay need only a browser and Python 3.10+. From this directory:

```sh
python3 -B study.py
python3 -B verify.py
```

To test an alternative, copy `scenario.json`, change one assumption, and run `python3 -B study.py --config alternative.json --output alternative-results`. Give the alternative configuration a distinct ID. Keep its output directory beside `inputs/` for working relative links. Each output directory carries the exact configuration used and its digest in the receipt. The public-facing examples and dates are written for the supplied Baghdad case. The 17 district and portfolio datasets are available directly to a specialist.

The main run creates annual, daily, district and sensitivity CSVs, the comparison JSON, the offline HTML and the receipt. The receipt records the Python version and SHA-256 of source, code, configuration and canonical outputs. The separate release manifest covers the remaining bundled files. The deterministic calculations read the source bytes offline. Floating-point serialization can vary between Python/platform versions. Refer to the shipped receipt when checking byte-for-byte equality.

Optional tools used for the reference package:

```sh
python3 -m pip install duckdb==2.0.1 mcp==2.3.0 matplotlib
python3 -B columnar.py
python3 -B figure.py
python3 -B assistant_tools.py
```

The last command is a local stdio MCP server. Configure an MCP client with the Python interpreter as its command and the absolute path to `assistant_tools.py` as its argument. Ask it to inspect an option-year, identify the source of an input, or find the sale price that reverses the fiscal preference. It returns model values and source paths. Numerical results come from the stored calculations. The optional Parquet exports use DuckDB and Zstandard. [Machine-readable model interface](interface.json)

**Release history.** This is the first standalone metropolitan comparison. The prior airport/district twin remains available from the source register. The integrated package uses the metropolitan geometry and matching cost publication `b9ed32b34392a7b0e79ac7dd113fcd0a7454e8c299ab887d8560ba40cb1b49ff`. [Review the six release stages and their remaining work](programme.md).

