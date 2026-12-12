# EcoCollect

EcoCollect simulates how a community funds, delivers and maintains environmental services. Its Baghdad digital twins connect collection and material custody to civic-work finance, a proposed railway and a locally operated data service. Published data sets the baseline. The simulator supplies the people, work orders, assets, disputes and payments for each scenario.

**[Baghdad and Kisumu city workbench](studies/city-twins-r2/GUIDE.md).** Explore the full proposed Baghdad railway, compare neighbourhood collection and recovery options, and follow their effects on budgets, workshops and households. [Download the offline Arabic–English release](https://github.com/modernecotech/EcoCollect/releases/download/city-twins-2026-12-r2/City-Twins-2026-12-R2.zip), extract it and open `index.html`. The [source register](studies/city-twins-r2/sources.json) identifies the observations and assumptions behind the simulated results.

**[Explore the Baghdad digital twins](twin/README.md).** Compare existing provision, workshop rehabilitation and fleet expansion through a receiving closure, equipment failure, budget cut or power outage. The public service image serves the interactive dashboard at `/baghdad/twin`.

[Read the public Karrada evidence](docs/Baghdad_Collection_Case.md) to see the data behind the simulation. [Find your task in the four-project roadmap](docs/EcoCollect_Consolidation_Plan.md#from-the-public-case-to-an-operating-service).

**[Iraq national resource study](national/README.md).** The national comparison uses the reconciled Baghdad account from City Twins R2. EcoCollect supplies the physical assumptions and resource equations. The original city release remains independently reproducible.

## Project documents

- [Integrated development specification](docs/EcoCollect_Integrated_Development_Specification.md)
- [Baghdad integration and development plan](docs/EcoCollect_Integrated_Development_Plan.md)
- [Consolidation plan for the four projects](docs/EcoCollect_Consolidation_Plan.md)
- [Run the Baghdad public evidence dossier](docs/Baghdad_Reference_Run.md)
- [Deploy and restore the public evidence API](https://github.com/modernecotech/OpenSourceDataCentre/blob/main/docs/commissioning/backup-restore-test.md#baghdad-public-api-recovery)

The specification records the earlier Samawah reference case. The development plan governs the Baghdad implementation sequence.

## How the projects work together

EcoCollect is the proposed field service layer. It connects municipal needs to funded work, verifies what was delivered and records where collected materials went.

- **Cylinder Seal** provides civic-work, investment and benefit-audit models for assessing service evidence and reconciling what was funded, paid and achieved. [Cylinder Seal](https://github.com/modernecotech/cylinder_seal)
- **OpenSourceRail** provides Baghdad planning data and methods for comparing access, lifecycle costs and local supplier options. [OpenSourceRail](https://github.com/modernecotech/OpenSourceRail)
- **OpenSourceDataCentre** provides hosting, deployment and recovery methods for operating the services and protecting their records. [OpenSourceDataCentre](https://github.com/modernecotech/OpenSourceDataCentre)

The runnable Baghdad baseline links published municipal records to mapped geography, a civic-work intake review and a verified local backup restore. A full service case depends on authorised funding, work, receiving and payment records. [Run and verification instructions](docs/Baghdad_Reference_Run.md)

The Karrada collection lead now has a source register, and an offline reviewer checks the links in an authorised field packet. The reviewer produces a restricted receipt for document review and reconciliation. [Field intake](docs/Baghdad_Reference_Run.md#review-a-restricted-field-packet)
