# National resources

[Understand Iraq today → choose a future → change a development plan → see who benefits and what it consumes → inspect the evidence.](https://github.com/modernecotech/cylinder_seal/tree/main/national/transition)

[The Iraqi national comparison](https://github.com/modernecotech/cylinder_seal/tree/main/national) uses EcoCollect's [equations](physical.py) and [assumed technology profile](technology.json) to test electricity, water, cooling, storage and materials over 2027–2051. Cylinder Seal handles investment, payment, employment and household accounts. See [upkeep and renewal](https://github.com/modernecotech/cylinder_seal/tree/main/national/upkeep) and [paired portfolios sharing a budget](https://github.com/modernecotech/cylinder_seal/tree/main/national/synergy).

## How shortages affect computing

Suppose the grid delivers **60 GWh** in a month. A synthetic 100 GWh base load includes 1 GWh each for rail and city records. Three additional activities request 2 GWh each. One million business AI seats request another 12.27 GWh. The example uses the same allocation and workload functions as the national study. The load sizes are illustrative.

1. Protect rail and records plus 36% of the other 98 GWh. That reserves 37.28 GWh and leaves 22.72 GWh.
2. Allocate the priority shares in the table. If power falls short, scale these claims together.
3. Share the remainder in proportion to each outstanding request, including the ordinary load.

| Request | Monthly GWh requested | Assumed priority share | Simulated share served |
| --- | ---: | ---: | ---: |
| Water | 2 | 80% | 84.94% |
| Repairs | 2 | 40% | 54.81% |
| Digital industry | 2 | 0% | 24.68% |
| Business AI | 12.27 | 10% | 32.21% |
| Ordinary load | 62.72 | 0% | 24.68% |

`allocate` returns fractions by activity. Its `allocated_gwh` includes essential and additional loads. Add ordinary consumption to reconcile supply, **44.521 + 15.479 = 60 GWh**. Twelve identical months deliver 47.43 GWh to business AI. [Follow those GWh through five years of fees and the first equipment purchase](https://github.com/modernecotech/OpenSourceDataCentre/tree/main/data/ai-ready#what-happens-after-power-returns). The [shared checks](https://github.com/modernecotech/platform-automation/blob/main/execution_receipts/transition.py) cover national balances.

## Which resources can substitute for purchases?

- **Recovered plastic.** For 80 tonnes of retired PET at 40% collection and 72% qualifying quality, 23.04 tonnes qualify. With full processing power and a buyer for just 5 tonnes, the assumed 76% yield requires processing 6.58 tonnes. That consumes 18.42 m³ of wash water and 0.00270 GWh. Take-back and processing cost about $7,174. Only 5 tonnes replace purchases. The remaining 75 tonnes include uncollected material, rejects and material without a buyer. A buyer for another resin cannot absorb this PET.
- **Cooling.** The catalogue estimates avoided grid bills, generator fuel and usable hours separately. Outdoor shade and building retrofits serve different needs. Avoided demand creates no immediate treasury cash. Measured Iraqi performance, cleaning and durability remain open questions.
- **Storage.** The least-cost rule compares qualified electric alternatives available that year by discounted cost per useful kWh. The current assumptions favour LFP service. Thermal storage supplies cooling only. An eligibility flag and annual cycle count cannot establish certification or size an installation.

The resource accounts use GWh, million m³, tonnes and millions of constant model USD. Catalogue prices, the city files and individual receipts use the units in their field names. For example, `wash_mm3` is in million m³ and `cost_m` is in million USD.

## How Baghdad enters once

The [R2 integrated account](../studies/city-twins-r2/results/baghdad-integrated.csv) contributes the `metro_12y` and `current` combination through 2046. It replaces the local share of metropolitan environmental costs with the district service. The [allocation](../studies/city-twins-r2/GUIDE.md) uses 8% of Karrada's 254,067 tonnes divided by 3,698,749 tonnes across 17 reporting areas, or about 0.55%. The [full proposed railway](https://github.com/modernecotech/OpenSourceRail/tree/main/cities/Baghdad) and municipal records host are already included.

For [2047–2051](city-tail.csv), [the extension](extend_city.py) keeps the 2046 district service and share while reading each year's costs, rail renewal, operations and hosting from the [metropolitan schedule](../studies/city-twins-r2/metropolitan/results/annual.csv). It stops if metropolitan waste quantities change. In 2047 the public cash calculation in USD is `498,718,763.2803 − 296,528.5490 + 238,230.3334 = 498,660,465.0647`. The same row reports 978.28 **GWh** of rail electricity and 711.80 **kWh** of records hosting. Convert the latter by dividing by one million before adding.

## Reproduce the checks

Run from the EcoCollect root with Python 3.13. The first two commands need just this checkout. The last two assume adjacent repositories.

```bash
python3 -B -m unittest discover -s tests -p test_national_physical.py -v
python3 -B studies/city-twins-r2/verify.py --replay
PYTHONPATH=national python3 -B ../OpenSourceDataCentre/scripts/iraq_power_example.py
(cd ../cylinder_seal/national && python3 -B sync_inputs.py)
```

To regenerate only the five extension rows, run `python3 -B national/extend_city.py` and review `git diff -- national/city-tail.csv`. The [national snapshot manifest](https://github.com/modernecotech/cylinder_seal/blob/main/national/inputs/snapshots.json) records accepted revisions. After an intentional model revision, refresh snapshots in Cylinder Seal, rerun its tests and regenerate comparisons. Keep the released R2 files and receipts intact.

## How much of a restored site survives?

The [habitat account](habitat.py) carries mature, newly treated and degraded hectares between seasons. Start with 60 healthy hectares on a 100 ha site. At 10% loss, 54 survive. Even a crew able to treat 90 hectares can start only 46. With half establishing and no further losses, next season opens up to 77 healthy hectares. The [test](../tests/test_habitat.py) checks this lag and the site boundary.

[Cylinder Seal’s society comparison](https://github.com/modernecotech/cylinder_seal/tree/main/national/society) supplies funded work, available hours, drought pressure and establishment assumptions. These are illustrative equivalent hectares. Interpreting them as changes to an actual Iraqi marsh would require mapped extent, field observations, water quality and a local succession model.

## What do local shade and cell orders require?

The [process model](materials.py) returns requirements for one unit of annual service capacity. Cylinder Seal multiplies them by actual domestic orders, charges electricity at the current tariff and reserves water, feedstock and operating funds during procurement. All values here are editable simulation assumptions. No field survey established these yields or tonnages.

- One shade order targets 3,500 million comfortable square-metre hours annually. At 1,000 usable hours and 310 g/m², 1,085 tonnes of coated fabric contain 90% fibre. PET qualification and weaving yield 76% and 92%. Dust reduces effective service and the fraction recovered at retirement.
- One storage order targets 135 million useful kWh annually. At 300 cycles, 450 MWh of cells require 5,400 tonnes of finished product. The final production yield is 92%. The dry input mix includes 11% sodium compound and 12% carbon. Assumed yields of useful solids are 77% for salt conversion, 19% for agricultural residues or 55% for refinery carbon. The national buyer requires separate qualification of each chosen precursor and the finished system.
- Other dry inputs, wages and plant costs sit in the equipment bid. Incremental purchases and treatment of dry rejects add to it. Annual feed limits represent assumed accessible supply after competing uses. Process withdrawals and electricity scale with gross throughput. Rejects include removed mass and losses. Detailed effluent chemistry, emissions and discharge capacity remain unknown.
- Retirement splits finished mass into potential secondary material and residual losses. The buyer prepays disposal at the time of purchase. No recovered material earns cash or offsets purchases without a separately evidenced buyer. A retired unit processed this way cannot also serve as a refurbishment core.

Run `python3 -B -m unittest discover -s tests -p test_materials.py` from the EcoCollect root to check mass conservation, alternative inputs, supply limits and weathering. See the [national qualification experiment](https://github.com/modernecotech/cylinder_seal/blob/main/national/transition/INNOVATION.md) for how trials, prices and competing technologies affect orders.
