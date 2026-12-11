# EcoCollect

EcoCollect is an environmental services and circular economy project. It covers work scheduling, materials custody, service verification and environmental monitoring. Baghdad is the reference city for development, using published municipal data and authorised operational records.

[Read the Karrada collection case](docs/Baghdad_Collection_Case.md) to see what a resident can establish about funding, collection, custody and payment. [Find your task in the four-project roadmap](docs/EcoCollect_Consolidation_Plan.md#from-the-public-case-to-an-operating-service) to use a service, supply work, compare investments or operate the software.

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
