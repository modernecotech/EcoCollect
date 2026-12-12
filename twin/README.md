# Baghdad digital twins

What happens to collections, train services and payments if a receiving facility closes for a week? Run a simulated service year for one Baghdad municipal district and compare three investments under the same daily demand and equipment shocks. The reference run uses Karrada. Every work order, inspection, dispute and payment in the output is simulated.

**Open the dashboard.** On the deployed EcoCollect service, visit `/baghdad/twin`. For offline use, download `baghdad-digital-twin` from a successful CI run and open `index.html`. Pick a disruption to compare investments, then select an option and day to see the work order and its receiving and settlement records. [EcoCollect CI artifacts](https://github.com/modernecotech/EcoCollect/actions/workflows/ci.yml)

## Which Baghdad model should I use?

Use this dashboard to follow one district's daily queue and payments. Each run includes the same proposed Airport service. Adding districts would count that service several times. The [City Twins R2 workbench](../studies/city-twins-r2/GUIDE.md) reconciles a local service with the full metropolitan railway. The [national account](../national/README.md) takes one R2 case through 2051.

A district outage delays recording and settlement. The [recorded restore time](https://github.com/modernecotech/OpenSourceDataCentre/blob/main/docs/commissioning/evidence/baghdad-clean-host-recovery.json) covers a staged recovery with files already transferred. The outage and battery duration are assumptions. For the separate question of how electricity rationing limits business AI and equipment renewal, use the [national power example](../national/README.md#how-shortages-affect-computing).

## What the reference run shows

At the published Karrada collection volume, all three options have zero median backlog at year end under normal conditions. Looking at **when** the service falls behind changes the decision. The table shows medians from 128 simulated years per option using seed 2025. A tonne arriving today and still waiting at the end of tomorrow contributes two tonne-days.

| Karrada investment | Assumed capital | Normal backlog, tonne-days | Backlog with a seven-day receiving closure, tonne-days | Unserved at year end with a 20% funding cut, tonnes |
| --- | ---: | ---: | ---: | ---: |
| Existing provision | $0 | 21,836 | 395,464 | 34,553 |
| Rehabilitate the workshop | $35,000 | 14,440 | 352,370 | 36,303 |
| Add trucks and receiving capacity | $250,000 | 7,104 | 235,447 | 47,053 |

Expansion clears the collection queue faster after reopening. With a fixed, reduced appropriation, buying those assets leaves less money to pay for collections that year. Rehabilitation also reduces median cancelled trips on the proposed Airport railway from 1,035 to about 598 under the shared-workshop assumption. These comparisons depend especially on the collection price, crew roster, repair capacity, and whether the two operators can share workshop resources.

## How the four simulations connect

| Project and boundary | Computation and handoff |
| --- | --- |
| EcoCollect · municipal collection | Daily requests accumulate in a queue. Available trucks, rostered crews, temperature, payload, receiving capacity and available funding constrain dispatch. Rejected loads return to the queue. An accepted mass generates a custody receipt and invoice. |
| Cylinder Seal · funding and settlement | An appropriation funds investment and accepted kilograms at the scenario rate. The roster observes the published weekly programme-hours limit. A separate simulated reviewer clears ordinary invoices after one day. Disputes add five review days. The provider settles three days after clearance, subject to hosting availability. Year-end obligations carry forward. |
| OpenSourceRail · proposed Airport service and maintenance | Eighteen working sets and three spares support a 456-trip timetable. Two sets are reserved for scheduled work. Fleet failures compete with truck repairs for hypothetical qualified workshop slots. Available sets determine trips, offered places, passenger journeys, fares and scheduled train-km energy. |
| OpenSourceDataCentre · hosting and continuity | A 2 kW IT allocation uses a reference PUE of 1.25 and the Iraq example tariff. A 48-hour grid interruption exhausts one hour of battery support. The operator accepts paper records, then replays them online. The scenario adds the recorded 3.806-second staged PostgreSQL restore duration to recovery. |

The asset options include a simulated order, capital commitment, lead time, delivery and inspection date. Rehabilitation adds one daily repair slot after 21 days. Expansion introduces five trucks and 100 tonnes/day of receiving capacity after 60 days at Karrada scale. Each daily work order can be followed from request and dispatch through acceptance, dispute resolution and settlement. Read the verification and payment **due** dates alongside the **in-window** dates to identify work still open on 31 December.

## Where the numbers come from

- **Waste.** Baghdad Mayoralty reports 254,067 tonnes collected in Karrada in 2025. The 17 transcribed district and section rows reconcile to 3,698,749 tonnes. Collection volume sets the scale of synthetic requests; actual unmet demand is unknown. The national municipal survey has a different reporting basis and stays in the public dossier. [Mayoralty report, printed page 9](https://api.amanatbaghdad.gov.iq/files/2bcd79ee-b221-4c17-9c4e-73edb58a814a.pdf#page=10)
- **Weather.** The Baghdad International Airport GSOD file provides daily maxima on 235 dates. The remaining 130 use Meteostat's DWD MOSMIX series. The processed file preserves both values and flags hourly-derived GSOD maxima. The mean absolute difference on overlapping dates is 0.82 °C. Error on the missing dates and neighbourhood temperatures are unknown. [NOAA station data](https://noaa-gsod-pds.s3.amazonaws.com/2025/40650099999.csv) · [Meteostat station archive](https://data.meteostat.net/daily/2025/40650.csv.gz)
- **Rail demand and energy.** The 2024 Civil Aviation Authority monthly counts sum to 4,199,253 passenger movements. The model carries that seasonal pattern onto the scenario calendar and applies OpenSourceRail's central rail-share, employee, local boarding and fare assumptions. Disrupted service scales potential journeys by the fraction of scheduled trips delivered and caps journeys at offered places. Scheduled energy uses the published 42.45 GWh per 1,997,280 train-km. [Airport service study](https://github.com/modernecotech/OpenSourceRail/blob/c69fbf6e320a0f6217cceff17160593e11444e1f/cities/Baghdad/AIRPORT-OPENING.md) · [Data register with the aviation table](data/sources.json)
- **Finance and hosting.** Programme controls come from the accepted Cylinder Seal revision. Data-centre tariffs and PUE are example design values. The measured restore duration starts after staging. It supplies one component of a hypothetical interruption. [Civic-work controls](https://github.com/modernecotech/cylinder_seal/blob/253388b04fb87ad502367e85d11829a2fe999ce2/crates/cs-civic-work/src/lib.rs) · [OSDC Iraq profile](https://github.com/modernecotech/OpenSourceDataCentre/blob/510d03eb4950bc3db7e261e751bcbb8b6e29dd5e/data/country-profiles/iraq-example.json)

## Assumptions and accuracy

The simulator partitions the annual district total using normalised lognormal daily weights and cumulative rounding to whole kilograms. The ensemble varies daily requests, failures, receiving rejections and disputes. Paired investments use the same random draws at a fixed seed and trial count. P05, median and P95 describe variation within that scenario. To explore input uncertainty, vary demand, failure rates and funding separately.

Karrada starts with 30 assumed trucks, three nine-tonne loads per truck-day, a 140-person roster and two crew members on one eight-hour shift per operating truck-day. Above 40 °C, assumed haul capacity falls by 1.2% per extra degree up to a 25% reduction. Other districts scale the municipal assets, roster, receiver and budget by published tonnage. Each district run shares its hypothetical workshop with the same Airport option. Summing such runs would count that railway repeatedly. [Editable assumptions and units](data/policies.json)

Annual waste volume calibrates the model. There is no independent daily collection, route, payroll or failure history in this release with which to establish forecast accuracy. A work order represents an aggregate district-day. Trips, aggregate workforce hours, station-average weather, acceptance delays, workshop skills and deterministic procurement lead times approximate processes that individual vehicle, worker and facility records could refine. Asset prices and the $20/tonne service rate are assumptions. Fares use the rail study's planning IQD basis; the dashboard keeps these separate from USD commitments. No production service, control system or payment provider is connected.

## Run or query the twin

Use Python 3.13 from the EcoCollect checkout. Each export takes a fresh output path.

```bash
python3 -m venv build/twin-env
build/twin-env/bin/pip install -r twin/requirements.txt
build/twin-env/bin/python twin/run.py build/karrada-twin
build/twin-env/bin/python twin/run.py build/karrada-stress --shock combined --trials 1024 --demand-scale 1.15 --failure-scale 1.25
build/twin-env/bin/python -m unittest discover -s twin -v
```

NumPy batches up to 4,096 independent realisations while advancing the state one day at a time. DuckDB writes a compressed Parquet ledger of trial zero for each alternative. `scenarios.json` contains ensemble summaries. `run-receipt.json` identifies the code revision, inputs, outputs, seed and package versions. Mass conservation and budget and settlement reconciliation run on every realisation. For example, this query reports each option's received tonnage from the daily receiving ledger:

```sql
SELECT option, shock, sum(received_kg) / 1000 AS received_t
FROM read_parquet('build/karrada-twin/work-orders.parquet')
GROUP BY option, shock ORDER BY shock, option;
```

**AI assistants.** Configure an MCP stdio server with the absolute path to `build/twin-env/bin/python` as the command and the absolute path to `twin/server.py` as its argument. `twin_inputs` returns source references and assumptions. `compare_investments` accepts district, disruption, trial count, seed and sensitivity multipliers. `inspect_work_order` traces any day using the same settings. Try “Compare the three investments under a receiving closure, trace day 178, and explain which cost assumptions could reverse the choice.” The simulation runs locally without model credentials. [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk)

**Refresh the weather input.** Download the two archives linked above and run `python3 twin/prepare_weather.py NOAA.csv Meteostat.csv.gz`. The command checks the upstream SHA-256 values and emits the derived CSV. A source revision requires reviewing the changed dates and updating the input and hashes together.
