# Consolidation plan for the four projects

**Current delivery mode · digital twins.** The four-project simulator runs without partner authorisation or field records. It uses public quantities and explicit assumptions to trace a complete simulated year, including disrupted service, repairs, receiving, disputes and payment. Gates for an actual field pilot apply if a partner later chooses to operate one. [Run, compare and challenge the twins](../twin/README.md)

Bring EcoCollect, Cylinder Seal, OpenSourceRail and OpenSourceDataCentre together through shared project records, reusable delivery methods and a clear public introduction in each repository. Baghdad is the reference city. Start with actual municipal records and the existing OpenSourceRail Baghdad planning baseline, then use authorised operational records to prove the handoffs. Each project keeps its own repository, installation, release process and decision owners. The [Baghdad development plan](EcoCollect_Integrated_Development_Plan.md) defines the interfaces, backlog and field gates.

The first public baseline connects published municipal rows, mapped geography, civic-work intake status and a restore receipt. EcoCollect owns the versioned Baghdad interface schemas and tests the public handoffs in CI against exact companion commits. The field-service trace depends on the authorised records listed in the [Baghdad reference run](Baghdad_Reference_Run.md).

| Project | Working evidence | Remaining gate |
| --- | --- | --- |
| EcoCollect | Accepted Baghdad dossier, companion upgrade replay and restricted intake checks. [Runbook](Baghdad_Reference_Run.md) | Authorised field delivery, custody, reconciliation and measured outcomes. |
| Cylinder Seal | Civic-work assessment and analytics-library CI. [Workflow](https://github.com/modernecotech/cylinder_seal/blob/main/.github/workflows/ci.yml) | Wider application and database verification for deployed components. |
| OpenSourceRail | Versioned Baghdad geography, planning evidence and reproducible publication. [GIS exchange](https://github.com/modernecotech/OpenSourceRail/blob/main/docs/gis/README.md) | Survey, engineering and railway acceptance for the proposed works. |
| OpenSourceDataCentre | Infrastructure design, assurance CI and public API recovery onto an independent Debian guest. [Recovery evidence](https://github.com/modernecotech/OpenSourceDataCentre/blob/main/docs/commissioning/evidence/baghdad-clean-host-recovery.json) | Recovery at an approved deployment site, restricted tenant access and approved recovery objectives. |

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

## From the public case to an operating service

Help communities turn public resources into reliable services, productive local businesses and maintainable infrastructure. A resident should be able to find what was promised, a workshop should be able to quote for a defined job, and a funder should be able to compare recurring costs against observed results.

**Baghdad is the reference for the joint programme.** Karrada is a lead for records review. The older EcoCollect Samawah specification and Cylinder Seal's Samawah / Al-Muthanna civic-work pilot proposal have separate scopes. A field launch in either location requires a named local authority, operating budget and service owner. [Cylinder Seal pilot proposal](https://github.com/modernecotech/cylinder_seal/blob/253388b04fb87ad502367e85d11829a2fe999ce2/PILOT_DESIGN.md)

| Start here | First task |
| --- | --- |
| Understand the programme | Use the project table above to identify who makes the decision you care about. |
| Use a service | Read the [Karrada collection case](Baghdad_Collection_Case.md). Check whether your question concerns published evidence, a missed collection or a payment dispute. |
| Supply or deliver work | Examine a [Rail supplier package](https://github.com/modernecotech/OpenSourceRail/blob/948411c8b00ee8b9bdc42314d97269c1bd654386/cities/Baghdad/engineering/simulation/audit-production-guide.md) with a workshop. Identify which drawing, inspection or repair requirement it needs before quoting. |
| Plan or fund a project | Use the [investment and operating plan](EcoCollect_Integrated_Development_Plan.md) to compare existing provision, rehabilitation and new build with the same demand and cost assumptions. |
| Build or operate the system | [Replay the accepted dossier](Baghdad_Reference_Run.md) and exercise the database restore before publishing a release. |

### Three journeys to demonstrate

| Journey and responsible roles | Handoffs to demonstrate | How to decide it works |
| --- | --- | --- |
| Neighbourhood collection · EcoCollect and a municipal service owner | Resident requests service in person or remotely. Dispatcher assigns funded work. Independent verifier checks delivery. Facility records acceptance or rejection. Finance reconciles payment. A named desk handles a missed collection or disputed decision. | Trace one authorised job and one exception. Ask a resident and worker to find the next action unaided. Record handoff time, unresolved complaints, payment delay, operating cost and observed service change. |
| Supply and maintain an asset · Rail engineering owner, buyer and workshop | Issue one revision-controlled drawing, quantities, tooling and training needs, inspection criteria, payment terms and repair instructions. Workshop quotes or identifies a capability gap. | Buyer can compare quotations on the same scope. Inspector and maintainer can identify acceptance evidence and the person responsible for repairs. |
| Choose an investment · Municipality, community representatives and Cylinder Seal assessment lead | Compare existing provision, rehabilitation and a new facility. Record capital and recurring costs, maintenance, beneficiaries, funding and uncertainties. OSDC supplies the digital operating cost. | A decision-maker can explain the selected option, what would change the decision under lower funding or higher demand, and who can challenge it. |

For each journey, record the place, decision owner, beneficiaries, alternatives, service commitment, due date, cost and acceptance conditions. Keep a dated history of decisions, corrections and disputed items. Name the support route, response expectation, maintenance owner, recurring funding and replacement responsibility. Mark each result with its evidence date and maturity (proposal, calculation, software demonstration, commissioned installation or operating service). Describe the actual check, such as file integrity, independent delivery inspection, reconciled payment or measured benefit.

### Delivery order and acceptance

The windows below start when the responsible people take up the work. Field milestones depend on partner authority and access to records.

| Window | Owner and deliverable | Completion evidence |
| --- | --- | --- |
| First two weeks | Maintainer publishes the common entry points, Baghdad case and capability labels. Platform and service maintainers run the API and restore checks on both releases. | A newcomer can find their task. CI builds the image, loads accepted data, verifies responses and privileges and restores a fresh database. A failed rehearsal retains diagnostics. Confirm required check names on each main branch and record the review arrangement appropriate to its maintainer count. |
| Weeks 2–4 | EcoCollect lead tests the case walkthrough with residents, dispatchers, workers and receiving staff, including assisted and offline use. OSDC defines publication and rollback. | Record task completion and unclear handoffs. A release descriptor identifies dossier hash, image digest, profile digest, schema, CI run and recovery receipt. Load a candidate into a separate database, switch the published service, then return to the previous image and database and verify its response digest. |
| Weeks 4–8 | Municipal service owner, funder, verifier, receiving facility and finance reconciler trace one authorised job. | Link authority, funding, assignment, independent decision, custody and reconciled payment. Walk a dispute through correction, escalation and resolution. Record only approved public outcomes. |
| Weeks 6–10 | Rail and Cylinder Seal leads demonstrate one supplier package and one investment comparison. | A workshop responds against the issued revision. A decision-maker explains the selected option and its recurring costs. Map applicable contracting and project fields to OCDS and OC4IDS before expanding the common record. |
| Weeks 8–12 | Service owner packages a district kit with forms, training, equipment, operating costs and a printable commitments report. | A second team identifies local dependencies and completes a rehearsal with recorded assistance. |
| After two demonstrated users | EcoCollect and OSDC maintainers pilot a common versioned execution-receipt schema and validator for replay and recovery. | Both pipelines accept their known-good receipts and reject incompatible or incomplete ones. Agree maintainership, compatibility and rollback before extracting shared automation. |

Keep wider product work accountable to an actual user. A retailer needs a costed sample day before adopting refill or wash services. Water treatment needs a bounded operator brief and water accounting needs an authority-led study. A hosting customer needs onboarding, support, price basis, export and exit terms. Independent-site recovery and restricted tenant isolation need separate commissioning evidence. Cylinder Seal's wider application needs database and dashboard checks and an explanation of which economic options depend on institutional changes. Choose the next experiment when a participant can use its result.

### Release evidence from December 2026

The [publication exercise](https://github.com/modernecotech/OpenSourceDataCentre/tree/510d03eb4950bc3db7e261e751bcbb8b6e29dd5e/docs/commissioning/evidence/baghdad-publication) promoted the reviewed Rail exporter update and returned to the previous snapshot. Both public images and databases came from successful CI runs. EcoCollect replay and OSDC recovery use the same [versioned receipt validator](https://github.com/modernecotech/platform-automation/tree/v1.0.0). The first field decision remains with the procurement custodian and service owner. Their authority and linked work records are needed for verified delivery, custody and settlement. [Public case and outstanding records](Baghdad_Collection_Case.md)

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

Each repository runs these checks on pull requests and branches matching `verify-main/**`. With one maintainer, the release rule requires the GitHub Actions checks and allows zero external approvals. For direct delivery, push the intended commit to a fresh verification branch, wait for all required checks on that SHA, then fast-forward `main` to the same commit. A new commit needs its own checks.

```bash
git push origin HEAD:refs/heads/verify-main/my-change
# After the required GitHub checks pass for this exact HEAD:
git push origin HEAD:main
```


| Project | GitHub checks | Responsible role and scope |
| --- | --- | --- |
| EcoCollect | `baghdad`, `Baghdad API and recovery` | Integration maintainer for accepted pins, public handoffs, restore and restricted intake tests. |
| Cylinder Seal | `civic-work-and-analytics` | Economic software maintainer for the civic-work adapter and analytics library. |
| OpenSourceRail | `live-coherence`, `report` | Rail maintainers for specification coherence and standards evidence. Engineering workflows with path filters supply additional evidence for the relevant change. |
| OpenSourceDataCentre | `Assurance Evidence Bundle`, `Dependency Vulnerability Audit`, `Baghdad API and recovery` | Platform maintainers for workspace verification, scanner coverage and the independent dependency audit. |

For an EcoCollect companion upgrade, run the candidate replay before changing the accepted manifest and attach the resulting execution receipt to the review. The accepted baseline runs on the proposed manifest in normal CI. [Upgrade replay](Baghdad_Reference_Run.md#test-a-companion-upgrade)
