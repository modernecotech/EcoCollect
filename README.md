# EcoCollect

[Understand Iraq today → choose a future → change a development plan → see who benefits and what it consumes → inspect the evidence.](https://github.com/modernecotech/cylinder_seal/tree/main/national/transition)

EcoCollect models waste collection, material recovery and the cash, electricity, water and labour needed to keep services running. Published records set the scale. The work orders, households, disruptions and payments in the scenarios are simulated.

The current study uses the [domestic material balances](national/README.md#what-do-local-shade-and-cell-orders-require) to price processing, track rejects and limit production to available feedstock.

In an earlier study, follow [one season of restoration](national/README.md#how-much-of-a-restored-site-survives) from funded work to surviving habitat in the [national society comparison](https://github.com/modernecotech/cylinder_seal/tree/main/national/society).

## Choose a scale

| Question | Start here | Scope |
| --- | --- | --- |
| Can Karrada keep collecting during a closure, outage or budget cut? | [Baghdad district dashboard](twin/README.md) at `/baghdad/twin` | One service year. Trucks and the proposed Airport rail service compete for repair slots. |
| What would change if the city bought a different collection service? | [Baghdad and Kisumu workbench](studies/city-twins-r2/GUIDE.md) and [sources](studies/city-twins-r2/sources.json) | City Twins R2 covers 2027–2046. Its Baghdad account includes the full proposed metropolitan railway and the local records service. |
| Which investments keep working when power or funding runs short? | [Iraq resource model](national/README.md) and [national comparison](https://github.com/modernecotech/cylinder_seal/tree/main/national) | For 2027–2051, Cylinder Seal imports one reconciled Baghdad account. Adding district simulations to it would duplicate services. |

For offline city comparisons, [download the Arabic–English release](https://github.com/modernecotech/EcoCollect/releases/download/city-twins-2026-12-r2/City-Twins-2026-12-R2.zip), extract it and open `index.html`. For the underlying records, see the [public Karrada evidence](docs/Baghdad_Collection_Case.md) and [four-project roadmap](docs/EcoCollect_Consolidation_Plan.md#from-the-public-case-to-an-operating-service).

## Project documents

- [Integrated development specification](docs/EcoCollect_Integrated_Development_Specification.md)
- [Baghdad integration and development plan](docs/EcoCollect_Integrated_Development_Plan.md)
- [Consolidation plan for the four projects](docs/EcoCollect_Consolidation_Plan.md)
- [Run the Baghdad public evidence dossier](docs/Baghdad_Reference_Run.md)
- [Deploy and restore the public evidence API](https://github.com/modernecotech/OpenSourceDataCentre/blob/main/docs/commissioning/backup-restore-test.md#baghdad-public-api-recovery)

The specification records the earlier Samawah reference case. The development plan governs the Baghdad implementation sequence.

## How the projects work together

Trace a power shortage from [the electricity allocation](national/README.md#how-shortages-affect-computing) to [the equipment a host can replace five years later](https://github.com/modernecotech/OpenSourceDataCentre/tree/main/data/ai-ready#what-happens-after-power-returns).

- **EcoCollect** estimates how much power and water each activity receives and how much returned material can displace purchases.
- **[OpenSourceRail](https://github.com/modernecotech/OpenSourceRail/tree/main/cities/Baghdad)** supplies the Baghdad network used in the city account. National comparisons carry its costs and energy once.
- **[OpenSourceDataCentre](https://github.com/modernecotech/OpenSourceDataCentre)** tests recovery of the public evidence service. Its separate business AI model uses delivered electricity and collected fees.
- **[Cylinder Seal](https://github.com/modernecotech/cylinder_seal/tree/main/national)** connects service delivery to cash, jobs and households. Compare [maintenance and replacement](https://github.com/modernecotech/cylinder_seal/tree/main/national/upkeep) with [pairs sharing one budget](https://github.com/modernecotech/cylinder_seal/tree/main/national/synergy).
- **[platform-automation](https://github.com/modernecotech/platform-automation/blob/main/execution_receipts/transition.py)** checks balances and shortage responses. Passing these checks leaves the local prices, skills and demand to be verified.

The runnable Baghdad baseline links published municipal records to mapped geography, a civic-work intake review and a verified local backup restore. A full service case depends on authorised funding, work, receiving and payment records. [Run and verification instructions](docs/Baghdad_Reference_Run.md)

The Karrada collection lead now has a source register, and an offline reviewer checks the links in an authorised field packet. The reviewer produces a restricted receipt for document review and reconciliation. [Field intake](docs/Baghdad_Reference_Run.md#review-a-restricted-field-packet)
