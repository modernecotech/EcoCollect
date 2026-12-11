# Consolidation plan for the four projects

Bring EcoCollect, Cylinder Seal, OpenSourceRail and OpenSourceDataCentre together through shared project records, reusable delivery methods and a clear public introduction in each repository. Baghdad is the reference city. Start with actual municipal records and the existing OpenSourceRail Baghdad planning baseline, then use authorised operational records to prove the handoffs. Each project keeps its own repository, installation, release process and decision owners. The [Baghdad development plan](EcoCollect_Integrated_Development_Plan.md) defines the interfaces, backlog and field gates.

The first public baseline connects published municipal rows, mapped geography, civic-work intake status and a restore receipt. EcoCollect owns the versioned Baghdad interface schemas and tests the public handoffs in CI against exact companion commits. The field-service trace depends on the authorised records listed in the [Baghdad reference run](Baghdad_Reference_Run.md).

| Project | Working evidence | Remaining gate |
| --- | --- | --- |
| EcoCollect | Accepted Baghdad dossier, companion upgrade replay and restricted intake checks. [Runbook](Baghdad_Reference_Run.md) | Authorised field delivery, custody, reconciliation and measured outcomes. |
| Cylinder Seal | Civic-work assessment and analytics-library CI. [Workflow](https://github.com/modernecotech/cylinder_seal/blob/main/.github/workflows/ci.yml) | Wider application and database verification for deployed components. |
| OpenSourceRail | Versioned Baghdad geography, planning evidence and reproducible publication. [GIS exchange](https://github.com/modernecotech/OpenSourceRail/blob/main/docs/gis/README.md) | Survey, engineering and railway acceptance for the proposed works. |
| OpenSourceDataCentre | Infrastructure design, assurance CI and a PostgreSQL-backed public API recovery rehearsal. [Recovery procedure](https://github.com/modernecotech/OpenSourceDataCentre/blob/main/docs/commissioning/backup-restore-test.md#baghdad-public-api-recovery) | Cross-host recovery for the agreed service, restricted tenant access and approved recovery objectives. |

## What the projects can do together

| Project | Responsibility | What the other projects can use |
| --- | --- | --- |
| **EcoCollect** | Environmental operations, funded service assignments, independent verification, material custody, settlement reconciliation and outcome measurement. | Records of delivered services, actual costs and environmental outcomes for investment decisions and future service planning. |
| **Cylinder Seal** | Economic modelling, programme and investment screening, civic-work rules and benefit auditing. | A consistent way to compare investment proposals, verify that commitments are funded and distinguish spending, confirmed settlement and measured benefit. [Civic-work model](https://github.com/modernecotech/cylinder_seal/blob/main/docs/national-civic-work-system.md) · [Benefit auditing](https://github.com/modernecotech/cylinder_seal/blob/main/docs/benefit-realization-and-claim-audit.md) |
| **OpenSourceRail** | Mobility planning, geography, engineering, local manufacturing, matched supplier enquiries and railway operations. | Versioned Baghdad planning data and delivery methods for comparing access, specifying equipment and tracking assets through procurement and maintenance. [Baghdad metropolitan study](https://github.com/modernecotech/OpenSourceRail/blob/main/cities/Baghdad/METROPOLITAN-NETWORK.md) · [GIS exchange](https://github.com/modernecotech/OpenSourceRail/blob/main/docs/gis/README.md) |
| **OpenSourceDataCentre** | Hosting profiles, infrastructure lifecycle, tenant isolation, commissioning and recovery practices. | A way to deploy separately managed services, record operating costs and demonstrate that workloads and backups can be recovered. [Delivery controls](https://github.com/modernecotech/OpenSourceDataCentre/blob/main/docs/delivery/README.md) · [Commissioning register](https://github.com/modernecotech/OpenSourceDataCentre/blob/main/docs/commissioning/commissioning-evidence-register.md) |

The first shared case is a bounded Baghdad waste collection or litter-maintenance service. OpenSourceRail supplies versioned geographic context and identifies which layers are proposals. EcoCollect selects an authorised service area, routes work on existing roads and records independent verification and receiving-facility evidence. Cylinder Seal assesses the funding and civic-work evidence and reads reconciled settlement. OpenSourceDataCentre supplies the deployment and recovery records. A reviewer can follow one project dossier from the service need through delivery, cost and measured result. Missing approvals, records and confirmations have explicit statuses.

Use the same dossier to answer broader investment questions. Compare current service, improvements to an existing site and a separately costed new facility. Bring together road access, verified local supplier capacity, water and power needs, digital operating cost, maintenance obligations and actual funding. Record who pays, which benefits were measured and what assumptions drive the result. Rail and water proposals retain their own engineering approvals and local operating authority. Reusable work includes drawings, matched-bid requirements, inspection methods, training materials and maintenance practices. Each sector qualifies the parts and processes it puts into service.

## Consolidate at the appropriate level

| Area | First consolidation | Evidence required before extending it |
| --- | --- | --- |
| **Public documentation** | Give all four front READMEs the same navigation heading and a short account of the Baghdad case. Make EcoCollect's plans the shared reference and leave each project responsible for its own capability and maturity statements. | Check every link, describe each project in terms its audience recognises and label the joint case by its evidence and release status. |
| **Data and contracts** | Begin with versioned files and approved evidence references. Agree project, geography, asset, contract, work, settlement and deployment identifiers and their source revisions. Keep schema ownership and compatibility tests alongside the first integration in EcoCollect. | The same authorised record can be traced to its owner and replayed with stable results. Nulls, pending records, changed boundaries and competing source revisions remain visible. |
| **Delivery and procurement** | Try one common structure for requirements, bid comparisons, delivered quantities, inspection and lifecycle cost on a small service or equipment package. Keep each project's existing tools and adapt their outputs. | Two responsible teams can use the same output without losing source, licence, units or acceptance scope. Acceptance and maintenance remain with the relevant owner. |
| **Deployment and operations** | Apply one OSDC deployment profile on existing capacity. Use separate identities, data stores and budgets for the involved workloads, with reviewable deployment and restore evidence. | A clean-environment restore, permission tests and partner-outage rehearsal succeed. Civil, railway and water controls operate through their own approved local systems. |
| **Software reuse** | Keep domain adapters in their owning repositories. A small `platform-automation` repository can host reusable CI, documentation checks, tool installation and evidence packaging once at least two of the four projects need the same implementation. | Two identified consumers, versioned compatibility tests, agreed maintainership, documented upgrade and rollback paths and a licence review. |

Keep the public dossier to approved summaries, artifact references and source provenance. Leave detailed payroll, private reports, supplier submissions, credentials and operational controls with their custodians. An existing safety system, settlement provider or infrastructure control plane remains authoritative for its own operations. Shared event delivery should produce a single effect on replay and retain a correction trail. The technical rules and acceptance tests live in the [Baghdad development plan](EcoCollect_Integrated_Development_Plan.md#3-contracts-to-build-first).

## Work in this order

1. **Align the public entry points.** Review the four README sections with their maintainers. Record each project's public repository, current maturity and contribution to the Baghdad case. Verify the navigation between the four projects.
2. **Inventory data and owners.** Identify the authorities, operators, funders, custodians and reviewers for the first case. Pin Baghdad source revisions and identify where real records can be accessed under approved terms. Record what each project can export or import today and who will own changes to each handoff.
3. **Build one trace across the four projects.** Assemble an initial dossier from real public Baghdad records and existing planning data. Add one authorised service case when its funding, work, receiving and payment records are available. Reuse existing civic-work checks, GIS exports and commissioning evidence formats. Replay in isolation and publish only approved evidence. Compare the planned result with actual records and explain differences.
4. **Make the trace repeatable.** Add contract tests in the owning repositories, a compatibility manifest linking tested revisions and a single way to rerun the dossier. Check failed and duplicate deliveries, incomplete evidence, changed planning revisions, restore and independent operation during outages. Record replay limits and operator fallback procedures.
5. **Run a controlled field pilot and decide whether to expand.** Scope work to an authorised Baghdad service area using real partner and receiving records, funded obligations and independent verification. Compare service reliability, worker settlement, custody and environmental measures against the baseline. Add nearby service areas, local manufacturing packages or further water and hosting workloads when the corresponding readiness gates pass. Keep Baghdad as the reference case while making geography and authority configurable.

| Milestone | Accountable lead | Acceptance |
| --- | --- | --- |
| Public introductions aligned | Each repository maintainer | One visible, project-specific integration section per README. Companion links resolve and the wording separates available project capabilities from the planned shared case. |
| Common Baghdad case specified | EcoCollect integration lead and Baghdad data steward | Versioned source list, responsible owners, authorised data scope, first case boundary and open inputs. |
| Four-project evidence trace | Integration lead with all four maintainers | One dossier ties supply of evidence to each owning project. Replayed records produce consistent results. Settlement and service outcomes appear at their supported status. |
| Ready for field service | Responsible field operator, funding owner and independent reviewer | Verified authority, operating budget, receiving route, service continuity, provider reconciliation and recovery evidence for the agreed scope. |

## Front README structure and publishing order

Each README keeps its own introduction and adds a visible **How the projects work together** section. The section explains who does what, how the project connects to the other three and what the first Baghdad case is intended to show. It links to relevant work already present in that repo.

| Front README | Main idea to make visible | Where to send an interested reader |
| --- | --- | --- |
| **EcoCollect** | A real environmental service ties municipal need, funding, geography, field delivery and accountable operating records together. | The specification, this consolidation plan and the Baghdad development plan. |
| **Cylinder Seal** | Civic-work and investment models can evaluate real service work and reviewed engineering or infrastructure costs. | The civic-work and benefit-audit docs, with companion links to the source projects. |
| **OpenSourceRail** | Baghdad mapping, lifecycle costing and local manufacturing methods support related projects on the same city evidence. | The Baghdad study, GIS exchange and supplier comparison, with railway-specific ownership clear. |
| **OpenSourceDataCentre** | Existing hosting and commissioning practices can support separately managed service, economic and engineering workloads. | The delivery controls and commissioning evidence register, with the current adapter maturity described in the repo. |

Use EcoCollect's public repository as the shared reference for the consolidation plan and Baghdad runbook. Review public wording and licences with the maintainers. Link joint announcements to reviewed work, a tagged cross-project manifest and the appropriate public dossier. Check the rendered GitHub pages, README anchors and source links at each release. [EcoCollect on GitHub](https://github.com/modernecotech/EcoCollect)

Use `main` as the delivery branch in all four repositories. Fetch it before integrating, stage the intended release files, and run the project and cross-repository checks. Keep unrelated working-tree edits separate. Deliver through a fast-forward or the repository's required merge process, then verify that GitHub `main` contains the tested commit. Record released companion revisions in the next EcoCollect reference manifest.

## Release checks

These jobs run on every pull request. Use their GitHub check names when configuring required status checks.

| Project | GitHub checks | Responsible role and scope |
| --- | --- | --- |
| EcoCollect | `baghdad` | Integration maintainer for accepted pins, public handoffs, restore and restricted intake tests. |
| Cylinder Seal | `civic-work-and-analytics` | Economic software maintainer for the civic-work adapter and analytics library. |
| OpenSourceRail | `live-coherence`, `report` | Rail maintainers for specification coherence and standards evidence. Engineering workflows with path filters supply additional evidence for the relevant change. |
| OpenSourceDataCentre | `Assurance Evidence Bundle`, `Dependency Vulnerability Audit` | Platform maintainers for workspace verification, scanner coverage and the independent dependency audit. |

For an EcoCollect companion upgrade, run the candidate replay before changing the accepted manifest and attach the resulting execution receipt to the review. The accepted baseline runs on the proposed manifest in normal CI. [Upgrade replay](Baghdad_Reference_Run.md#test-a-companion-upgrade)
