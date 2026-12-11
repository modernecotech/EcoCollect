# EcoCollect — Integrated Environmental and National Development System

> **Historical Samawah specification.** The [Baghdad development plan](EcoCollect_Integrated_Development_Plan.md) governs implementation. Start with the [Baghdad reference run](Baghdad_Reference_Run.md) for the current evidence and interfaces.

**Master development specification and implementation brief**  
**Version:** 0.1 — consolidated concept and development baseline  
**Date:** 10 December 2026  
**Primary reference implementation:** Samawah, Al-Muthanna, Iraq; scalable to other Iraqi governorates and other countries.  
**Companion projects:** [Cylinder Seal](https://github.com/modernecotech/cylinder_seal), [OpenSourceRail](https://github.com/modernecotech/OpenSourceRail), [OpenSourceDataCentre](https://github.com/modernecotech/OpenSourceDataCentre).

> This is the consolidated scope of the EcoCollect development discussion, not a transcript. It is intended to be usable as the initial master specification for engineering, software development, research, prototyping, procurement and pilot implementation. The project is a proposal, not an approved government programme or a certified engineering design. Proposed prices, capacities, configurations and schedules are feasibility inputs, not commitments. Do not convert them into production claims without evidence.

## 0. How to use this specification

- Treat **MUST** as a proposed mandatory design or safety requirement; **SHOULD** as a preferred design approach; **MAY** as an option for feasibility assessment. These are requirements for the proposed project, not statements of current law.
- Keep the entire scope in view, but implement incrementally. Do not build every module or appliance at once.
- Evidence tags: **V** = checked source or repository content for this consolidation; **R** = reported in earlier research, not independently refreshed here; **A** = illustrative assumption or design target; **D** = design decision/proposed requirement; **U** = unknown requiring field, buyer, legal or engineering validation. A verified announcement does not establish that a facility has commissioned or is buying material.
- Maintain a machine-readable assumptions and evidence register in the eventual repository. Each parameter must have units, geography, period, provenance, confidence, status and owner. Replace assumptions with measurements without silently changing previous runs.
- Reuse existing lawful payment, industrial, utility and telecommunications services. The standalone EcoCollect pilot must not depend on the national adoption of Cylinder Seal, a new railway or a new datacentre.
- No repository has been modified in preparing this document. The architecture, proposed APIs and backlog below are development instructions, not a representation that these interfaces already exist.

### Contents

1. [Mission, principles and outcomes](#1-mission-principles-and-outcomes)
2. [Operating environment and evidence](#2-operating-environment-and-evidence)
3. [Organisation and scope](#3-organisation-and-scope)
4. [Geography, jurisdiction and equitable service](#4-geography-jurisdiction-and-equitable-service)
5. [EcoWork: freelance services and logistics](#5-ecowork-freelance-services-and-logistics)
6. [EcoHome and EcoJunior](#6-ecohome-and-ecojunior)
7. [EcoRefill and EcoWash](#7-ecorefill-and-ecowash)
8. [EcoStation and EcoPoint hardware](#8-ecostation-and-ecopoint-hardware)
9. [EcoCycle: materials and markets](#9-ecocycle-materials-and-markets)
10. [EcoHub, repair and local manufacturing](#10-ecohub-repair-and-local-manufacturing)
11. [EcoRiver, EcoGreen, EcoFarm and EcoProtect](#11-ecoriver-ecogreen-ecofarm-and-ecoprotect)
12. [EcoWater: rapid wastewater interception and treatment](#12-ecowater-rapid-wastewater-interception-and-treatment)
13. [EcoReserve: nationally coordinated water storage](#13-ecoreserve-nationally-coordinated-water-storage)
14. [Financial sustainability and scenario models](#14-financial-sustainability-and-scenario-models)
15. [Governance, law, safety and abuse resistance](#15-governance-law-safety-and-abuse-resistance)
16. [Software, data and integration contracts](#16-software-data-and-integration-contracts)
17. [Cylinder Seal integration](#17-cylinder-seal-integration)
18. [OpenSourceRail integration](#18-opensourcerail-integration)
19. [OpenSourceDataCentre integration](#19-opensourcedatacentre-integration)
20. [Shared national engineering and industrial infrastructure](#20-shared-national-engineering-and-industrial-infrastructure)
21. [Samawah demonstrator and rollout](#21-samawah-demonstrator-and-rollout)
22. [Development backlog and acceptance gates](#22-development-backlog-and-acceptance-gates)
23. [Measurement, validation and test plan](#23-measurement-validation-and-test-plan)
24. [Open decisions, risk register and next actions](#24-open-decisions-risk-register-and-next-actions)
25. [International precedents and source register](#25-international-precedents-and-source-register)

---

## 1. Mission, principles and outcomes

### 1.1 Mission

Build a **non-profit environmental services and circular economy infrastructure** that enables every Iraqi city, village and the land and waterways between settlements to become cleaner, healthier, more attractive and more resource-secure. Use decentralised local enterprise and voluntary participation for ordinary services, domestic manufacturing and open engineering for physical equipment, and nationally coordinated, professionally operated systems for strategic water resources.

EcoCollect began as a flexible waste collection and municipal service marketplace. Its evolved objective is not to maximise collected tonnes but to **reduce the need for collection and environmental remediation**, while ensuring universal access to safe waste disposal and maintaining reliable public services. It should reduce dependence on perfect government cooperation, perfect enforcement or universal environmental awareness.

### 1.2 Waste and resource hierarchy

1. Prevent unnecessary consumption and waste; preserve food safely and avoid spoilage.
2. Eliminate unnecessary packaging; refill and reuse durable containers.
3. Process suitable organic material at home or locally where safe.
4. Repair, exchange and reuse goods before recycling them.
5. Separate, aggregate and sell materials that genuinely reach end of life.
6. Treat and safely dispose of residual and hazardous waste through qualified services.
7. Use verified savings and separately funded services to restore public spaces, rural land and watercourses.

Economic incentives MUST support this order. No actor should make more money simply because a city becomes dirtier, a river becomes more polluted, or families generate more packaging. Pay for maintained conditions and verified services, not just volume. Recycling facilities are an outlet for unavoidable waste, not a reason to generate additional waste.

### 1.3 Core requirements

| ID | Requirement |
|---|---|
| PR-01 | Zero platform commission on agreed operator task payments. Administrative and infrastructure costs are funded transparently and separately. |
| PR-02 | Voluntary participation; no compulsory civic work, no loss of social protection or citizen entitlements for non-participation. |
| PR-03 | Paid work for adults, fair net earnings, genuine choice of assignments, guaranteed baseline service through separately contracted coverage. |
| PR-04 | Children may participate in safe, supervised household activities and receive family-approved pocket money; no child labour marketplace, quotas, hazardous waste work or public waste picking. |
| PR-05 | Include rural areas, intermediate land, roadsides, canal banks, drainage ditches, riverbanks and disputed jurisdictions. No report is rejected simply because it falls outside a town boundary. |
| PR-06 | Use financial convenience, visible service and reliable access to influence behaviour; do not assume public environmental concern. |
| PR-07 | First use and rehabilitate existing assets, shops, trucks, workers, workshops, recyclers, water plants and regulators; only add infrastructure where justified. |
| PR-08 | Open-source software and open engineering where feasible; local manufacture, repair, interchangeable parts and low lifecycle cost. |
| PR-09 | Separate public-interest funding, commercial revenue, household rewards, refundable deposits and actual distributable surplus. Avoid double counting. |
| PR-10 | Safety and regulatory controls are independent of AI, market incentives, cloud availability and financial settlement. |
| PR-11 | Protect citizens, operators and whistleblowers; use minimal personal data and independent verification. |
| PR-12 | National river operations remain under legally authorised water authorities; local participation must not fragment basin-level allocations. |
| PR-13 | Measure water quality, water balance, ecological outcomes, equity and cost; do not confuse visual cleanliness with health, or higher river levels with new water. |
| PR-14 | Modular deployments must work with limited internet, unreliable electricity, extreme heat, dust, constrained water supplies and uneven institutional capacity. |

### 1.4 Intended results

- Less waste generated per household; less litter entering canals and rivers; less open burning and informal dumping.
- Affordable refill products and useful household compost; improved household purchasing power.
- More stable earnings for adult independent operators and qualified environmental technicians; pathways to formal skilled work.
- Higher-quality feedstock for Iraqi industry, domestic value added, fewer unnecessary imports and competitive alternative export outlets.
- Safe wastewater interception, reduced pollutant loads, reliable downstream flows and improved drought resilience.
- More shade, healthier vegetation, restored land and better access to public amenities.
- Transparent expenditure, maintenance obligations, verified assets, accessible complaint channels and fewer opportunities for abuse.

## 2. Operating environment and evidence

### 2.1 Iraqi conditions

The model must function when municipal services are incomplete, government payments are late, administrative responsibility is disputed, enforcement is weak, existing contractors resist reform, citizens litter even where bins exist, businesses seek cheap disposal, and some participants exploit rewards. Do not treat apathy as universal or inherently cultural: service availability, affordability, habit, trust and local conditions all matter.

| Evidence | Finding and interpretation | Status |
|---|---|---|
| Iraqi Commission of Statistics and GIS, 2025 municipal services, published 2026 [S01] | Federal report: 93.5% urban, 16.0% rural, 68.6% overall served. Service coverage is not a measure of disposal safety or reliability. | V |
| Al-Muthanna, same report [S01] | 1,043,087 residents; 414,413 reported served; 628,674 unserved. Coverage 39.7% overall, 92.9% urban, 3.7% rural; 12 municipal institutions. | V |
| Al-Muthanna collected ordinary waste | Earlier review reported ~558 t/day. Confirm Table 5 and classification when building baseline. | R |
| Municipal boundaries | Earlier review identified restrictions on municipal duties beyond master-plan boundaries under Municipal Administration Law 165/1964. Verify current legal interpretation and agency duties. | R/U |
| Iraqi household behaviour | Arab Barometer 2021–2022 survey: among bottle reusers, reported reasons approximately 55% saving money, 19% convenience, 18% environmental protection, 7% other (rounded). Not current or a measure of all citizens. | R |
| Waste composition | Basra research (SEI 2025) cited ~55–67% food waste; Samawah study (2020) identified organics as major stream. Local sample needed by season and neighbourhood. | R |
| Water and sanitation [S02] | World Bank concept-stage document dated 25 May 2026: sewer coverage below 30%; over 70% of urban sewage discharged untreated; high non-revenue water and fragmented mandates. | V |
| Water storage [S03] | UN snapshot 5 June 2026: live storage recovered from ~3.5 to ~20 billion m³, less than one-fifth of >100 billion m³ capacity. Not current storage. | V |
| Safety | UNAMI reporting previously identified severe risks for informal waste workers at Samawah landfill, including unexploded ordnance. Field safety screening and protection essential. | R |

### 2.2 Design response to real-world behaviour

| Barrier | Response |
|---|---|
| No environmental motivation | Cheaper refill prices, convenient collection, verified rewards and visible improvements. |
| Lack of trust | Service first; published prices and schedules; prompt payment; simple complaints and refunds. |
| No access to proper disposal | Provide accessible alternatives before seeking enforcement. |
| Unfunded statutory duties | Register responsibility, document funding gaps, seek legally authorised agreements and contingency funds. |
| Existing informal livelihoods | Integrate and train collectors; do not displace them unnecessarily. |
| Limited government cooperation | Independent permitted services and commercially funded routes can operate alongside cooperative and fully integrated models. |
| Heat, dust, water scarcity | Shade, durable hardware, low water consumption, local spares, safe summer operating practices. |
| Intermittent power/connectivity | Passive household equipment, offline-first apps, store-and-forward telemetry, independent local safety controls. |

## 3. Organisation and scope

### 3.1 Institutional model

Establish EcoCollect as an independent non-profit organisation (appropriate Iraqi legal form and asset lock to be determined), with worker/community representation, independent finance and technical oversight, participating public authorities and transparent rules. Private businesses may earn profits through manufacturing, collection, processing, repair, refill retail and qualified specialist contracting. EcoCollect itself does not extract a percentage from operator earnings; reasonable cost-recovery arrangements are separately stated.

Separate the following roles:

- **Commissioner/funder:** defines authorised scope, service standards, budget and legal authority.
- **Platform:** publishes work, maintains registries, applies transparent rules, coordinates and reconciles records.
- **Operator:** accepts and completes eligible work independently or as part of a contracted team.
- **Receiver/buyer:** accepts material, verifies quality and weight, pays agreed purchase price.
- **Verifier:** independently samples physical results and identifies non-compliance; cannot approve own work.
- **Licensed payment service:** settles authorised payments; protects customer funds.
- **Regulator/auditor:** independently checks legality, accounts, environmental standards, worker rights and outcomes.

Support three concurrent deployment modes: (1) independent permitted private/community services, (2) cooperative public contracts for specific areas and (3) integrated multi-agency operation. Strategic waterways and safety-critical infrastructure require statutory authority regardless of mode.

### 3.2 Programme catalogue

Use these as capabilities in one ecosystem, not a separate company or app for each.

| Module | Scope | Primary users / funding |
|---|---|---|
| EcoHome | Composting, separation, household resource efficiency, simple starter kits | Families; equipment sales at cost/subsidies |
| EcoJunior | Safe household circular-economy education, savings and gardening | Families, schools; family-approved proceeds |
| EcoStation | Modular household and shop physical appliances | Households, shops, workshops |
| EcoPoint | Neighbourhood waste banks, drop-off and container returns | Existing retailers; handling agreements |
| EcoRefill / EcoShop | Refill dispensing, standard reusable-container pools | Retailers, producers, customers |
| EcoWash | Compact water-efficient validated cleaning/sanitising equipment | Retailers, restaurants, washing hubs |
| EcoClean / EcoCollect | Scheduled residual and recyclable collection; municipal maintenance | Households, public and commercial contracts |
| EcoWork | Adult environmental task marketplace, skills and verification | Operators; Cylinder Seal civic-work interface |
| EcoCycle | Material classification, trading, buyer specifications, logistics | Collectors, processors, factories |
| EcoRepair | Reuse, repair and refurbishment marketplace | Households, craftspeople, businesses |
| EcoHub / EcoPress | Aggregation, baling, equipment hire, storage, qualified processing | Regional industry, contracted facilities |
| EcoFarm | Agricultural residues, compost exchange, farm collection, irrigation efficiency | Farmers, markets, authorised processors |
| EcoGreen | Shade, tree survival, public gardens, drought-tolerant landscaping | Municipalities, sponsors |
| EcoRiver | Safe waterway/ditch/bank clean-up and ecological restoration | Water and environmental authorities |
| EcoProtect | Environmental reporting, risk mapping, neglected land restoration | Environmental agencies, public funds |
| EcoWater | Sewage interception, modular treatment, safe reuse and sludge management | Qualified utilities, water service contracts |
| EcoReserve | Nationally coordinated river/canal regulation and drought storage modelling | Authorised water-resource authorities |
| EcoIrrigate | Water-saving irrigation and reuse distribution | Agriculture and authorised water agencies |
| EcoMonitor | Sensors, telemetry, GIS, evidence and public dashboards | All programmes |

### 3.3 Boundary of authority

EcoCollect may coordinate, design, manufacture, contract, monitor and report. It must not become an unofficial enforcement agency, water allocator, bank, electricity utility, national identity authority or safety-certification body. Regulatory decisions, punishment, discharge approval, river controls, public health, hazardous material treatment and financial authorisation remain with competent institutions. Commercial and regulatory responsibilities must not be confused.

## 4. Geography, jurisdiction and equitable service

### 4.1 Spatial coverage model

Use a common GIS with overlapping layers:

- Administrative areas: federal, regional, governorate, district, municipal, village and land ownership.
- Area stewardship units: neighbourhood polygons, settlements, public gardens, markets, vacant land, risk-based rural grid cells (not legal boundaries).
- Linear corridors: road sections, canals, drains, railway corridors and riverbanks, with linear references and chainage.
- Hydrological features: catchments, subcatchments, waterway connectivity, upstream/downstream topology, intakes, outlets, regulators, floodplains, marshes and ecological areas.
- Operational networks: routes, access constraints, authorised disposal/transfer sites, shops, hubs, buyers, equipment and hazards.

Indicative maintenance units: 1–5 km intermunicipal road sections; 0.5–2 km riverbank sections; canal reaches between structures; neighbourhood clusters; entire villages; individually assessed dumping hotspots. Boundaries, access, safety and actual service obligations must be verified locally. Every report should be geolocatable even where it is not serviceable.

### 4.2 No-wrong-door reporting and responsibility register

Report → locate → deduplicate → assign potential authority → check permission and funding → create authorised task OR register an unresolved need → escalate safely → monitor outcome. Do not promise service where permission or budget is absent. Do not discard unresolved reports.

The public register should show geographic unit, condition, legal/operational owner (or disputed/unknown), responsible funding party, service level, current coverage, incident age and escalation status. Do not expose private addresses or unverified accusations. Include private land access consent and hazard exclusions.

Create a separately accounted regional environmental contingency fund for lawful urgent work in areas with disputed responsibility. Funding does not transfer legal duties. Document referrals and pursue agreed cost recovery where appropriate. Establish minimum needs-based coverage and monitor the distribution of services by geography, vulnerability, population, waterways and road length. Do not allow richer neighbourhoods or sponsors to crowd out essential services.

### 4.3 Authority mapping (subject to legal review)

| Party | Likely relevant responsibilities |
|---|---|
| Municipalities and Baghdad Mayoralty | Urban collection, public spaces, relevant municipal assets |
| Governorates and regional authorities | Rural/intermunicipal coordination and local service funding |
| Federal Ministry of Water Resources and relevant regional water authorities | River, reservoir, irrigation and drainage operations; allocations and transboundary coordination |
| Ministry of Construction, Housing, Municipalities and Public Works / sewerage directorates | Water supply and wastewater services within legal remit |
| Ministry of Environment | Discharge and pollution standards, enforcement, biodiversity |
| Ministry of Health | Public health and potable water standards |
| Ministry of Agriculture | Agriculture, irrigation interfaces, farm waste and soil quality |
| Roads authorities | Road corridors and drainage |
| Landowners, producers, commercial and industrial operators | Their facilities, contracted services and remediation obligations |

Use cooperation agreements with competent authorities; federal and regional mandates must be respected. Map overlapping responsibilities rather than asserting jurisdiction from a GIS polygon. For each deployment maintain an authority/permit matrix.

## 5. EcoWork: freelance services and logistics

### 5.1 Service catalogue

Provide an extensible catalogue with skill, equipment, hazard, season, access, evidence, service-level and payment requirements. Combine compatible services in the same journey: household waste/recyclables, street sweeping, park cleaning, litter pickup, illegal dumping response, bulky waste, watering plants and trees, pruning, minor non-critical public amenity repairs, inspection, safe drain/roadside cleaning, compost support, equipment delivery and materials transport. Professional water, industrial, electrical, structural, rail and hazardous work must use qualified contractors, not open gig tasks.

### 5.2 Workforce and dispatch

- Adults register as individuals, vehicle owners, cooperatives or teams; verify identity privately, age, insurance, vehicle/equipment suitability, permits and training. Recognise prior experience and informal collectors.
- Permit flexible hours, voluntary acceptance and recurring neighbourhood rounds. Offer immediate tasks, scheduled commitments, bundled routes and separately procured guaranteed service contracts.
- Publish fixed rates or justified dynamic premiums for urgency, difficulty, remoteness, seasonal surge and unpopular jobs; do not run a lowest-wage auction. Monitor income after fuel, equipment, depreciation, travel, waiting, social protection and taxes. Provide dispute and appeal processes.
- Offer transparent eligibility and dispatch rules (proximity, capacity, equipment, safety, availability, reliability, equity, newcomer access). Avoid permanent territorial monopolies and unfair automated exclusions.
- Availability-based or area-maintenance payments plus verified exceptional task payments and independently measured outcome bonuses. A cleaner area should not deprive a reliable operator of all income; shift capacity towards other environmental work.
- Scheduled baseline services continue even if citizen reporting is low. Provide route continuity if a contractor fails; replacement capacity and public service escalation are required.

| Operator or vehicle | Suitable work |
|---|---|
| On foot / handcart | Safe public-space cleaning and inspections |
| Bicycle / cargo cycle | Light separated materials, local inspections |
| Motorcycle/tricycle/tuk-tuk | Suitable contained loads and local rounds |
| Pickup / van | Commercial dry recycling, bulky items, modular equipment |
| Tractor / trailer | Authorised bulk rural work |
| Water tanker | Approved non-potable irrigation, separate from waste equipment |
| Truck | Consolidated transfers, industrial materials |
| Specialist equipment | Mechanised sweeping, professional canal/road maintenance, authorised treatment/sludge services |

Do not prescribe one fleet type. Register dimensions, load limits, volume, containment, accessibility, operating costs, hygiene restrictions and legal qualifications. Modular bins, interchangeable racks, detachable vehicle equipment and shared equipment libraries can reduce investment. Waste and clean food/water transport must be hygienically separated; no casual mixing of incompatible loads.

### 5.3 Citizen and operator workflows

Citizen app: Arabic-first PWA; photograph (optional); local classification with waste type, approximate quantity, confidence, timestamp and location; optional image upload for cases needing evidence. Location permission or manual map pin; never assume WhatsApp message metadata provides accurate geolocation. WhatsApp may be a link/referral channel, not the primary geospatial reporting tool. Support telephone and assisted shop reporting. No full account required for ordinary reports; rate-limit abuse. Blur faces/plates where possible, avoid identifiable public reporting.

Operator app: eligible jobs and published price → inspect details, destination and risk → accept/claim → obtain authorisation and equipment → work → record outcome → delivery receipt if applicable → verify → payment. Route guidance and offline operation; sync with idempotent event IDs. Show why assignment or payment is held, and how to appeal.

Lifecycle: `reported → triaged → authorised → funded → published → reserved → accepted → in_progress → submitted → verified → payable → settled → audited → closed` with `duplicate`, `needs_permission`, `unfunded`, `cancelled`, `disputed`, `rejected`, `rework`, `expired` and `safety_hold` branches. The task must never be financially committed twice. Physical evidence and settled transaction evidence are distinct.

### 5.4 Collection economics and optimisation

Optimise routes across compatible services, prioritising legally required collection frequency, service guarantees, risk and fair worker earnings. Model heterogeneous fleet, capacity by mass and volume, loading times, route duration, traffic, heat, rest breaks, opening hours at receivers, geography, deadheading, pickups and drop-offs, transfer fees, waste compatibility and route disruptions. Use GIS, vehicle-routing solver (e.g. OR-Tools or another validated solver), and human review. Do not optimise solely for cheapest task or distance.

A 1–2 week cycle is appropriate to clean dry recyclable materials where storage is adequate; potentially 3–4 weeks in rural areas with drop-off alternatives. Remaining putrescible food and sanitary waste require reliable, hygienic, locally validated collection (often weekly or more often in summer; not automatically fortnightly). Glass, bulky items, batteries, electronics and construction debris have separate routes.

Chain of custody: unique load/batch ID, source, operator, weight or estimate, receiver receipt, contamination grade, storage, splitting/merging, destination and reject treatment. Where practical use calibrated weighbridges and dual-party confirmation. Random physical audits and load reconciliation detect diversion or repeat claims. Never pay per kg of self-reported litter or compost.

## 6. EcoHome and EcoJunior

### 6.1 Household segmentation and starter equipment

Do not assume every Iraqi household has a suitable garden. Survey property types, available outdoor shade, water, storage, household size, garden use and actual waste generation. Houses with gardens may compost; small courtyards require site suitability; apartments and unsuitable homes use shared collection or approved neighbourhood composting. Villages may partner with local farms, where lawful.

Base kit: shaded pest-resistant ventilated compost container, kitchen caddy, reusable labelled sacks/bins for dry materials, covered residual bin, simple Arabic pictogram instructions, optional shared scale. Reuse existing containers wherever safe. Indicative bulk target: 25,000–51,000 IQD for a basic set (compost bin 15–30k, caddy 2–5k, sacks 3–6k, residual bin 5–10k); these are unquoted assumptions, separate from later EcoStation cabinet configurations. Optional subsidised purchase or instalment; no proprietary chemical consumable lock-in.

### 6.2 Composting method

Use passive biological composting or Takakura-type baskets, with suitable carbon-rich dry material (dry leaves, plain shredded cardboard), airflow, moisture, shade, secure lid, insect control and a separate curing stage. Test actual performance in Iraq's dry hot climate. Avoid promising instant compost; heated dehydrators generally produce material requiring further treatment. Bokashi may be an optional pretreatment, not finished compost; worm composting needs appropriate temperatures; black soldier fly and anaerobic digestion belong at qualified community/agricultural facilities with feed, sanitation and environmental approvals.

Accept appropriate plant scraps, tea/coffee, suitable garden trimmings and untreated carbon materials. Exclude meat, fish, bones, dairy, cooking oils, greasy wastes, nappies, faeces, chemicals and sewage sludge from ordinary household composting. Manage remaining organics through hygienic collection. Test stability, maturity, contamination, water consumption, odour, pests and product suitability; no untreated leachate discharge or claims of safe food-crop use without relevant evidence. Do not force households to water compost excessively in drought. Surplus compost exchange only with suitable quality controls.

Optional complementary kit: drip irrigation, mulch, locally appropriate seeds/native drought-tolerant plants, reusable bags, efficient water fittings, repair marketplace access. Tree or garden programmes should reward survival and actual benefit rather than number of items distributed.

### 6.3 EcoJunior: safe pocket money

Children can help separate clean materials already generated at home (with a parent), return eligible household containers at supervised shops, learn to grow seedlings and voluntarily sell surplus through supervised school/community events. Families may assign material sale proceeds, recovered deposits or part of money saved through refills as pocket money. Prefer savings from prevention to rewards for additional consumption.

- No public waste picking, traffic/roadside work, canals, drains, landfills, industrial scrap, broken glass, batteries, medical waste, powered machinery or contact with untreated sewage. No hazardous manual compaction access.
- No quotas, earnings targets, public weight-based leaderboards or school attendance disruption. Do not penalise children or families that cannot participate.
- No independent minor accounts in adult task marketplace. Parent-managed optional balance and goals; actual funds handled by parent or legally authorised provider. No child location tracking or unnecessary identity data. Schools can use collective educational projects; personal proceeds belong to family/child as agreed, not automatically to school.
- Retail returns verified by staff/scale; publish prices and receipts; provide grievances. Rewards never based solely on household sensor readings. Deposit refunds are return of previously paid money, not free income or newly generated profit. Use sponsor-funded incentives only with pre-funded caps, non-discriminatory rules and no per-kg junior subsidy inviting exploitation.

Initial trial: 300–500 households, around 500 participating children, up to 3 schools and 10 shops, six months; may be a subset of the wider pilot. Use safe existing household materials, family-funded rewards and real material purchase proceeds first; add producer deposits only after agreement.

### 6.4 Household participation and subscriptions

Offer free drop-off and safe basic disposal, voluntary doorstep dry-recycling subscriptions, supported collection for limited mobility, and a separate service for bulky waste. Indicative monthly experimental prices: fortnightly dry collection 3,000 IQD; weekly 5,000; enhanced support 7,000; kit instalments 1,000–2,500. The economic model must include payment uptake, affordability, transport, reliability, residual waste funding and exemptions. Avoid per-bag charges that encourage illegal dumping where alternatives are absent. Direct operator subscriptions may coexist with publicly funded service contracts; prohibit charging twice for the same service.

## 7. EcoRefill and EcoWash

### 7.1 Prevention-first retail architecture

Replace disposable packaging where safe and economical. Start with fruit, vegetables, bread and dry food (rice, lentils, beans, sugar), then independently validated beverage and household-product refill systems. Assess shelf life and spoilage; packaging still needed where it protects food, health, medicine, transport or sensitive products. Do not cause greater food loss in pursuit of reduced packaging.

Two interoperable models: customer-owned dedicated containers and deposit-backed exchange of standard clean containers. Customers who forget their containers should be able to use the exchange pool, not be driven back to single-use packaging. Producers and shops share standard dimensions, cleaning protocols, storage and reverse logistics. Design for stacking, durability, wide openings, smooth internal surfaces, inspectable lids and removable/cleanable seals. Candidate materials: appropriate food-contact glass, stainless steel or reusable food-grade polymers with validated chemical, thermal and UV resistance.

| Product group | Container/dispensing concept |
|---|---|
| Produce and bread | Washable bags, baskets, dedicated bread bags |
| Dry grains and legumes | 1/2/5 kg nominal capacity containers, gravity dispensers, certified scales |
| Drinking water | 5/10/20 L suitable containers and smaller bottles; certified supplier, testing, protected dispensers |
| Soft drinks | Standardised refillable bottles/crates, qualified bottler |
| Takeaway | Stackable 0.5/1/2 L food-safe containers, return pool and washing |
| Cooking oil | Dedicated approved dispensers, validated hygiene and product traceability |
| Milk/dairy, meat/fish | Specialist cold chain, dedicated containers and professional sanitation; later-stage only |
| Detergent, soap | Separate dedicated labelled refill units; never cross-use food containers |

Shop layout: bulk storage and dispensers, legal-for-trade weighing and tare, clean container rack, segregated dirty return area, separate non-food/waste area, wash module or collection to washing hub, simple batch/lot tracking, receipts and refill pricing. Use existing delivery trucks for returns where safe and segregated. Maintain correct food labels, allergens, supplier provenance, shelf-life and consumer protection. Prevent counterfeit/bulk substitution and under-measurement.

Pricing must be attractive to people with no environmental motivation. Test actual refill vs packaged total cost, including packaging, cleaning, logistics, loss, handling and merchant margin. Earlier illustrative examples: 1 L detergent 2,000 vs 1,700 IQD; 1 kg rice 2,000 vs 1,900; 1 L cooking oil 2,500 vs 2,300; takeaway 5,000 vs 4,750; 5 L drinking water 1,500 vs 1,000. These are not market quotes or guaranteed savings.

### 7.2 EcoWash — modular cleaning and sanitation appliance

Purpose: compact shop or shared washing-centre equipment with low water use, robust sanitation, low operating cost and simple controls. Air jets remove loose particles and help dry; UV-C can disinfect adequately exposed clean surfaces. Neither alone removes sticky residues, fats, biofilm or allergens. The machine must not use a dry cycle on dirty food-contact returns unless a qualified validation demonstrates suitability for that specific use.

Proposed configurations:

| Model | Scope | Preliminary component/assembly target (A) |
|---|---|---:|
| EcoWash Dry | Dedicated already-clean dry food containers; validated use only | $100–180 |
| EcoWash Hybrid | Compact wet wash/rinse/sanitise/dry, optional air and UV-C | $240–450 |
| EcoWash Batch | Higher throughput shop/restaurant or exchange hub | $500–1,000+ |

Targets exclude certification, engineering, tooling, distribution, warranty, installation, water supply/treatment and regulatory costs. Use off-the-shelf professional machines where they offer safer lifecycle economics. Example international equipment: Posimat and Traktech industrial air rinsers for already-clean containers, Winterhalter commercial reusable-container washers and Hobart efficient glasswashers. [S15]

Conceptual process: identify designated container and prior contents → visual inspection and reject damaged/unknown/contaminated items → dirty-side handling → remove loose solids using contained filtered air/vacuum where appropriate → detergent/warm wash where required → potable-quality rinse → validated thermal/chemical/other sanitisation → filtered air drying → optional enclosed UV-C treatment where validated → clean-side storage or refill. Do not use AI inspection as proof of hygiene. Lids/seals cleaned separately. Separate raw meat, allergens, food classes and chemicals as required. Prevent cross-contamination between washwater, dirty equipment and clean items.

Air module: investigate centrifugal blower and vacuum extraction before compressor; use suitable filtered oil-free air, contain dust and aerosols, maintain filters. Optional ionisation only if needed and proven safe. Wash module: recirculating wash tank, filtration, pulsed spray, interchangeable racks/nozzles, safe fresh rinse, drainage, suitable detergent and water quality. Do not simply recirculate contaminated rinse water. UV-C must be enclosed with independently validated safety interlocks, service access, source-output monitoring, exposure validation on worst-case surfaces and suitable shielding. No direct UV exposure to shop users. UV is not a replacement for effective washing and may degrade container materials.

Indicative Hybrid BOM (USD): chamber 40–70; blower/filter 20–40; vacuum 20–35; pump/nozzles 20–35; heat/circulation 25–45; UV-C 25–60; controller/sensors 20–40; safety 20–40; enclosure/racks 25–45; assembly 25–40. Total 240–450. Validate real certified components and costed installation before commercial claims.

Sensors: temperature, flow, pressure, conductivity/detergent indication, turbidity, air filter pressure, door/guard interlocks, optional camera/QR and UV source monitoring. ESP32/STM32 may handle ordinary process control; independent fail-safe circuitry protects users. Use approved sanitation process and laboratory microbiological/allergen challenge tests, maintenance schedule, rejection criteria and records. Design power-loss handling to avoid falsely declaring a cycle complete.

Water scenario (A): 120 containers/day, 12/batch, 2 L fresh rinse/batch, 10 L daily tank fill = 30 L/day or 250 mL/container, versus assumed manual 1.5 L/container (180 L/day). ~83% illustrative reduction. Excludes prewash, equipment cleaning and water treatment losses. Commercial washer rinse usage alone is not total water consumption. Validate hygiene and water use simultaneously; investigate treated wastewater only for approved non-food processes, not food-contact rinse.

### 7.3 Economics and container accounting

Track pool asset/type, batch, issue, return, clean/reject, replacement, loss, ownership, deposit liability and refurbishment. Optional QR/serial for high-value assets; no unnecessary tracking of individual customers or every cheap container. Deposit clearing across shops must reconcile issuer/receiver without duplicate refunds. Deposits held separately from income; legal consumer refund rules and unclaimed-deposit governance required. Batch wash and exchange during quiet periods to avoid queues.

Per-use cost: `C_reuse = C_container / observed_uses + C_wash + C_return + C_handling + C_other` (avoid counting replacement twice if reflected in observed uses). If a disposable costs 100 IQD, reusable 1,500 IQD, handling/wash 25 IQD and 50 actual uses, reuse costs 55 IQD/use; 45% assumed saving and simple break-even 20 uses. Conduct lifecycle assessment including water, energy, transport, cleaning chemistry, manufacturing, loss and avoided food spoilage. Do not infer environmental superiority from reuse count alone.

## 8. EcoStation and EcoPoint hardware

### 8.1 Design direction and product family

Retain the original combined compost/recycling appliance as an option, but the revised prevention-first architecture prefers inexpensive passive modules at home and shared processing at shops/hubs. Household crushers are not a default. No requirement for an electronic cabinet at every home. All modules should be serviceable, compatible with local fabrication and replaceable with off-the-shelf bins, sacks, drums and standard profiles.

| Variant | Function | Indicative cost target (A) |
|---|---|---:|
| Home Lite | Compost basket/bin, storage sacks, instructions | 25–40k IQD |
| Home | Optional common cabinet, separate wet/dry compartments | 50–70k IQD |
| Smart Home | Optional controller, shared weight and compost/fill sensing | 80–120k IQD |
| Supervised EcoPoint kiosk | Scale, labelled bins, merchant phone, receipt and collection records | 180–350k IQD |
| Smart kiosk | Sensor-assisted sorting, barcode, removable cassettes | Prototype costing required |
| Enclosed automated kiosk | Verified acceptance and adult-maintained compaction | Prototype and safety validation required |

Concept cabinet (A, not validated): width 1.2 m, depth 0.65 m, height 1.15 m, active compost 120–160 L, curing 80–120 L, PET 50–80 L, metal 30–50 L, paper 30–60 L, optional film 40–60 L. Not all maximum compartments will necessarily fit one cabinet with structure and service clearances; calculate layout, compost residence time and volumes from actual measurements. Independent wet and dry zones, lids, ventilation, drainage/liquid containment and no shared dirty airflow. Install shaded outdoors. UV-resistant HDPE/PP or suitable galvanised steel frame, cleanable surfaces, pest control and stability. No unnecessary motors/heaters/screens in base model.

### 8.2 Dry-recyclable modules

- PET beverage bottles / specified rigid plastics; metal cans (aluminium separated from steel as needed); clean paper/cardboard; clear PE flexible film; coloured film; multilayer wrappers where a funded approved route exists; glass and specialist items separate; residual bin separate from organic compost.
- Provide intuitive pictograms, Arabic labels, removable closed sacks or cassettes, standard storage dimensions and optional shared weighing platform. Avoid expecting households to identify every polymer. Simplify accepted streams based on actual buyer specifications and provide staff-assisted sorting.
- Compact instead of shred at local shops: guarded adult-operated manual or qualified powered presses. Film needs densification and restraint against rebound, not rotating shredders. Use removable compression cassettes or sack/bale compatible with buyer requirements. Initial targets: cans ~80%, PET ~75%, cardboard ~65% volume reduction; film ~3:1–5:1. All require packing and recovery tests. No plastic melting or burning at homes/shops. No accessible pinch/cutting/crushing hazard, especially with EcoJunior.
- In deposit-return mode, identify intact containers before any crushing, record acceptance, prevent re-redemption and handle manual-return requirements. Commodity recycling and deposits are distinct transaction types; never pay both on the same unit without explicit commercial settlement rules.
- Reject prohibited items: pressurised vessels, batteries, hazardous/medical waste, unknown chemicals, unsuitable glass or mixed dirty material. Use appropriate authorised specialist destinations.

### 8.3 Electronics and sensing

A low-cost shared ESP32-C3 or STM32 control module can serve multiple functions. Indicative BOM (A, IQD): MCU 4k, load cell/HX711 5k, temperature probe 2k, moisture sensor 3k, fill-level sensor 4k, magnetic switches 2k, LCD/OLED 4k, power/PCB/wiring 8k = 32k. Shared scales reduce cost. Basic home cabinet BOM target 60k vs smart 96k, including illustrative assembly. Use actual supplier quotations, warranty and installation costs before pricing.

Compost sensors: temperature, indicative moisture, optional ambient data. Give simple prompts rather than unsupported diagnosis. Fill detection by mass or distance; camera/barcode and metal detector at kiosk; weight check for anomalous filled containers; staff verifies uncertain classification. RGB vision does not reliably distinguish every polymer or establish food safety. NIR/digital watermark systems belong at larger facilities or producer pilots when justified. Payment scales must meet local legal metrology requirements; hobby load cells are indicators, not final authority for commercial payouts.

Electrical design: low-voltage where practical, dust/heat protection, serviceable power supply, offline store-and-forward, simple physical UI, Arabic labels, separate safety interlocks and tested guards, fail-safe control and maintenance procedures. Sensors do not establish safe compost, accurate payouts or machine safety without independent checks.

### 8.4 Kiosk and shop flow

Existing grocery stores, petrol stations, roadside cafés, schools (supervised) and agricultural suppliers host EcoPoints. Require agreed space, trained staff, hygiene/fire protection, allowed materials, secure storage, published acceptance prices and a pickup commitment. Avoid unattended overflowing bins. A staffed simple digital scale and labelled sacks may outperform sophisticated reverse vending machines in small shops. Staff verify materials, issue receipt/parent-managed payout, store separated loads and request scheduled collection. Give existing shops a transparent handling fee where needed; benefit from customer visits, but never assume unpaid labour.

Example capacity (A): 100 households each returning 60 PET bottles/month at 22 g and 30 cans/month at 14 g = 4,500 containers and 87 kg per half-month. Illustrative loose bulk volumes 0.75 L/bottle and 0.5 L/can yield 3,000 L; 4:1 compaction yields 750 L, at least four 240 L bins at ideal packing. Real storage headspace, segregated streams, missed pickups, peak return rates, handling and actual bulk density require validation.

Initial engineering demonstrator alternative: 20 Home Lite, 10 Smart Home, 3 supervised kiosks and 1 adult-only compactor. Target hardware for the first three groups 1.84–3.05m IQD; compactor, tooling, validation and development excluded. Compare against passive sacks and staffed scales before adding automation.

## 9. EcoCycle: materials and markets

### 9.1 Material streams and buyer-led acceptance

Every accepted stream must have a defined destination, acceptance specification, price or funded treatment contract, maximum stock/age, contamination limits, transport cost and reject route. No speculative stockpiling or calling mixed waste recyclable merely because it has been collected. Commercial cardboard and clean stretch film can anchor volumes; household flexible packaging is an environmental priority with much weaker economics. Avoid disrupting existing Iraqi collection and trading networks; onboard them as suppliers, operators and buyers.

| Stream | Initial handling | Potential destination / constraints |
|---|---|---|
| OCC, cardboard, kraft paper | Keep dry, flatten, bale | Domestic paper mills or export; moisture and contaminants matter |
| Aluminium beverage cans | Separate, verify, compact after any deposit redemption | Licensed scrap buyers, aluminium processors |
| Steel/tin cans | Separate ferrous material | Scrap steel processors; exclude stolen infrastructure |
| PET bottles | Colour/grade and contaminant separation, bale | Domestic flake plants or export; label/cap rules per buyer |
| HDPE containers | Separate natural/coloured and prior contents | Compatible processors, non-food products |
| PP rigid and woven sacks | Separate buyer grades | Qualified granules/manufacturers |
| Clean clear PE film (LDPE/LLDPE) | Separate and cold-compress, protect from dirt | Film recycler or compatible industrial products |
| Coloured/printed PE film | Separate lower-grade loads | Recycled bags/products where buyer accepts |
| Other films, PP film, multilayer wrappers | Separate or collect together only under confirmed downstream specification | Specialist panels, sponsored recovery; some material not currently recyclable |
| Agricultural film | Separate from household stream, assess soil and chemical residues | Specialist processor only |
| Glass | Segregated, safe adult handling | Local buyer if weight/transport economics work; no junior handling of broken glass |
| Textiles, furniture, appliances | Reuse and repair first | Craftspeople, authorised e-waste recovery for unusable items |
| Construction debris | Assess contaminants and asbestos; process close to source | Tested recycled aggregates for approved uses |
| Market organics and garden residues | Source separate | Approved composting, mulch, agricultural/organic processing |
| Used cooking oil | Sealed dedicated collection | Authorised processing, not ordinary compost or drain disposal |
| Sanitary, contaminated and residual waste | Contain and collect hygienically | Authorised treatment/disposal |
| Batteries, electronics, medical, industrial chemicals, hazardous materials | Specialist collection only | Licensed facilities; exclude from general/junior marketplace |

Flexible films are particularly important due to wind transport and canal pollution. Separate PE film from PET and recognise that multilayer sachets often combine incompatible polymers, paper and aluminium. Keep clean clear commercial film separate to protect its value. A single household wrapper bag is acceptable only if downstream partner specifications allow it; complexity may be handled at hubs. Never melt unknown mixed packaging at home. Investigate product redesign with manufacturers (e.g. mono-material CEFLEX guidance), producer-funded recovery and refill alternatives. Advanced near-infrared, digital watermarks, density separation, delamination, solvent recovery and specialist chemical processing are research/industrial partnerships, not MVP investments.

### 9.2 Iraq–Türkiye trade evidence and prices

Turkish import data is a meaningful benchmark because substantial actual Iraqi scrap has moved through existing supply chains. Customs values are declared border/trade values, not retail prices, live buyer bids or necessarily household material. Reporter mirror data may differ substantially from Iraqi export figures. Verify HS code, reporter, period, currency, Incoterms, quality, tax, trade restrictions and transport before using a benchmark in payment calculations.

| Turkish reported imports from Iraq | Period | Quantity (t) | Declared value (USD) | Average USD/t | Evidence |
|---|---|---:|---:|---:|---|
| All plastic scrap, HS 3915 | 2024 | 51,914.8 | 10,845,160 | 208.90 | V [S04] |
| PE waste/scrap, HS 391510 | 2024 | 42,808.1 | 8,519,510 | 199.02 | V [S05] |
| Other plastic scrap, HS 391590 | 2024 | ~8,946 | ~2.29m | ~256 | R |
| All plastic scrap | 2023 | ~70,822 | ~15.17m | ~214 | R |
| Kraft/corrugated paper scrap, HS 470710 | 2024 | 356,341 | 60,428,480 | 169.58 | V [S06] |
| Aluminium scrap, HS 760200 (not just cans) | 2024 | 5,888.94 | 12,503,880 | 2,123.28 | V [S07] |
| Kraft/corrugated paper scrap | Oct 2025–Sep 2026 | ~335,170 | ~65.58m | ~196 | R; refresh underlying series |

PE accounted for ~82.5% of 2024 plastic scrap import tonnage from Iraq. This includes film and rigid PE; customs data cannot establish exact film tonnage. Approx. $200/t is ~262 IQD/kg at the modelling exchange rate of 1,310 IQD/USD, before domestic handling, transport or buyer deductions. Earlier trade research reported PE volumes of 25,590 t (2020), 57,430 t (2021), 78,020 t (2022), 55,630 t (2023), 42,810 t (2024), 7,512 t (2025), 15,700 t (Jan–Sep 2026), with average value near $200/t. The 2025–26 series was reported by a November 2026 trade analysis and must be verified against underlying trade data before investment use. Causes of the decline are not established. Treat export markets as alternative outlets rather than dependence.

Indicative Turkish domestic price ranges reported earlier in the conversation for December 2026 (R; not fresh quotations, not verified Iraqi prices). Converted using **assumed** 51.08 TRY/USD and 1,310 IQD/USD; regenerate FX on actual transaction date.

| Material / grade | TRY/kg | Approx. USD/t | Approx. IQD/kg |
|---|---:|---:|---:|
| Mixed unsorted plastics | 3.5–5.5 | 69–108 | 90–141 |
| Printed/coloured LDPE film | 5.5–8.5 | 108–166 | 141–218 |
| Shrink wrap | 7–10 | 137–196 | 180–256 |
| Clear LDPE film | 10–14 | 196–274 | 256–359 |
| Clean pallet stretch film | 10.5–13.8 | 206–270 | 269–354 |
| Premium clear LDPE film | 12.5–16 | 245–313 | 321–410 |
| PET bottle bales | 11–15 | 215–294 | 282–385 |
| HDPE containers | 10–15 | 196–294 | 256–385 |
| PP industrial sacks | 11.5–15.5 | 225–303 | 295–398 |
| Aluminium beverage cans | 87–90 | 1,703–1,762 | 2,230–2,308 |
| Coloured LDPE regrind | 8–12 | 157–235 | 205–308 |
| Clear LDPE regrind | 13–18 | 255–352 | 333–462 |
| Clear PET flakes | 18–24 | 352–470 | 462–616 |
| Natural HDPE regrind | 16–22 | 313–431 | 410–564 |
| Recycled PE granules | 30–41 | 587–803 | 769–1,051 |
| Recycled HDPE granules, first grade | 34–45 | 666–881 | 872–1,154 |
| Recycled PP granules, first grade | 32–42 | 626–822 | 821–1,077 |

Previous Turkish import research identified tight contamination limits (reported 1% for eligible plastic imports), licensed facilities, documentation and quotas. All rules and dates must be verified with current Turkish/Iraqi customs and environmental authorities and the Basel Convention before any shipment. Do not assume all plastics can lawfully be exported, or that a quoted domestic Turkish price is the price paid to a Samawah collector.

### 9.3 Domestic buyer and facility registry — 2026 development pipeline

Track status as `announced | investment_opportunity | financed | construction | commissioning | operating_reported | operating_verified | buyer_qualified | contracted | suspended`. Source date and confidence mandatory. **Operating or manufacturing status does not imply purchase of our material.** Before adding a buyer to a funded reward programme obtain recent quotations, capacity, acceptance/quality specs, trial lot results, minimum shipment, delivery terms, payment reliability, permits, rejection costs, and independent environmental checks.

| Location / facility | Previously identified capacity or activity | Current evidence category and action |
|---|---|---|
| Al-Najmi, Al-Rumaitha — Al-Shumookh paper | 500 t/day initial finished production, up to 1,800 t/day announced; ~75% progress reported; planned wastewater treatment ~7,000 m³/day | V: investment commission announcement and company design [S08, S09]; actual commissioning and acceptance unverified. Request OCC/kraft grades and trial purchase. |
| Al-Najmi — Ard Al-Takamul aluminium/plastics | Announced ~$19m, 100 Iraqi donums, 1,000 t/month plastic products, 800 t/month aluminium products | R: announced September 2025 [S10]; current status and scrap compatibility U. |
| Samawah — steel recycling factory | 500 t/day initial, 1,000 t/day planned, 80% progress previously reported | V: announcement [S11]; actual capacity, permitted scrap types and buying terms U. |
| Samawah — general recycling factory | Proposed 20 Iraqi donums (~50,000 m²) in earlier research | Investment opportunity, not proof of construction/operation. V: general opportunity listed [S12]; exact site and project status U. |
| Al-Rumaitha and Al-Khidr — rubbish bag production | Two municipal bag-making/printing systems and 100 t polymer supply reported | R: check completed-project records, determine production status and compatibility with recycled LDPE. |
| Basra — Al-Baadya | Two facilities reported; paper, plastics and metals | R: operating reported; verify acceptance, processing, logistics and environmental practices. |
| Kirkuk, Laylan — Al-Mufid International | Two PET flake lines, 35–40 t/day, 1,000–1,200 t/month reported | R: company-reported operation [S13]; verify purchasing specs and prices; agents reportedly in Baghdad/Basra/Kirkuk. |
| Baghdad — Mahmoudiyah | Municipal waste sorting plant | R: reported operating, verify contract access and actual material recovery. |
| Baghdad — Al Rawafed Plastic | PE/PP products including films and bags | R: existing manufacturer [S14]; recycled feedstock demand not confirmed. |
| Baghdad — GCCE/Sutco | Integrated waste recovery agreement reported August 2026 | R: project development, not commissioned. |
| Baghdad — tyre recycling facility | Opening reported May 2026 | R: verify permitted tyres and buyer terms. |
| Erbil — Paper Global | Paper recycling mill under development | R: verify status, capacity and buyer details. |
| Duhok — Green Plastic Factory | Mixed household film/profile production; first profiles reported 1 Sep 2026; original tender up to $160k, design 100 t/year | R: supplier-reported first production and procurement [S16]; obtain actual utilisation, costs, yield and environmental permits. |
| Duhok — compost project | Organic waste | R: development; verify status and specifications. |
| Diwaniyah — regional waste facility | 250 donums proposal; ~500 t/day local generation, ~1,000 t/day investor requirement reported; possible cross-governorate service | R: proposals in 2026, not confirmed capacity. |
| Babylon, Wasit/Numaniyah, Dhi Qar, Maysan | Various waste processing, tyre or recycling investment opportunities, Maysan ~500 t/day proposal | R: opportunities; verify developer, technology, timelines and whether material recycling or residual treatment. |

Use exact factory coordinates only after verification; registry should have source URLs, status dates, geolocation confidence, contact organisation, contact permission, buyer specifications, lab methods, quote validity, commercial terms and backups. Planned output capacity must not be counted as verified input demand. For Al-Shumookh, at 330 days/year, 500 t/day gives 165,000 t finished product; assuming 100% recovered fibre and yield 85–90%, gross fibre input ~183–194k t/year; 1,800 t/day gives 594k t output and ~660–699k t input under same assumptions. Actual furnish/formulation and capacity factors determine demand. National industry policy should support multiple competing buyers, not guarantee feedstock volumes at the expense of waste prevention.

### 9.4 Trading and processing decision logic

Compute netback from each buyer at common aggregation point:

`netback = delivered_price - transport - border/documentation - handling - expected_reject_cost - finance/payment_risk_cost`

Example (A): Turkish delivery $200/t less $90 transport and handling = $110/t; domestic $170 less $20 = $150/t. Domestic offer $130/t matches export netback at these costs; $170 gives $40/t advantage, or $40k per 1,000 t. Common collection/baling costs not included; compare equivalent grades. Obtain actual haulier quotes and contracts.

Evaluate local processing in stages: (1) sort/aggregate/bale; (2) wash/regrind/prepare; (3) agglomerate, filter/extrude/pelletise; (4) manufacture tested finished products. Each stage needs customer approval, minimum utilisation, input contracts, working capital, utilities, waste and environmental controls. Pilot clean commercial film before dirty household film. Never claim all multilayer film can be pelletised into equivalent resin.

| Per input tonne (A, USD) | Clean commercial film | Household film |
|---|---:|---:|
| Saleable output yield | 85% | 65% |
| Output price per tonne | 720 | 600 |
| Sales per input tonne | 612 | 390 |
| Variable processing costs | 170 | 270 |
| Fixed/capital allocation | 60 | 60 |
| Product delivery | 20 | 20 |
| Alternative scrap netback | 150 | 100 |
| Incremental processing margin | +212 | -60 |

Formula: `incremental_margin = input_tonnes × (yield × pellet_price - scrap_netback - variable_cost - product_delivery) - annual_fixed_and_capital_cost`. Include rejection disposal, power, water, wastewater treatment, filters, labour, maintenance, spares, real financing and tax when progressing feasibility. At 1,000 t/year, 75% yield, $650/t output, $150/t feedstock opportunity cost, $240/t variable cost, $20/t delivery and $60k fixed/capital cost, output 750 t, revenue $487,500, cost $470,000, margin $17,500, break-even output price ~$627/t. This is fragile; downside testing mandatory. Duhok's prior $160k/100 t/year tender ceiling over 5 years implies $320/t capital recovery at full design throughput before operating costs. This does not establish actual equipment expenditure or commercial viability.

Iraq's 2024 PE imports previously reported as 70,512 t higher-density (~$89.47m) and 10,112 t lower-density category (~$13.31m), subject to HS verification [S17]. Domestic recycled resin may substitute imported grades for rubbish sacks, non-food bags, protective sheets, containers, planters, lumber, bins and compatible moulded products. Do not use unqualified recycled plastics in food contact, drinking-water pressure pipe or rail safety-critical parts. Quality and lifecycle performance are requirements, not implied by recycled content.

### 9.5 Material reward policy

Published household prices determined by confirmed netback, handling, transport, risk reserve and funding. No reward if unfunded or negative economics without explicit sponsor/public service support. Trial ranges from earlier conversation (A, IQD/kg): cans 1,300–1,700; PET 100–160; HDPE 120–200; clear PE film 100–150; coloured film 40–80; cardboard 100–140. Difficult wrappers: sponsored recovery/free acceptance with proven destination; no automatic rewards for contaminated mixed plastics. Recalculate frequently, publish effective date and honour committed transactions.

Example monthly household (A): 0.5 kg aluminium at 1,500 = 750 IQD; 2 kg PET at 130 = 260; 1 kg HDPE at 160 = 160; 1 kg film at 125 = 125; 8 kg cardboard at 120 = 960; total 2,255 IQD/month or 27,060/year. Other scenario using 30 cans (14 g) at 1,500, 60 bottles (22 g) at 300 and 5 kg paper at 100 gives 1,526 IQD material proceeds; family gardening reward 2,000 gives 3,526. A 100 IQD deposit on 90 eligible containers gives 9,000 IQD refunds, not additional commodity proceeds or profit. Validate quantities and actual buyer prices. Use adult/parent accounts and audited settlement.

## 10. EcoHub, repair and local manufacturing

### 10.1 Distributed physical infrastructure

```
Households / shops / villages / farms
  -> local EcoPoints (staffed, separate bins, scales, receipts)
  -> neighbourhood or district EcoHubs (sort, weigh, store, bale, equipment hire)
  -> regional qualified processors / manufacturers / export buyers
  -> approved reject treatment and residual disposal
```

Reuse existing businesses and municipal facilities before acquiring land. Shared hubs may provide material testing, tool hire, repairs, training, reusable-goods exchange, seedling nurseries and appropriate compost curing. Use existing return journeys and consolidated loads. Track stock age and fire/environmental capacity; stop acceptance or arrange funded alternatives before overflow. Keep dirty material handling separate from food/refill facilities and public passenger areas.

### 10.2 Circular production and repair

Prioritise furniture, appliances, tools, bicycles, electronics repair and resale before material recycling. Offer reusable item listings with optional photo/classification, condition, collection and qualified handling; route dangerous items only to specialists. Donate suitable food approaching expiry through approved food safety programmes, not ordinary waste marketplace.

Potential manufacturing: sorted recycled PE/PP sacks, non-food-contact bins, panels, plant pots, garden products, profiles and plastic lumber; professionally tested mixed multilayer panels where suitable; cardboard/paper industrial packaging; certified metals; tested recycled aggregates; qualified compost and mulch. Target direct procurement of tested recycled products for EcoCollect landscaping and waste handling. Design EcoStation using available commercial drums, standard steel profiles and sheet stock first; consider local recycled plastic sheet/extrusion and moulds only at proven demand. Use open Precious Plastic resources as technical references, not blanket certification. Shredders designed for rigid plastic may jam on film; qualified fume extraction, thermal and machine safety, washing effluent, fire control and reject disposal are mandatory.

### 10.3 Local production engineering package

Each hardware item requires parameterised requirements; CAD/STEP/IFC where appropriate; BOM with grade, unit and second-source parts; manufacturing route; drawings and tolerances; DFM/DFA review; costed assembly and fixtures; hazard analysis; test/inspection plan; serial/revision record; service manuals; local spares; repairability and end-of-life route. Keep parts common across modules without compromising food-contact, chemical, electrical or rail qualification. Validate actual heat, dust, corrosion, UV, moisture and public misuse conditions. Use small batches and demand-driven fabrication; no premature tooling investment.

## 11. EcoRiver, EcoGreen, EcoFarm and EcoProtect

### 11.1 Environmental service scope beyond settlements

Create service catalogues for intermunicipal open land, rural roadside verges, villages, agricultural edges, drainage ditches, culverts, canal banks, rivers and their catchments. Track recurrent hotspots, access, responsible authority, environmental condition, authorised destination, recurrence and root causes. A one-off clean-up is insufficient.

Lifecycle for dumping sites: identification → ownership, heritage/ecological and hazard assessment → permitted clearance → lawful disposal → prevention and access improvements → restoration where appropriate → recurring monitoring and maintenance. Some natural desert land should remain undeveloped; do not indiscriminately plant or clear habitats. Exclude suspect explosive objects, asbestos, contaminated soil, unidentified drums and conflict areas from general workers; refer to appropriate specialists without handling.

### 11.2 Prevention and physical design

Make disposal easier before enforcement. Provide accessible staffed/drop-off points at petrol stations, roadside businesses and villages; scheduled mobile collection; covered wind-resistant containers; market collection after trading hours; designated rubble acceptance; commercial collection; seasonal farm film collection; lawful access restrictions at repeated dumping sites; sufficient servicing for public bins. Do not deploy unattended bins without pickup, destination and maintenance. Citizen reports augment inspections, not replace them. Recurrent reports trigger root-cause interventions rather than endlessly republishing paid removal tasks.

### 11.3 Waterway protection

General adult workers may undertake trained safe dry-bank litter removal and visual inspections only with appropriate access, traffic/water safety, PPE and supervision. Boat work, servicing approved traps, dredging, culvert entry, sewage or chemical incidents require specialist authorisation. Keep waste out of watercourses; never move collected rubbish to another bank.

Investigate interception at sources and suitable outfalls: professionally designed floating booms, removable screens/baskets, bank-accessible collection points. Hydraulic/ecological assessment, flood passage, wildlife protection, safe retrieval and regular servicing mandatory. No obstruction or unapproved structure in an active channel. Pollution source analysis may include aggregate categories/brands, not public accusations against individuals.

### 11.4 Greening, water efficiency and monitoring

Prioritise shade corridors, native/drought-tolerant trees, windbreaks, parks, school gardens, public riverfronts, natural habitat protection, irrigation leak reporting, drip irrigation and mulch. Use approved treated wastewater where appropriate; avoid potable water for routine washing/irrigation where alternatives are safe. Tree asset record: species, location, age, irrigation budget, planting date, survival and shade; pay for ongoing survival/maintenance at 12/24 months, not planting counts alone. Avoid planting unsuitable invasive species or water-intensive schemes without a sustainable water budget.

Environmental observations: illegal burning, sewage discharge, industrial pollution, soil contamination, erosion, desertification, blocked drains, agricultural waste, habitat damage, abandoned tyres, water leaks, air quality and indicative water quality. Indicative sensors (PM, temperature/humidity, conductivity, pH, turbidity, water levels) require calibration, quality flags and context. Laboratory/authorised methods determine regulatory compliance. Satellite/drone imagery may help identify trends, outlets and vegetation subject to permits and privacy; cannot independently establish microbial or chemical safety. Operators do not confront suspected polluters.

## 12. EcoWater: rapid wastewater interception and treatment

### 12.1 Objective and hierarchy

Reduce raw domestic sewage discharged into rivers/canals now, before comprehensive permanent sewer works finish. Prioritise intercepted pollutant loads, not just visible pollution or nominal installed capacity. Treat concentrated sewage before mixing with river flow. A 1 m³/s canal carries 86,400 m³/day; an illustrative 500 m³/day sewage inflow is only 0.58% of the canal's volume. Treating the entire canal is ~173 times the sewage volume and generally less economical. Source diversion/treatment also makes water retention safer.

Required sequence for every site:

1. Locate and verify outfall ownership; continuously measure flow where appropriate, sample representative influent (BOD/COD/TSS, pathogens, nutrients, salinity, grease, industrial/chemical risk), seasonality and peak loads; establish intake/downstream conditions.
2. Determine why sewage is untreated: failed pump, missing connections, insufficient capacity, unauthorised connection, existing plant failure, no treatment facility. Check existing plant spare capacity, actual operation, electricity, network condition and permission first.
3. Where safe and feasible, restore pumping or divert using temporary engineered above-ground HDPE pipelines, portable sewage pumps and storage to an existing qualified plant. Verify the receiving plant has available hydraulic and process capacity and lawful discharge, not merely nameplate capacity.
4. If diversion is insufficient, use semi-permanent modular treatment, locally fabricated/transportable tanks, lined basins or hybrid wetlands with standardised equipment.
5. Independently validate treatment, safe discharge/reuse and sludge management before regular operation. Operate professionally with ongoing funds and trained staff.
6. Once permanent works arrive, relocate, repurpose or integrate modular units as appropriate. Maintain asset and site restoration records.

### 12.2 Technology selection

| Technology | Role | Key constraints |
|---|---|---|
| Temporary diversion, pumping, repair | Fastest option where functioning spare capacity exists | Hydraulic design, leaks, containment, backup, permissions |
| Screens/grit/primary separation | Protect downstream treatment and remove gross solids | Does not remove dissolved pollutants/pathogens; safe screenings disposal |
| Anaerobic baffled reactor (DEWATS) | Low-energy primary/biological organic load reduction | Gas/odour, sludge, startup, follow-on treatment |
| MBBR (moving-bed biofilm reactor) | Compact aerobic treatment for limited land | Continuous oxygen/power, media retention, solids separation, nutrient design |
| Aerated lined lagoon | Lower-cost treatment where land available | Large footprint, evaporation, odour, groundwater/leak and flood protection |
| Constructed wetland | Low-energy polishing/appropriate pretreated flows | Land, hydraulic loading, clogging, establishment, maintenance and seasonal performance |
| Membrane bioreactor | Compact high-quality effluent where justified | Energy, fouling, skilled maintenance, lifecycle costs |
| Floating wetlands, submerged media, aerators | Supplementary polishing/restoration in suitable canals/ponds | Not a substitute for raw sewage treatment; clogging, flood/wildlife and aerosol risks |
| Bank-side side-stream recirculation | Controlled supplementary treatment | Demonstrate mass balance and treated fraction; source interception first |
| Electrocoagulation, biochar, advanced oxidation | Specialist specific contaminants where validated | Not general domestic sewage cure; chemistry, costs, residuals |

Avoid speculative nanobubble systems, chemical dosing or unverified additives directly into rivers. No deployment in active channel without hydraulic and ecological clearance. Floating aeration may reduce oxygen depletion, but does not make sewage-contaminated water safe. Evaluate treated effluent targets against applicable Iraqi regulations and intended reuse; do not select a process based on BOD alone.

### 12.3 Modular EcoWater Pod specification (concept)

```
Existing sewage outlet / drain
  -> permitted diversion and safe inlet pumping
  -> screening + grit/grease management as required
  -> equalisation and containment
  -> primary / optional anaerobic biological stage
  -> aerobic MBBR or suitable alternate process
  -> solids separation / clarification
  -> nutrient removal, polishing/filtration as required
  -> validated disinfection as required
  -> verified discharge OR approved segregated non-potable reuse

Screenings / primary and biological sludge -> contained handling -> authorised treatment/disposal
Power and controls -> local independent control; telemetry outward; alarms, backup and safe emergency routing
```

Standard size candidates: 25, 50, 75, 100, 150 and 200 m³/day based on UNICEF Iraq MBBR procurement references [S18]. Also model 250/500 m³/day modular clusters and larger lagoons/wetlands. Capacity must be calculated by hydraulic loading, influent pollutant mass, peak factors, required effluent, temperature, biological kinetics, oxygen demand, sludge production, land and permit—not simply population. For comparative planning, 100 L/person/day is an assumption. Do not scale by copy-pasting tank sizes.

Modular construction: replaceable pre-treatment, equalisation, biological, clarification, polishing, disinfection, sludge, control/power modules; above-ground fabricated steel or HDPE/bolted lined tanks, or engineered lined earthen basins at suitable sites. Use site-specific geotechnical/hydrogeological analysis, flood protection, anti-float/anchoring, liner compatibility, leak detection/containment, fencing, drainage, ventilation, confined-space procedures and safe maintenance access. Raw sewage must not infiltrate soil or be casually stored in unengineered basins. Where practical separate mechanical equipment skid from standard tank construction to reduce transport. Separate raw/reuse/potable systems and backflow prevention mandatory.

### 12.4 Operation, safety and telemetry

Continuous qualified operation; redundant critical pumps/blowers, reliable power and backup, secure manual controls, appropriate alarms, equalisation and emergency transfer/containment. No uncontrolled closure or bypass that floods homes or quietly pollutes water. Engineer emergency overflow/bypass for site-specific legal safety, metering, reporting and remediation. No novice entry into tanks, manholes, confined spaces or contact with sewage; risks include infectious agents, H2S/methane, oxygen deficiency, electricity, drowning and chemical exposure. Only trained licensed staff/contractors perform high-risk tasks; children never participate.

Process instrumentation: inlet/outlet and bypass flow, level, pressure, temperature, pH, EC/salinity, dissolved oxygen, turbidity, pump/blower state, energy, chemical dosing and UV performance where used. Optional ammonia and automatic sampler. Record calibration, uncertainty, maintenance and sensor failures. Independent labs verify BOD/COD/TSS, nutrients, microbial indicators, contaminants and discharge/reuse compliance as specified. Sensors and AI do not prove pathogen safety. Data gaps must be visible. Reconcile flows, power, sludge and sampling; detect suspicious claims without automatic punishment.

Performance contract should reward verified treatment volume AND compliant quality, availability, pollution-load reduction, honest bypass reporting, legal sludge disposal and maintenance. Never pay merely for installed nameplate capacity, inaugurated equipment or sensor-only quality claims. Separate physical evidence from payment authorisation. Fund routine operation, sampling, sludge, consumables, redundancy and renewal before commissioning. Critical operation must continue independently of cloud/payment system outages.

### 12.5 Iraqi reference installations and research

Earlier research identified: eight compact plants at Baghdad Medical City (December 2023), replacing a reported >2,300 m³/day raw discharge; UNICEF 26 MBBR installations across seven governorates 2021–25; Dhi Qar/Islah constructed wetland handed over 18 Feb 2026 (5 ha, reported maximum 4,000 m³/day); Erbil greywater reuse >350 m³/day; and specific Al-Muthanna river pollution concerns raised in July 2026. These figures are R unless independently refreshed; retrieve original project specs, actual measured performance and ongoing maintenance status, not just capacity. [S18–S21]

### 12.6 Water reuse and sludge

Suitable treated water may support municipal trees, non-food landscaping, nurseries, roadside shade, shelterbelts, industry or approved restricted irrigation. For example 100 m³/day theoretically irrigates 5,000 trees at 20 L/day before losses; actual species, soil, season, salinity, groundwater and water quality determine demand. WHO reuse guidance and Iraqi permits apply. Conventional biological treatment does not reliably remove dissolved salts or all chemical pollutants. Do not divert water needed for downstream environmental flow. Do not use treated effluent for drinking or food-contact cleaning without appropriate distinct treatment/approval. Start with controlled non-food reuse.

Sludge/screenings: separately account for quantities, contamination, contained storage, dewatering, transport and authorised treatment/disposal; consider engineered covered drying beds, digestion/biogas or regulated biosolids only after assessment. Never mix raw or inadequately treated sewage sludge into EcoHome compost, school gardens or household food production. Include odour, worker exposure, groundwater, vector control and processing reject costs.

### 12.7 Indicative energy, costs and deployment

Prior modelling assumptions (A): compact biological treatment ~0.3–0.8 kWh/m³. At 100 m³/day and 0.5 kWh/m³, 50 kWh/day, average 2.08 kW. Net PV yield 4 kWh/kWp/day and 25% margin suggests 15.6 kWp for average daily energy; NOT a complete power design. Model peak loads, hourly aeration, pumping head, winter/dust, battery duration, generator/grid fallback, electrical protection and heat. No nightly biological shutdown. Solar canopy may shade equipment. Purchased electricity $0.12/kWh gives $2,190/year at this average; full OPEX includes much more.

| Nominal treatment capacity | Population equivalent at 100 L/day | Preliminary installed feasibility allowance (A) |
|---|---:|---:|
| 25 m³/day | 250 | $20–45k |
| 50 m³/day | 500 | $35–70k |
| 100 m³/day | 1,000 | $50–100k |
| 250 m³/day | 2,500 | $100–200k |
| 500 m³/day | 5,000 | $180–350k |

Excludes major network extensions, land, abnormal conditions, special industrial wastewater and costs not stated. Seek local tender/BOQ prices. Avoid duplicate pricing of power/interception in pilot. Indicative timing after permits/equipment: pumping/diversion/screens days–weeks; physical modular assembly weeks; biological commissioning additional weeks; lined basins/wetlands weeks–months and establishment. No guaranteed schedule.

Worked scenario (A): 100 m³/day plant, 85% effective use, 31,025 m³/year, $75k capital recovered over 10 years, $15k annual OPEX: $0.483/m³ OPEX, $0.725/m³ simple total; hypothetical water value $0.10/m³ leaves $19,397.50 annual funding requirement if all output is sold. Does not account for interest or unquoted costs. Treatment is a public-health service; water sales unlikely to cover all costs.

Pollution model: `BOD_removed_kg/day = verified_treated_flow_m3/day × (influent_BOD_mg/L - effluent_BOD_mg/L) / 1000`. Ten 100 m³/day units at 90% effective flow, 250→30 mg/L BOD = 900 m³/day and 198 kg/day, ~72.27 t/year BOD load removed, equivalent to 9,000 people at 100 L/day. Bypass, actual flow and lab results must be accounted for; no inference of pathogen/nutrient removal from BOD.

## 13. EcoReserve: nationally coordinated water storage

### 13.1 National rather than municipal water management

The user clarified that this is a **national integrated network**, not each town deciding to retain water for itself. The federal Ministry of Water Resources and relevant regional water authorities retain statutory control over allocations, river releases, dams, barrages and irrigation; coordinate across governorates and basins. EcoReserve supplies engineering, models, monitoring, rehabilitation and maintenance capability, not unilateral operation. Water flowing to downstream communities, marshes and the Shatt al-Arab is not wasted water: environmental flows, salinity flushing and transboundary obligations matter.

Objective: use the entire suitable river/canal network as an actively managed extension of major reservoirs, holding higher reliable minimum water levels where safe and an additional **variable active reserve** above minimum. Capture authorised seasonal surplus nearer demand; reduce short interruptions and intake exposure; improve timing of releases, not simply increase static level. Do not claim a higher river level creates water, or permanently fix all levels. Existing reservoirs remain principal seasonal/multi-year storage. Releasing water from upstream storage into a pool is redistribution, not incremental national water resources.

### 13.2 Physical programme

1. Inventory existing dams, Samarra/Kut/Hindiya/Amara and other barrages/regulators, canals and return flows; verify operation, actual capacity, gates, spillways, instrumentation and maintenance. Rehabilitate/automate existing structures first.
2. Model candidate reaches for safe additional retention within banks; compare adjustable low-head barrages, tilting/steel crest gates, canal regulators and existing retrofit. Inflatable rubber barrages may be economical in specific sites but require puncture, UV/heat, ageing, inspection and replacement assessment; Tempe's desert experience warns against assuming long life.
3. Evaluate off-channel deep lined reservoirs, covered emergency tanks, appropriate managed aquifer recharge (hydrogeology, groundwater salinity, water quality, recovery and regulation), and wastewater reuse. Deep narrow storage generally exposes less surface per volume than broad shallow impoundment; assess incremental surface area/evaporation. Consider approved covers/floating solar only on suitable off-channel storage, not indiscriminate river coverage.
4. Coordinate all structures as a cascade with dynamic operating bands, flood freeboard and protected minimum downstream flows. Independent local safety controls and operator procedures; no citizen or financial-platform control of gates. Prefabrication can speed installation but major river structures still require licensed geotechnical, structural and hydraulic design, foundations, scour protection, flood-discharge, fish/ecological passage, navigation and sediment assessment. No improvised temporary barriers across major rivers.
5. Integrate sewage interception, pollution treatment and environmental monitoring before raising water retention. Longer residence time may worsen pollutants, algal growth, oxygen depletion, sediment contamination and salinity if raw sewage persists.

Reference geography: Tigris and Euphrates, their tributaries, canals and southern marshes. Al-Muthanna survey candidate waterways include Euphrates through Samawah, Shatt Al-Atshan, Shatt Al-Sabil, Al-Suwair, Shatt Al-Rumaitha, Al-Safi Canal and smaller channels. Names/topology and structures need survey and authority verification. Start with existing smaller channel regulators, not a new major barrage across the Euphrates.

### 13.3 National hydraulic digital twin and controls

Use authoritative river cross-sections, bathymetry, DEM/elevation datum, bank/floodplain surveys, existing structure geometry/rating curves, reservoir elevation-area-volume curves, flows, travel times, withdrawals, return flows, water quality, meteorology, sediment, seepage, groundwater interactions, salinity, ecological and municipal/agricultural demand, transboundary inflow uncertainty. Use independent calibrated 1D/2D hydraulic and water allocation models (e.g. HEC-RAS, with suitable water-quality/sediment and basin allocation tools). Do not use simplified geometric estimates as engineering approval. Validate observed levels/flows and historical flood/drought events; uncertainty ensembles, sensitivity, independent review.

Mass balance for each reach/reservoir over timestep:

`S[t+1] = S[t] + inflows + precipitation + permitted_transfers_in - outflows - withdrawals - evaporation - seepage ± other_measured_fluxes`.

Convert all terms to m³ per timestep; account for return flows once. Active storage `max(0, S(current) - S(minimum_safe_operating_level))`; flood reserve is separately required above maximum normal level. Incremental national storage = modelled storage difference against existing network under equivalent inflow/release scenarios, no duplicate volume moved between reservoirs. Evaluate reliability (days/intakes supported, unmet demand), downstream release, ecological range, salinity, evaporation, flood risk and lifecycle cost rather than maximising gross volume.

| Operating mode | National supervisory objective |
|---|---|
| Wet season | Capture permitted surplus, preserve flood capacity and downstream obligations |
| Normal | Maintain variable target operating range and efficient allocations |
| Drought approach | Conserve active reserve, forecast deficit, manage discretionary withdrawals under authority |
| Severe drought | Agreed priority allocations, minimum releases and contingency response |
| Flood | Coordinated safe opening/lowering under approved procedures, prevent upstream/downstream harm |
| Salinity / pollution event | Protect intakes, investigate, coordinate safe flushing where water is available |
| Loss of power/communications | Independent local safety and authorised manual fallback; no universal gate position assumption |

Telemetry: upstream/downstream levels and measured flows, gate position, withdrawal meters, weather, water temperature, EC, DO, turbidity, groundwater and appropriate lab samples. National operations centre coordinates regional controllers; independent logs/calibration/observations for audit. AI may propose scenarios or forecasts; it may not bypass local protection, dam safety, operator authority or legally required flows. Security separation from public apps, national economic layer and cloud workloads; authenticated controlled commands, least privilege, independent emergency procedures and testing.

### 13.4 Storage and evaporation scenarios (not surveyed capacity)

Simplified geometric upper-level model: `gross_added_m3 = length_km × 1000 × effective_width_m × average_additional_depth_m`; `usable_m3 = gross_added_m3 × assumed_usable_fraction`; `reserve_days = usable_m3 / (net_deficit_m3/s × 86400)`. Effective average increase must come from hydraulic backwater modelling, not simply equal gate height. Net deficit includes obligations and losses; do not subtract a loss twice. These calculations describe hypothetical volume, not feasibility.

| Reach scenario (A, 100 m average effective width) | Average extra depth | Gross added storage |
|---|---:|---:|
| 20 km | 1 m | 2 million m³ |
| 500 km | 1 m | 50 million m³ |
| 1,000 km | 1 m | 100 million m³ |
| 2,000 km | 1 m | 200 million m³ |
| 2,000 km | 1.5 m | 300 million m³ |
| 2,000 km | 2 m | 400 million m³ |
| 3,000 km | 2 m | 600 million m³ |

At 20 km, 1 m and 50% usable fraction, active reserve 1m m³. At 1 m³/s net deficit lasts 11.6 days; 0.5/2/5/10 m³/s lasts ~23.1/5.8/2.3/1.2 days. Domestic-only equivalent for 100k people at 150 L/day is 66.7 days before other uses/losses. At national 2,000 km, 1.5 m, 50% usable: 150m m³, ~34.7 days at net deficit 50 m³/s; ~22.2 days domestic-only equivalent for assumed 45m people at 150 L/day. National actual population must be updated (Cylinder Seal cites 46.1m 2024 census). At 500 m³/s deficit, only 3.47 days. Historic FAO river length ~4,773 km reported previously (R); do not assume entire length suitable. Relative to June 2026 ~20bn m³ live national storage, 150m m³ is 0.75%, not a solution to multi-year drought. Local buffering and intake reliability may be valuable even when total increment small.

Evaporation `incremental_loss_m3/day = added_surface_area_m2 × evaporation_depth_m/day` compared with baseline. Illustrative summer 6 mm/day: extra 10/50/100/1,000 ha results in 600/3,000/6,000/60,000 m³/day respectively. Earlier Samawah weather study (1980–2015) reported ~106 mm rain and ~3,182 mm meteorological evaporation/year (R; not actual river evaporation). Use site-specific open-water methods and compare existing reservoir operational alternatives. Consider groundwater rise/waterlogging, salt concentration, residence time, sediment/flood risk, water quality and ecological impacts. Avoid flooding broad shallow land just to increase volume. River levels should maintain a healthy range, not a fixed permanent level; preserve seasonal variation where required.

### 13.5 International precedent and national fit

Australian Murray's 14 weirs illustrate coordinated pool operations and the need to vary water levels for ecological health; northern China Luanhe inflatable barrage projects demonstrate semi-arid river rehabilitation; Tempe Town Lake's rubber dam failure and subsequent steel gates illustrate desert durability/maintenance trade-offs [S22]. National integration must be tailored to Iraq's actual river geometry, existing dams, inflows from neighbours, allocations, salinity, marshlands and legal powers. New barrages cannot substitute for adequate transboundary flows or water efficiency. Compare storage options with rehabilitation, reducing leakage, efficient irrigation and pollution control using the same lifecycle cost per reliable cubic metre delivered.

## 14. Financial sustainability and scenario models

### 14.1 Funding principles and accounts

EcoCollect is not a zero-cost platform. It is a proposed zero-commission, non-profit service infrastructure. Separate:

| Account / lane | Contents and rules |
|---|---|
| Public service contract | Essential collection, street maintenance and approved regional/environmental services; commissioned funding and verified outputs |
| Commercial service | Shops, restaurants, warehouses, farms and industry; published rates, agreed service obligations |
| Household subscriptions | Optional convenient collection, with affordable/free basic alternatives; no double charging |
| Material sale | Buyer settlement, quality/weight deductions, agreed household/collector share, actual handling and transport |
| Refundable deposit liability | Segregated funds owed to eligible container holders; refunds are not revenue or bonuses |
| Producer contributions | Agreed recovery or reusable packaging service, especially difficult films; contractual, not assumed national EPR law |
| Grants and philanthropy | Initial systems, training and projects; avoid dependency for essential recurring work |
| Equipment cost recovery | Rental, replacement, repairs and kit instalments; clear terms, no hidden commission |
| Regional shared fund | Authorised rural, intermunicipal and waterway needs not covered by normal contracts |
| Capital investment | Appropriate commercial, public or development finance; separate from service operating budget |
| Maintenance and liquidity reserve | Funded recurring and replacement obligations before expansion; target ~2–3 months essential OPEX initially |

Private firms may earn legitimate profits. Do not assume INDHC investment or public appropriations exist. Commercial assets must demonstrate bankable cashflows; essential environmental public goods may require transparent appropriations or grants, not debt with fictitious revenue. Separate restricted funds by contract and legal purpose. Payment to an operator must be fully funded/securely committed before acceptance wherever legally feasible; already earned amounts remain payable. Do not treat grant promises, receivables, avoided costs, deposit liabilities or estimated GDP gains as cash available to distribute. No EcoCollect income from fines. No platform deduction from advertised task payment; identify who funds overhead separately.

### 14.2 Operator pricing and continuity

Price task from reasonable labour earnings, time including necessary travel/handling, vehicle operating cost, equipment depreciation, hazard/training premium, legal social costs and local logistics. Publish rate method and version, honor accepted prices, adjust fairly for fuel/conditions. Include operator expenses and net income in metrics. Do not equate gross material sales with personal income. Example (A): 6 productive hours/day × 24 days × 4,500 IQD/hour + 100k recycling income − 150k operating expenses = 598k IQD/month before tax/social security. Not a wage benchmark. Test by vehicle type, actual productive hours, cancellations, travel and work availability.

Illustrative fully funded municipal service allocation: 75% agreed operator payments, 12% shared equipment/maintenance, 8% transfer/treatment, 5% administration/software. This is a budget illustration, not a fee charged to operators or a required percentage.

Stress test earlier example (monthly m IQD): government 60, commercial 25, material contributions 10, grants 5 = 100. If government falls 50%, materials 30%, grants 100%, available funding is 30+25+7+0=62; shortfall 38 relative to unchanged 100. Essential obligations and earned wages must be protected using reserves/secured contracts; halt unfunded discretionary expansion. If public funding is received only in part, never commit the promised amount in operator tasks. Report funded and unfunded service needs separately. Stress-test delayed government payments, buyer defaults, fuel increases, prices, FX, low adoption, equipment failure and seasonal surges. Design lawful contingency agreements, not promises of full service without funds.

### 14.3 Household material and prevention model

Baseline (A): 1,000 households × 4 kg/day × 365 = 1,460 t/year. Actual Samawah waste composition/household size and baseline must be measured. Example A, earlier separation scenario using 30-day months: 120 t/month total; 60% organics, 60% household compost participation, 65% capture among participants = 28.08 t/month home diversion; dry fraction 25% and 70% capture = 21 t/month separated for potential recycling; 70.92 t/month residual/mixed. Annualising 12 × 30 days gives 336.96 t home diversion and 252 t dry separated. Using 365 days gives different totals; declare the calendar convention and do not count separately collected dry materials as collection avoided. Recycling rejects/losses not included.

Prevention-first scenario (A, annual): 60% organic fraction × 75% compost adoption × 70% suitable-organic capture = 31.5% of total baseline; 25% packaging fraction × 70% avoided = 17.5%; total 49% (~715.4 t/year) no longer requiring ordinary collection before recycling, remaining 744.6 t/year. Non-overlapping fractions and no rebound, replacement container, spoilage or washing waste included. Enforce composition fractions sum ≤ 100%. Vary uptake, garden eligibility, capture, season and rebound. Collection cost is not proportional to mass alone: visits, frequency, fixed crews, disposal costs and available spare capacity determine realised savings. Funded service changes must follow verified data, not modelling claims.

Dry-route cost (A): 1,000 households, 100 stops/vehicle-day, 100k IQD vehicle+crew/day, 1.2m IQD/month sorting/administration, 365.25/12 days/month. Weekly: 43.48 vehicle-days and ~5.55m IQD/month. Fortnightly: 21.74 vehicle-days and ~3.37m IQD/month, ~39.2% reduction in this dry service. At 80% fee collection and 4,000 IQD monthly fee: revenue 3.2m, shortfall ~0.174m before net material income; break-even fee ~4,218 IQD/paying household with these assumptions. Residual/food waste excluded. Need route capacity, frequency, real wages, insurance, fuel and cost measurements.

### 14.4 Film economics and equipment location

Earlier plastic-film scenario (A): 1,000 homes × 1.5 kg/month = 1.5 t/month; loose bulk density 20 kg/m³ gives 75 m³; 5:1 densification 15 m³; 18 t/year. Sales 300 IQD/kg less rewards 100 leaves 300k IQD/month before costs. UK FlexCollect/LGA research reported much lower initial household film collection yields (~3.8 kg/household/year in earlier study review); do not assume Iraqi 18 kg/year. Survey actual quantity and grade. Film value alone rarely justifies dedicated household trips.

Alternative equipment comparison (A): 1,000 households × 10 kg/year; sale 300, reward 100 IQD/kg → annual pre-cost margin 2m IQD. Household densification hardware 20k/home = 20m IQD; 10 shared kiosks × 350k = 3.5m. Simple capex/pre-cost margin ratios 10 vs 1.75 years; **not payback** since collection, sorting, labour, maintenance, loss and financing are excluded, and capabilities differ. Pilot passive storage first; allocate mechanical complexity to hubs with sufficient throughput. Consumer equipment can be justified by prevention/compost convenience, not only material sales.

### 14.5 Regional material recovery scenario

Illustrative Al-Muthanna adoption (A), not a forecast or buyer order:

| Stream | Monthly mass | Assumed sale USD/t | Monthly gross USD |
|---|---:|---:|---:|
| 50k households × 8 kg cardboard | 400 t | 170 | 68,000 |
| 50k households × 3 kg plastics | 150 t | 180 | 27,000 |
| 50k households × 0.4 kg aluminium | 20 t | 1,700 | 34,000 |
| Commercial cardboard/plastics | 500 t | 175 | 87,500 |
| Total | 1,070 t | — | 216,500 |

Annual mass 12,840 t, gross sales $2.598m; monthly gross ~283.615m IQD at assumed 1,310 IQD/USD. Household material quantities depend on actual adoption and prevention (refill should reduce packaging supply, not maximise this revenue). Subtract rewards, collection, shop payments, handling, rejects, stock losses, insurance, finance, tax and equipment before deriving net cash. Avoid overlap of commercial and household streams. Build demand from confirmed buyer capacity, not paper mill nameplate production.

### 14.6 Junior and reuse scenario checks

For 10,000 distinct household streams with 60 PET bottles (22 g), 30 cans (14 g) and 5 kg cardboard/month, annual counts 7.2m bottles, 3.6m cans, mass 158.4 t PET + 50.4 t cans + 600 t paper = 808.8 t/year. This is a volume scenario, not child performance target; no public waste gathering. Do not count siblings sharing one household stream twice. Avoid consumption-driven bonuses. Reusable container economics in §7 must be compared with material recovery and avoided collection benefits without double counting deposits, cash revenue or savings.

### 14.7 Integrated financial engine requirements

Implement scenario datasets with explicit real/nominal currency, price date, FX, tax and calendar, region, source and confidence. Model CAPEX, OPEX, working capital, revenue, maintenance reserves, financing, payback/NPV only for appropriate commercial assets, debt-service coverage for bankable projects, fiscal stress and cash timing. Separate verified cash savings from modelled public benefits. Simulate household, route, shop, hub, wastewater and water reserve economics individually and as combined programmes. Use range/Monte Carlo sensitivity only with documented distributions, correlations and uncertainty. No automated capital allocation from optimistic model outputs. Independent review required for financial commitments.

## 15. Governance, law, safety and abuse resistance

### 15.1 Legal workstream (Iraq; validate current texts and authority)

The earlier conversation identified potential relevance of NGO Law 12/2010, Labour Law 37/2015, Social Security Law 18/2023, Government Contract Instructions 2/2014 (as amended), Electronic Payment Regulation 2/2024, Municipal Administration Law 165/1964, Environmental Protection and Improvement Law 27/2009, waste-related instructions (previously cited as No. 2/2014), Irrigation Law 83/2017, Ministry of Water Resources Law 50/2008 and Regulation 25/1967 on water pollution/discharge. These are a research checklist, not verified legal advice. Obtain Iraqi legal and sectoral professional review of current consolidated laws, implementing rules, licensing, regional differences and institutional authority; record exact Arabic/official texts and amendments.

Specific deliverables: legal-form and asset-lock analysis; permitted revenue and public tender participation; tax/charitable status; labour classification, minimum wages/social insurance, accident insurance and child protection; contractor agreements; licensed electronic payment/consumer refund arrangements; privacy and data residency; public procurement, beneficial ownership and conflict-of-interest policies; municipal and governorate compacts; land access; waste transport/storage and environmental permits; food contact and water safety; legal metrology; producer agreements/deposits; export/import and Basel controls; irrigation/waterway, discharge/reuse and dam/barrage approvals; environmental and social impact assessments; resettlement, heritage and ecological rights. No assumption that an NGO may independently operate a bank, issue Digital IQD, regulate waterways or issue fines.

Genuine independent work must remain genuinely independent; employment-like control may require employee status. Essential service coverage can be separately contracted with appropriate labour protections. No punitive workfare. International standards (e.g. ISO 14001, ISO 45001, ISO 22000/HACCP, relevant machine/electrical/UV standards, sector-specific wastewater and dam/rail standards) may inform requirements, but applicable Iraqi rules, professional judgement and verified compliance govern deployment. Do not claim certification based on use of a standard name.

### 15.2 Abuse and failure threat matrix

| Actor / risk | Failure or exploit | Control |
|---|---|---|
| Citizen | Duplicate/fake incidents or harassment | Geospatial clustering, rate limits, confidentiality, human triage, no cash for reports |
| Citizen/business | Intentional dumping to create work or avoid fees | Access to safe disposal, area-maintenance incentives, commercial contracts, lawful enforcement referrals |
| Household | Fake composting or contaminated recyclables | No self-report rewards, simple acceptance rules, verified material sale only |
| Family/merchant | Child exploitation or theft of scrap | Parent control, no quotas/minor tasks, approved household items, adult specialist provenance checks |
| Operator | Manufactured litter, fake before/after, GPS spoofing, repeated task | Independent outcomes, evidence diversity, uniqueness/idempotency, anomaly review |
| Operator | Illegal dumping elsewhere, cherry picking | Verified receiving facility and load balance, guaranteed route coverage, checks and appeals |
| Operator groups | Collusive market control or exclusion | Transparent rates and assignment, concentration/ownership checks, fair newcomer access |
| Shop | Underpayment, duplicate deposit, fake weights | Published prices, calibrated scales, receipts, reconciliation and spot checks |
| Buyer/receiver | False weight or contamination; paper sale without processing | Independent samples/weights, verified actual end destination, contractual rejects, audit |
| Contractor | Inflate equipment cost, deliver poor quality, claim completion prematurely | Comparable specifications, bid benchmarks, beneficial ownership, inspection, acceptance gates |
| Official | Ghost workers, patronage, false service reports, diversion of funds | Separate authority, transparent rules, cash reconciliation, independent audits, grievance path |
| Authority | Avoid disputed rural areas or withdraw existing services | Responsibility register, baseline obligations/expenditure, explicit compact and funded escalation |
| Sponsor | Greenwashing or preferential essential services | Independent performance, needs-based funding, no remediation waiver |
| Administrator | Alter prices, approve own claim, erase logs | Dual authorisation, least privilege, tamper-evident signed records and external backups |
| External criminal | Account/payment fraud or ransomware | MFA, verified payment account changes, secure backups, incident response |
| Water operator | Shut off treatment to save money, bypass sewage | Energy/flow reconciliation, bypass metering, independent labs, service availability contract |
| Water authority/insider | Unauthorised gate control or withdrawal, favour upstream areas | Authorised controls, independent monitoring, minimum flow constraints, local safety, audit |
| AI system | False classification or automated exclusion | Confidence thresholds, human review, model evaluation, appeal, no automated permanent ban |
| Platform failure | Loss of connectivity, power, funding or supplier | Offline operation, continuity agreements, local controls, qualified alternatives, reserves |

The core rule: no participant may create a financial claim, approve it and receive payment without independent checks. Verification cannot rely on GPS or images alone. Use random independent inspections and multi-party reconciliation, proportionate to payment/risk; rotate inspectors and audit conflicts. Report suspicious activity without publishing accusations or endangering people. No bounty for identifying offenders or punitive algorithmic social scores. Enforcement remains with authorised officials; provide disposal alternatives, then information, prevention, inspections, warnings and lawful penalties with due process.

### 15.3 Transparency and protection

Publish aggregate service budgets (committed vs received), task prices, coverage and unresolved areas, procurement, expenditure, completed and outstanding operator payments, verified recovery/treatment volumes, monitoring gaps and independent audit summaries. Suggested cadence: funding on agreement and monthly reconciliation, payments weekly, task price changes promptly, service and material performance weekly/monthly, annual audit. Distinguish administrative boundaries and responsibilities, public vs private contributions and government service baseline; do not obscure service withdrawal by counting private work as public work. Publish sensitive details only where lawful and safe; protect whistleblowers and worker identities. Confidential complaints and human appeals with response times and correction logs. Separate public dashboards from private data.

Do not collect unnecessary citizen IDs for litter reports, publish home locations, minor data, individual earnings, full financial histories or continuous worker tracking. Location during active assignments only as necessary and lawful; images optional, redaction, scoped access and retention. Protect commercially sensitive data and critical infrastructure details. Do not build a unified surveillance database from rail journeys, wallets, environmental reports and personal data. Aggregate and pseudonymise across systems where possible. Digital sovereignty includes meaningful access control and citizen rights, not unrestricted central access.

### 15.4 Safety classes

| Class | General rule |
|---|---|
| J — family education | Safe, clean household items and supervised gardening only; no employment or machinery |
| G — adult low-risk | Trained safe cleaning, sorting of approved dry materials, gardens, visual inspections |
| T — trained service | Suitable transport, roadside and controlled equipment operation, with permits/PPE/traffic controls |
| S — specialist | Wastewater, confined spaces, sludge, boats, dredging, hazardous/industrial treatment, electrical systems, civil infrastructure and professional rail work |
| E — emergency referral only | Suspect explosives, chemical spills, dangerous contamination, severe flood or unsafe infrastructure; no general marketplace intervention |

Set risk and qualification policy per task and equipment, not just category; job-specific assessment, heat exposure and safe work hours, appropriate PPE, incident reporting, insurance and emergency response. Never make completion/earnings contingent on ignoring safety stops. Separately validate guards and interlocks for compactors, UV-C, pressurised air, food washing and power systems. Safety-critical water/rail operations have independent certified/approved protection and professional control. No public or freelance access to dangerous environments merely because a task appears in an app.

## 16. Software, data and integration contracts

### 16.1 Architecture and repository boundary

Proposed new `EcoCollect` repository. Prefer modular services and a simple deployable MVP (e.g. modular monolith plus workers) over premature microservice proliferation. Rust where shared engineering, reliable event handling and performance benefit; simple web technologies and mobile-first PWA. PostgreSQL/PostGIS for operational/geospatial records; object storage for consented evidence; event/outbox mechanism and durable queues; local SQLite or browser storage for offline task/report queues; Redis optional where justified. Select and test actual dependencies, open-source licences, Arabic localisation, maintainability and security. All choices are proposals, not existing implementation.

```
Citizen PWA / assisted reporting / shop POS / adult operator app / admin UI
  -> API gateway + scoped identity / consent / rate limits
  -> reports + GIS + responsibility + service catalogue
  -> task scheduling/dispatch + qualifications + evidence/verification
  -> material exchange + bins/stock + buyer quotes + deposits + logistics
  -> funded commitments + payments adapter + ledger reconciliation
  -> maintenance/asset registry + environmental data + monitoring dashboards
  -> approved aggregate events to Cylinder Seal / shared engineering models
  -> hosting, backup, IAM, analytics via OpenSourceDataCentre (or existing service)

Industrial telemetry adapters -> isolated gateway -> validated observations
Industrial local controllers -> independent operational network and safety; no public control path
```

MVP must be independently deployable, with no dependency on live CBDC, full national data platform, railway operations or a new datacentre. APIs and data export should allow replacement of individual vendors. Start with local existing cloud/hosting where appropriate and migrate to qualified sovereign infrastructure. Use existing payment providers rather than implement an unlicensed wallet. Integrate ERPNext/Frappe or appropriate existing accounting/inventory/HR when useful; no duplicate national ledger or unnecessary ERP modules.

### 16.2 Proposed repository layout

```
EcoCollect/
  README.md                     # mission, modules, status and how to run
  LICENSES/                     # code, design, documentation/data licensing review
  docs/                         # architecture, decisions, legal, risks, training, pilots
  docs/evidence/                # source register, assumptions, measurements
  specs/                        # requirements, safety cases, API/events, data contracts
  apps/citizen-pwa/              # report, refill, collection, household info
  apps/operator/                 # adult eligible work, routes, evidence, settlement status
  apps/merchant/                 # EcoPoint / EcoRefill / receipts and inventory
  apps/admin/                    # coverage, audit, funding, disputes, procurement
  crates/                        # Rust domain packages as justified
  services/                      # adapters, background jobs, ingestion, routing
  migrations/                    # PostgreSQL/PostGIS schema, versioned seed data
  hardware/ecostation/           # mechanical/electrical/BOM/test artifacts
  hardware/ecowash/
  hardware/ecopoint-ecopress/
  engineering/ecowater/          # qualified engineering templates, not ready-to-build by default
  engineering/ecoreserve/        # hydraulic models, authority gates
  engineering/ecogreen/
  models/                        # demand, costs, water, routing, industrial and economic scenarios
  data/                          # versioned public datasets and synthetic fixtures, no PII
  pilots/samawah/                # baseline, approved scope, budgets, test plans, results
  integrations/cylinder-seal/
  integrations/opensourcerail/
  integrations/opensourcedatacentre/
  tests/                         # unit, integration, field protocols, safety verification
  deploy/                        # local development and reviewed infrastructure-as-code
```

Do not create separate repos for every branded module until independently justified. Avoid copying existing companion project code. Preserve their release independence and use versioned interfaces. Store only synthetic/test personal data in public repositories; no production credentials, evidence photographs or sensitive control locations.

### 16.3 Core entities and data semantics

All records use stable unique IDs, schema versions, UTC timestamps, origin, authorisation, units and provenance; use explicit geographic datum and source accuracy. Store money as integer minor/base settlement units with currency, never binary float; distinguish gross/net, liabilities and tax. Meter readings carry units, calibration, interval, uncertainty and quality. Use versioned references to price, contract, asset, evidence and model revisions.

| Entity | Key attributes / purpose |
|---|---|
| `GeographicZone` / `Corridor` / `WaterReach` | Geometry/chainage, jurisdiction, service boundary, upstream/downstream graph, risks |
| `AuthorityResponsibility` | Legal authority, owner, agreement, disputed status, funding, escalation |
| `Incident` | Category, location/accuracy, time, severity, confidence, optional consented media, duplicate links |
| `ServiceDefinition` | Service unit, methods, risk, skills, equipment, frequency, proof, SLA |
| `Operator` / `Team` / `Qualification` | Private verified identity link, adult eligibility, training/insurance, restrictions, availability |
| `Vehicle` / `Equipment` / `Asset` | Model, serial/revision, capacity, permissions, inspections, maintenance, location |
| `FundingCommitment` / `Contract` | Payer, budget, restricted scope, currency, availability, commitments and settlement limits |
| `Task` / `Assignment` / `Route` | Zone, service, schedule, eligibility, price version, assignment state, constraints |
| `Evidence` / `Verification` / `Dispute` | Media/hash, capture context, measurement, verifier, conflicts, review, appeal |
| `MaterialGrade` / `BuyerOffer` | Polymer/grade, moisture/contamination, price, currency, terms, valid dates, facility |
| `MaterialBatch` / `Movement` / `Receipt` | Mass, volume, source, custody, split/merge lineage, grade, reject/destination |
| `ContainerPool` / `Return` / `DepositLiability` | Container type, issuer, redemption, refund, clean/reject/retire status |
| `Subscription` / `ServiceVisit` | Scope, entitlement, charged fee, delivery evidence, refund and duplicate-charge controls |
| `PaymentInstruction` / `Settlement` | Payee token, authorised amount, currency, idempotency, external reference, reconciliation |
| `WastewaterOutlet` / `TreatmentAsset` | Flow, pollutant load, authority, process, permits, capacity, operating status |
| `WaterStructure` / `StorageCurve` | Surveyed geometry, rating, safe operating bands, protection and authorised operator |
| `Observation` / `LabSample` | Sensor/site, timestamp, value/unit, calibration, method, QA status; chain of custody |
| `EnvironmentalOutcome` | Baseline, current metric, comparator, confidence, attribution, independent evidence |
| `SourceRecord` / `ScenarioRun` | Link/source date, evidence status, assumptions, input hashes, solver/version/results |

Payment lifecycle must distinguish approved, submitted, confirmed settled, failed, reversed and disputed. A request sent to provider is not proof of settlement. Support compensating events (not destructive edits) and manual reconciliation. Use append-only audit log with signatures/hashes and independent backup; conventional DB sufficient initially, no cryptocurrency/blockchain required. Audit log must not retain unnecessary raw PII indefinitely.

### 16.4 Proposed APIs and events (design contracts, not live endpoints)

| Endpoint family | Intent |
|---|---|
| `POST /v1/reports` | Submit optional image or local classification with location/confidence and idempotency key |
| `GET /v1/zones/{id}/coverage` | Public privacy-safe service/funding status |
| `GET /v1/tasks` | Eligible tasks for authorised adult operator or public aggregate |
| `POST /v1/tasks/{id}/accept` | Atomically reserve funded task subject to qualifications, route limits and state |
| `POST /v1/tasks/{id}/evidence` | Upload permitted evidence, hashes and offline capture metadata |
| `POST /v1/verifications` | Independent approval/hold/rework/appeal decision with reason |
| `GET /v1/materials/offers` | Verified buyer offers and grade specs |
| `POST /v1/batches` / `POST /v1/movements` | Material lineage and custody, receipt/reject handling |
| `POST /v1/returns` | Staff-verified eligible return and separate refund/commodity sale |
| `POST /v1/payments/intents` | Funded, authorised instruction; restricted role |
| `POST /v1/payments/provider-webhook` | Authenticated provider status, replay protection, reconciliation |
| `POST /v1/observations` | Validated device/gateway telemetry with source/time/units/quality |
| `GET /v1/public/outcomes` | Aggregate indicators and funding evidence |
| `POST /v1/integrations/events` | Versioned cross-project evidence exchange; scoped access |

Example event envelope (synthetic; amounts in stated units):

```json
{
  "schema": "ecocollect.event.v1",
  "event_id": "01-SYNTHETIC-UNIQUE-ID",
  "event_type": "task.verified",
  "occurred_at": "2026-12-10T10:00:00Z",
  "producer": "ecocollect.verification",
  "project_id": "SAM-PILOT-001",
  "zone_id": "SAM-ZONE-DEMO",
  "subject_id": "TASK-DEMO-001",
  "correlation_id": "CONTRACT-DEMO-001",
  "idempotency_key": "verify:TASK-DEMO-001:rev1",
  "schema_version": 1,
  "evidence_refs": ["EVIDENCE-DEMO-001"],
  "data": {
    "service_code": "dry_litter_area_maintenance",
    "quantity": 1,
    "unit": "verified_zone_visit",
    "verification_status": "approved",
    "price_revision": "demo-1",
    "authorised_amount": {"value": 8000, "currency": "IQD", "unit": "IQD"},
    "settlement_status": "not_yet_settled"
  }
}
```

Use separate signed/validated event types such as `incident.created`, `task.funded`, `task.accepted`, `task.verified`, `task.disputed`, `payment.settled`, `payment.reversed`, `batch.accepted`, `batch.transferred`, `deposit.refunded`, `asset.commissioned`, `asset.maintenance_due`, `water.observation_recorded`, `lab.result_validated`, `treatment.bypass_reported`, `outcome.independently_verified`. Do not expose identity or payee banking data in public or cross-sector events. Specify actor/role, integrity verification, replay prevention, error semantics, retry, offline sync, schema migration, retention, correction, dispute handling and compatibility testing. Payment, task and material records have transactional invariants (no double funding, payment, redemption or impossible mass balance). Device clocks may be unreliable; track server receipt time separately.

### 16.5 User interfaces and AI

- Citizen: Arabic RTL-first, low data use, accessible controls, manual report location, nearest lawful drop-off, schedules, household guides and optional image classification. Kurdish/English and other languages as appropriate. No account needed for basic info and ordinary reports. Offline queue with consent.
- Operator: available eligible tasks, actual price, travel/estimated cost, route, safety and equipment requirements, status, receipts, earnings and dispute process. No child access. Do not expose private citizen identities unnecessarily.
- Merchant: accepted grades, prices, scale/tare, returns, receipts, stock/fill, collection request, refill and deposit reconciliation. Separate clean/dirty operations.
- Administrator/funder: needs/funding map, assignment and service quality, cash and material accounting, permits, audits and complaints; aggregated public dashboard. No unrestricted administrator access to all domains.
- Specialist asset/operator console: telemetry, alarms, lab results, uptime, maintenance, process verification; read-only data export for public/economic layers. Critical control only through approved dedicated operational systems.

AI use: on-device image classification where practical, approximate waste type/volume and confidence (not precise weight), duplicate similarity and clustering, before/after comparison for triage, route optimisation, price/stock and demand forecasts, anomaly detection, environmental forecasting and engineering scenario assistance. Build labelled datasets from consented and safe sources, including Iraqi lighting/dust/language/material variability. Evaluate false acceptance/rejection, calibration, subgroup/geographic bias, drift, network failure and adversarial inputs. Human verification for payment, disputes, hazardous classification, food sanitation, water compliance and public allegations. Keep classification metadata when raw media not required; store evidence securely when legally necessary. No AI-operated barrage or rail safety override.

### 16.6 Deployment, security and observability

Authentication and authorisation with role/attribute-based boundaries; scoped service identities, MFA for staff/admin, verified payee change controls, signed device/software updates, secrets management, encrypted transport/storage where appropriate, separate networks and credentials, audited break-glass access, least privilege and segmented backups. Use offline-first queues with conflict resolution, versioned events and recovery. Threat model shared data, public reporting, payments, devices, suppliers and critical infrastructure separately. Monitor availability, errors, latency, task/settlement lag, data quality, storage capacity, failed/duplicate events, outages and backup restoration. Define retention and deletion for PII and evidence, lawful regulatory access and incident response. Test disaster recovery and safe operational continuity; the economy/platform/cloud must not be a single point of failure for sewage, rail or flood safety.

## 17. Cylinder Seal integration

### 17.1 Verified companion scope and maturity

Repository: [modernecotech/cylinder_seal](https://github.com/modernecotech/cylinder_seal). The README and selected design docs were inspected in the conversation (README blob SHA `79133ec333ded646f733394d770a4bebc725b5d9`; blob SHA is not a release or commit pin). Cylinder Seal proposes an evidence-based national economic operating model: convert oil income and other capital into productive domestic assets, record domestic production and civic work, finance ministries through explicit taxes/levies and service contracts, maintain fiscal and macroeconomic safeguards, and distribute equal citizen dividends only from audited distributable surplus. Proposed INDHC = Iraq National Dividend Holding Company. Digital IQD is a proposed transaction/evidence rail under appropriate monetary authority, not an official CBI project or production CBDC.

Repository includes pilot-grade Rust models, SQL migrations, dashboards and scenario engines; a full deployable civic-work marketplace, wallets, real banking/CBDC integration, KYC, offline settlement, security audit, legal authority and independent macroeconomic validation remain open. Do not represent prototype analytics as validated national forecasts. [S23–S26]

### 17.2 EcoCollect as operational environmental civic-work implementation

Reuse the existing `cs-civic-work` concepts for task lifecycle, evidence, risk holds and payment eligibility rather than duplicate the national civic-work domain. Existing files identified: `crates/cs-civic-work`, `crates/cs-analytics/src/civic_work.rs`, `migrations/20260722000001_civic_work.sql`. Inspect actual interfaces/tests at implementation time; proposed API contracts in §16 are not guaranteed to match. EcoCollect owns environmental task definitions, GIS, logistics, shop/material operations, field verification and operational risk. Cylinder Seal consumes authorised evidence and financial events for economic accounting, civic-work and benefits. Pilot using licensed existing payments with shadow accounting; Digital IQD optional later if legally and technically approved. Do not gate essential participation on CBDC adoption or national economic reform.

| Cylinder Seal domain | EcoCollect extension / integration |
|---|---|
| National civic work | Voluntary paid environmental work, training, verification, anti-ghost-worker controls and appeal |
| Procurement and market discipline | Open equipment specs, beneficial ownership, tender comparability, milestone and delivery evidence |
| Facility recycling and capital markets | Brownfield-first workshop/plant rehabilitation; qualified industrial supply and financing lanes |
| Project pipeline and capital allocation | Costed, staged, independently reviewed EcoWater, EcoReserve, EcoHub and industrial projects |
| Environmental/social safeguards | Water budget, pollution, habitat, marshlands, heritage, worker safety, resettlement, monitoring and funded remediation gates |
| Federalism and governorate equity | Needs-based service coverage, agreements and unresolved jurisdiction tracking |
| Benefit realisation | Verified pollutant-load reductions, access, waste avoided, water reliability and actual cost savings; separate from cash revenue |
| Macro/fiscal stress and sequencing | Oil exposure, demand/FX, funding delays, debt sustainability and readiness gates |
| Citizen rights | Privacy, minors, voluntary participation, accessibility, grievance and human review |
| Domestic production and industry | Local demand aggregation, supplier qualification, manufacturing and import substitution |
| National data/cloud/AI | Deploy on suitable OSDC services without merging sensitive data or operational control |

Capital lanes: commercial recycling/containers/dispensers/repair manufacture; mixed paid service contracts for treatment, rail, irrigation and equipment; public goods for river restoration, drought storage, rural services and biodiversity. Assign actual payer and legal funding per project, fiscal affordability, DSCR only where relevant, environmental/technical gates, maintenance and lifecycle funding. No dividends from oil receipts, borrowing, asset revaluation, estimates or a transfer between public agencies. Audited net surplus only after legally required taxes, debt, maintenance, remediation, reserves and reinvestment. Non-profit EcoCollect does not distribute operating surplus to management.

### 17.3 Interface contract and development actions

Publish stable IDs for project, contract, asset, service, evidence and settlement. Provide versioned civic-task verification, payment settlement (confirmed only), procurement milestone, asset commissioning/maintenance, environmental outcome and budget records. Map to the existing Cylinder Seal economic operating kernel, benefit-realisation, environmental-social safeguards, project pipeline and civic-work models; add adapters/tests instead of changing their meaning. Exchange minimal data via scoped authenticated APIs; aggregate for national analytics. Separate identity, payment history, task details and public stats. Link proof to source record, not unverified AI claims. Define failure and reconciliation: payment outage cannot stop critical services; unverified evidence held, not automatically rejected; maintain appeal/compensating entries. Run sandbox integration with synthetic data, then approved pilot transactions through licensed services and independent audit.

Existing Cylinder Seal documents to use: `docs/unified-economic-model.md`, `docs/national-civic-work-system.md`, `docs/environmental-social-cultural-safeguards.md`, `docs/indhc-10-year-plan.md`, `docs/project-pipeline-and-investment-gates.md`, `docs/procurement-integrity-and-market-discipline.md`, `docs/benefit-realization-and-claim-audit.md`, `docs/federalism-governorate-equity-and-local-compacts.md`, `docs/national-program-sequencing-and-dependency-control.md`, `docs/facility-recycling-and-capital-markets.md`, `docs/national-data-centre-cloud-ai-sovereignty.md`, and legal, privacy and fiscal models. Only the README and selected four documents were directly inspected for the conversation; inspect others before coding. Do not duplicate or prematurely reorganise them.

## 18. OpenSourceRail integration

### 18.1 Verified companion scope and maturity

Repository: [modernecotech/OpenSourceRail](https://github.com/modernecotech/OpenSourceRail). Current README inspected in conversation describes published **v0.7.2** and open v0.8 production preparation. It combines city planning/GIS, train and power simulation, CAD/IFC vehicles/stations/viaducts, local manufacturing/stock/CAM and inspection workflows, supplier comparison, construction logistics, whole-life costing, control software and asset records. It includes Samawah exercises and Baghdad elevated zero-tunnel studies. Not manufacturing-ready or certified railway. [S27] Do not treat older rail concepts (e.g. alternative traction designs) as current baselines without checking current design decisions.

### 18.2 Engineering and physical synergies

| OSR capability | EcoCollect / combined application |
|---|---|
| Workbench and RustGIS interchange | Common mapping of demand, water outlets, roads, industrial sites, service corridors, neighbourhood access |
| Parametric engineering/CAD/IFC and analysis | Adapt proven methods for tanks, enclosures, gates, bins, wash units, fixtures, power and construction models |
| BOM, supplier enquiries and matched bids | Compare common component grades and whole-life costs, local content and evidence |
| Manufacturing, training and asset lifecycle | Common workshops, skill pathways, spares, serialised assets, inspections, maintenance |
| Construction corridors and station sites | Coordinate lawful separate ducts/fibre/reuse water pipes and landscaping where independently justified |
| Station precincts | Optional EcoPoint, refill shops, drinking water, commercial services, shaded public space outside passenger/safety zones |
| Depot and solar experience | Shared industrial capability and renewable energy studies, not unrestricted shared operational resources |
| Passenger network | Access to jobs, markets, public services and skills; not automatic waste freight solution |

Elevated viaduct space may provide shade or adjacent public amenities where safety/access/land allow. Maintain independent railway foundation protection, vehicle clearance, evacuation, electrical and fire safety, signalling and operational communications. No sewage pipes or dangerous material storage compromising structures or passenger areas. Avoid claiming that sharing physical corridors is always cheaper; compare independent construction and liability, land, utility separation and whole-life cost. Rail crossings and water-control changes require coordinated flood and geotechnical studies. Do not assume urban metro trains are suitable for hauling waste; study separate freight or road consolidation only with demand and safety justification.

Use shared design tools where proven useful (RustGIS, CAD/STEP/IFC, FreeCAD/SolidCraft, FieldCraft or independently validated solvers, ERPNext, FUXA/industrial gateways); tool names are candidates, not all verified production integrations. Reuse engineering methods rather than railway-specific safety logic for pumps or gates. Each sector requires its own qualified engineering and evidence. Use existing OSR docs `docs/DESIGN-DECISIONS.md`, `docs/gis/README.md`, `docs/engineering-models/README.md`, `docs/design-engine/coupled-railway/README.md`, and relevant city/production/partner documents as starting points; inspect actual versions and licences. No new railway construction is a prerequisite for EcoCollect pilots.

## 19. OpenSourceDataCentre integration

### 19.1 Verified companion scope and maturity

Repository: [modernecotech/OpenSourceDataCentre](https://github.com/modernecotech/OpenSourceDataCentre). README inspected in conversation (blob SHA `e12761acb56aeec9c9130cd89951977e75d0eb6a`, not a commit pin). The project is a sovereign, sustainable, maintainable data-centre reference architecture, software and mechanical design system, procurement and lifecycle/commissioning toolkit. Reference deployments: 50 kW edge micro, 250 kW regional pilot (10 racks at ~25 kW average), 1 MW regional production, 5 MW national/AI-ready. These are reference sizes, not mandated sites or capacity commitments. Includes open rack patterns, solar/storage and cooling concepts, FreeCAD/IFC/STEP, cost/BOM, reliability and assurance packs, Rust portal prototype, cloud/developer/security/data/AI services.

Current maturity: architecture and CSV-backed catalogues, calculators, shallow Rust portal with in-process sample data; many adapters are planning contracts. PowerDNS, NetBox, Keycloak, OpenBao and Argo CD read-first adapters exist per README, but are not yet fully wired to portal or persistent evidence. Production deployment, certified design, customer billing, write integrations, security and commissioning need validation. Do not overstate readiness or use the proposal to bypass professional data-centre/fire/electrical approval. [S28]

### 19.2 Shared digital infrastructure

OSDC provides a deployment and operations path, not national application logic. Use mature open-source infrastructure where appropriate: Proxmox/CloudStack/OpenStack, Kubernetes, Ceph/ZFS, NetBox/openDCIM, MAAS/Ironic/Metal3, Redfish/OpenBMC, Keycloak/OpenBao, GitOps, Forgejo/Harbor, OpenTofu, PowerDNS, monitoring, backup, security scanning, network protection and governed data products. Select supported stack for actual scale; avoid duplicating every technology listed. Data residency, sovereign keys and local repair/spares matter; sovereignty does not require domestic manufacture of every server chip or one monolithic national cloud.

```
National/regional sovereign compute and data services
  <-> regional cloud sites (sized on demand, resilient backup/DR)
      <-> municipal offices / factories / stations / treatment plants / shops
          <-> local gateways and embedded devices (offline and local control)
```

Host non-critical applications, GIS, object storage, evidence and analytics, material exchange, routing, shared engineering simulation, economic modelling, national hydraulic forecasting, AI inference/training and domestic public/commercial cloud services. Separate tenants/security domains, minimised data and lawful access for economic, environment, rail and water data. Do not grant universal administrator access to transactions, movements and personal information. Public dashboards read only aggregates. Critical operational data exports through segregated gateways; independent local protection remains operational if cloud or communications fail.

Use existing telecom first; consider independent fibre ducts and spare non-critical capacity along new rail corridors only where viable. Dedicated safety/signalling communications remain segregated. Data-centre location and regional redundancy need demand, electricity, flood, climate, legal and telecom studies. For Samawah use a small lab or existing hosting initially; 50 kW edge design is an expansion option, not an MVP requirement. Avoid procuring unused compute capacity. Consider commercial hosting of Iraqi researchers, universities, startups and industrial simulation to generate real revenue under suitable contracts.

### 19.3 Water/energy integration

Coordinate energy demands of rail (variable traction), computing (continuous plus schedulable jobs), wastewater (continuous), irrigation/pumping (some flexibility), recycling, wash systems and municipal equipment. Use solar/storage, microgrid studies and workload scheduling for flexible non-essential compute and suitable pumping/industrial processes. Preserve critical continuous operation and emergency reserve; no scheduling that risks sewage or safety. Analyse time-series load, power quality, seasonal generation, battery/backup and costs, not daily averages alone.

Datacentres must pass water-budget, drought and energy gates before expansion. Evaluate closed-loop liquid cooling, dry coolers, high-temperature loops, earth-assisted cooling, thermal storage and heat recovery against actual hot/dusty Iraqi conditions and equipment limits. Dry cooling may increase electricity use at high ambient temperatures; assess trade-off. Approved treated wastewater may be used for suitable non-potable cooling applications with treatment, chemistry, hygiene, backflow and permits; never assume it is suitable. Avoid increasing scarce water demand for national AI. Report actual water consumption and electricity, lifecycle costs and externalities, not artificially low subsidised costs. Share fabrication capability (racks, cabinets, cable trays, HVAC, pumps, solar mounting, electrical enclosures) without conflating technical qualification.

### 19.4 Integration work

Provide EcoCollect deployment manifest, data/storage/backup policy, authentication roles, environment secrets, observability and restore tests; document minimal lab deployment and regional production path. Integrate only proven OSDC adapters or mature components; track gaps as explicit dependencies. Use synthetic data for development. Validate system isolation, identity scopes, tenant quotas, costs, operational continuity and cloud failure scenarios. Use OSDC lifecycle/evidence commissioning approaches for shared infrastructure while maintaining domain-specific safety review. Production operations require real service agreements, fire/electrical/cooling commissioning, audit and trained staff.

## 20. Shared national engineering and industrial infrastructure

### 20.1 Four-pillar architecture

```
Cylinder Seal             -> economic model, capital, accountability, civic work
OpenSourceRail            -> mobility, engineering, design/manufacture/operate methodology
OpenSourceDataCentre      -> sovereign compute, cloud, AI, developer and data infrastructure
EcoCollect                -> environment, circular economy, municipal services, national water resilience

Common interfaces        -> project/asset IDs, GIS, requirements, evidence, cost, contracts, procurement
Shared industry          -> qualified suppliers, fabrication, testing, training, maintenance and logistics
National planning model  -> coupled resource, economic, infrastructure and service scenarios
```

Federated architecture, not one giant repository or one central operational controller. Each pillar remains useful independently and has distinct owners, legal authority, safety and security requirements. Shared APIs and evidence allow cross-project scenarios without forcing policy adoption. OpenSourceInfrastructure or a lightweight National Development Framework may eventually host genuinely reusable libraries and shared standards; do not extract prematurely or duplicate existing code. Identify common functions from actual implementations and their licences, with a clear maintainer and versioning model.

### 20.2 Domestic manufacturing synergies

| Industrial capability | Rail | Datacentre | Environment/water |
|---|---|---|---|
| Precast concrete and civil tooling | Viaduct/platform/foundation | Buildings/service works | Treatment basins, drainage, engineered structures |
| Steel fabrication and CNC | Frames and structures | Racks, cabinets | Tanks, presses, gates, frames |
| Aluminium and plastic processing | Qualified panels/interiors | Enclosures/cable systems | Food-grade containers, bins, panels |
| Electronics/control cabinets | Stations and qualified subsystems | Power, monitoring | Pump, dispenser, wash and regulator controls |
| HVAC, pumps and fluid systems | Climate control | Cooling | Treatment and water reuse |
| Solar and electrical | Traction/auxiliary infrastructure | Power/backup | Pumps, treatment, shops |
| Telecom and fibre | Rail communications | Regional cloud | Environmental telemetry |
| Industrial software, CAM, testing | Manufacturing and safety evidence | Commissioning | Appliances, industrial process qualification |

Aggregate verified demand across sectors to improve utilisation, supplier competition and local skills; screen underused existing Iraqi facilities before new CAPEX. Share procurement specs and manufacturing process knowledge, not unqualified components. A recycled rail safety component, potable water system, food-contact container or critical power device must pass its own specification and testing. Commercial production should have alternative customers and economic viability beyond public orders. Support repairability and second-source plans.

### 20.3 Integrated national digital twin

Build federated models, not a monolithic all-knowing prediction system. Shared reference geography and consistent assumptions connect: population/service needs; transport and accessibility; water network, drought/quality and withdrawals; waste/materials and processing; industry, suppliers and production; energy and computing; civil quantities and costs; employment; public budgets and benefits. Use calibrated domain models and independent solvers where appropriate. Interchange versioned scenario inputs/results with units, timestamps, evidence and uncertainty. Preserve solver-specific data and safety boundaries.

Example planning query: proposed Samawah industrial facility → Cylinder Seal affordability, demand and cashflows → OSR accessibility and supplier/civil options → EcoReserve water budget and drought reliability → EcoWater effluent treatment → EcoCycle feedstock/reuse → OSDC compute and energy → common training/manufacturing and independent environmental/financial evidence. Block or redesign if any legal, safety, water, affordability, maintenance or environmental constraint fails. Avoid counting transfers, duplicated benefits or shifting environmental costs between sectors. Compare against existing asset rehabilitation, alternative sites and no-build baseline.

## 21. Samawah demonstrator and rollout

### 21.1 Pilot sequencing and alternatives

Do not attempt comprehensive governorate coverage initially. Start with a manageable permitted corridor spanning urban, village, intermunicipal and safe waterway-adjacent settings. Reuse existing operators, shops, vehicles and industrial buyers. Baseline surveys and actual permissions/funding precede public service promises. The 1,120 m² existing Samawah building discussed previously could be assessed for a small development lab, training and prototype workshop, subject to ownership, zoning, structure, ventilation, power/cooling/fire safety. It is not assumed suitable for hazardous recycling, sewage processing or a production datacentre.

| Demonstrator / stage | Suggested scope (A; alternatives may overlap) | Purpose |
|---|---|---|
| Minimum circular neighbourhood | 100 households, 5 grocers, 2 bakeries, 1–2 approved water suppliers, 3 takeaway restaurants, 1 return point, optional shared washer, 6 months | Test prevention/reuse with safe products first, home compost and real savings |
| Household comparative pilot | 1,000 homes: four groups of ~250 (conventional comparator, dry separation, compost+dry, compost+dry+material incentives) | Determine actual incremental effects; adequate residual service in all groups; account for selection/season |
| EcoJunior subpilot | 300–500 homes / ~500 children, 3 schools, up to 10 shops | Voluntary safe education and family savings, no dangerous collection |
| Hardware demonstrator | 20 basic and 10 smart home kits, 3 kiosks, 1 adult-only press; 2 EcoRefill retailers as optional | Validate passive vs mechanical/electronic benefit; see §8 |
| EcoWork service corridor | Initially 8 funded work FTE equivalents, 15–30 registered adults, 5–6 existing vehicle options; 90-day proof then 6-month evaluation | Recurring collection, rural access, roads, banks and green services; no new fleet by default |
| Initial EcoWater | One ~100 m³/day candidate or cheaper diversion to existing plant if feasible | Prove monitored lawful treatment with full O&M |
| Expanded EcoWater | 3 × 100 + 500 m³/day hybrid lagoon/wetland, only if measured need/feasibility justify | Compare compact and low-energy technology |
| EcoReserve | Hydraulic digital twin, existing regulator survey and authorised smaller channel demonstration | National coordination, real usable storage and safety before major works |
| OpenSourceRail | Updated Samawah Workbench and industrial assessment, prototype planning | No requirement for full railway to prove initial environmental services |
| Cylinder Seal | Shadow ledger / approved civic-work and procurement evidence exchange | Demonstrate auditable cash/benefit distinction with licensed settlement |
| OpenSourceDataCentre | Existing hosting or small local compute lab, qualified deployment profile | Avoid overbuilding; expand towards 50 kW reference only with demand |

Indicative 8 FTE service allocation: urban 2, village/rural 2, intermunicipal roads/open land 1.5, safe river/canal-bank maintenance 1, sorting/logistics 1, independent inspection 0.5. Separate provision for administration, qualified specialist work and external audits. This is capacity, not a claim of actual staffing sufficiency. Independent inspection cannot be controlled by workers it verifies. Limit geography and route frequency to funded capacity; protect baseline residual collection.

Expanded EcoWater pilot capital scenario (A): three compact units $225k; 500 m³/day lagoon/wetland $150k; interception/pipes $50k; solar/backup $75k; monitoring/lab equipment $25k; engineering/approval/contingency $100k = $625k for nominal 800 m³/day (8,000 person equivalent at 100 L/day). Excludes land and recurring OPEX; check overlap and obtain quotations. Start with alternatives and outlet survey; not an approved budget.

### 21.2 Municipality and region archetypes

| Geography | Operating pattern |
|---|---|
| Small towns and villages | Mobile collection, local shops, shared compost, flexible multipurpose vehicles; accessible disposal first |
| Samawah/Al-Muthanna | Urban-rural corridor, existing recycler/export relationships, emerging industrial buyers, approved bank/ditch services |
| Najaf/Karbala | Seasonal demand surges around pilgrimage; safe high-throughput collection, reusable containers where hygienic and practical |
| Basra | Industrial/commercial streams, water salinity and pollution; qualified specialist contracts, high contamination caution |
| Baghdad | Multiple decentralised service centres/district budgets; integrated transit, high volumes, sewage outlet prioritisation |
| Rural districts and intermediate land | Bundled tasks, route clustering, contingency funding, jurisdiction register; lower density logistics |
| National basins | Authorised nationally coordinated storage/allocations, regional operators, monitoring and independent protection |

Phase 0 baseline and permissions; phase 1 independent circular neighbourhood and task MVP; phase 2 rural/industrial links and recurring services; phase 3 approved water treatment and physical restoration; phase 4 regulator modelling/rehabilitation and shared manufacturing/cloud evidence; phase 5 conditional regional/national scale. Earlier indicative year 1–10 sequence: household and collection (year 1), recycling/wastewater (1–2), regional water/control and employment (2–3), qualified industrial/rail and infrastructure (3–5), expansion (5–10). These are sequencing hypotheses, not promised timelines; no national programme dependency for first pilot. Scale only after evidence and authority.

## 22. Development backlog and acceptance gates

This is a proposed implementation backlog. Each item should become one or more issues with owner, requirements, source/assumptions, dependency, acceptance test, cost and release status. Use synthetic fixtures before live data. Parallelise independent workstreams, but gate field work on safety/legal/financial readiness. Keep research, design, prototype, approved pilot and production statuses separate.

| ID | Work package / concrete deliverable | Dependencies / acceptance gate |
|---|---|---|
| P0-01 | Establish EcoCollect repo, licence review, architecture decision records, scope, version and evidence register | README separates design, prototypes and deployed services; no fabricated readiness claims |
| P0-02 | Research and survey actual Samawah services, garden eligibility, material samples, fees, willingness, outlets, existing plants and buyers | Stratified baseline with dates, geographies, uncertainty, public/independent sources and consent |
| P0-03 | Legal and authority matrix, permits, NGO/contract model, child/privacy/payment review | Qualified Iraqi counsel and competent authorities before live commitments |
| P0-04 | Funded service agreement, safeguarding and worker/operator participation design | Independent oversight, fair rates, insurance, service continuity and complaints process |
| SW-01 | GIS responsibility registry with zones, corridors, waterways, risk and funding | Synthetic + verified pilot geography; unresolved incidents retained; access controls |
| SW-02 | Arabic PWA, optional local waste classification/manual report, duplicate handling and assisted reporting | Works on low-cost phones, RTL/accessibility, offline and privacy tests |
| SW-03 | Adult operator registry, vehicles, skills, risk rules, task catalogue and assignment state machine | No minor or unqualified high-risk task; funded atomic assignment and cancellation tests |
| SW-04 | Routing, guaranteed baseline coverage, mixed vehicle/service optimisation | Capacity, time, compatibility, safety, costs and equity; compare with manual dispatch |
| SW-05 | Evidence, independent verification, dispute and appeal | Multiple evidence sources, reviewer independence, fraud fixtures, no AI-only permanent bans |
| SW-06 | Contract/funding ledger, licensed payment adapter, reconciled receipts | Exactly-once economic effect, no overspend/duplicate settlement, reversal and offline tests |
| SW-07 | Merchant scale/return UI, material grade/offer and batch custody, stock limits | Confirmed buyer route, calibrated weights, split/merge mass balance, rejects and refund handling |
| SW-08 | Household subscriptions and refill/return pool | Explicit opt-in, no double charge/deposit count, cancellation/refund and reconciliation |
| SW-09 | Public dashboard, aggregate service outcomes and funding | Privacy review, independent evidence, no misleading claims from sensor gaps |
| SW-10 | Identity, security, retention, offline resilience and deployment | Threat model, penetration/restore/incident response; critical safety separate |
| HW-01 | Passive home compost and sack kit, instructions, property suitability guide | Six-month local tests across conditions, no dangerous materials, acceptable pests/odour/water |
| HW-02 | Optional modular EcoStation and sensor prototypes, drawings/BOM | Compare against passive kit, durability, calibration, repair and safe design checks |
| HW-03 | Staffed EcoPoint with commercial scale and reusable cassettes | Receipt/reconciliation, storage/fire/hygiene, pickup SLA and worker ergonomics |
| HW-04 | Adult-only EcoPress prototype (film/cans/PET as separate approved modes) | Qualified guarding/force/maintenance/misuse review; no access for children; buyer-compatible output |
| HW-05 | Reusable container standard and EcoRefill dry-product shop pilot | Food/contact material compliance, accurate tare, supplier batches, customer convenience and costs |
| HW-06 | EcoWash process and prototype, inspect off-the-shelf equipment first | Professional sanitation and UV/guard validation, allergen/microbiology/cleanability tests; no unsafe dry cycle |
| CY-01 | Buyer RFQs, 2026 facility registry, existing collectors partnership, trial loads | Written recent offers and specs, confirmed actual acceptance/settlement, alternate destinations |
| CY-02 | Hub feasibility and sorted material logistics with existing facilities | OPEX, storage, reject handling, safety and quality; no speculative stockpiling |
| CY-03 | Local processing vs export netback and qualified product trials | Independently validated yield, water/energy, product testing, realistic financing and sensitivity |
| EN-01 | Root-cause hotspot prevention, EcoGreen tree and waterway maintenance plans | Legal access, hazard screening, no ecological harm; independent recurrence and survival measurements |
| WA-01 | National/municipal outlet and existing wastewater asset inventory; flow/lab sampling | Representative influent, capacity, existing plant diversion feasibility, safe routes and permits |
| WA-02 | Compare temporary diversion, MBBR, anaerobic/lagoon/wetland; costed selection | Licensed engineering, process/peak/effluent/sludge/backup/environmental feasibility; no raw untreated bypass as normal operation |
| WA-03 | Standard modular tank/process drawings, controls, BOQ, supplier enquiries | Professional safety/hydraulic/geotechnical review; independently qualified components and documented assumptions |
| WA-04 | Install permitted EcoWater demonstrator and commission biological process | Verified compliant effluent, lab and flow records, redundancy, sludge disposal, maintenance budget; startup not equal commissioning |
| WA-05 | Approved reuse and monitoring, continuous operational service agreement | Non-potable separation, water/salinity, user demand, laboratory evidence, fault and bypass drills |
| WR-01 | National river/canal authority compact and infrastructure inventory | Competent national/regional authority participation; no independent municipal gate control |
| WR-02 | Calibrated hydraulic/storage/water allocation models with scenarios | Survey and current operations, mass balance, existing storage baseline, flood/ecology/salinity/drought validation |
| WR-03 | Compare retrofit, adjustable barrages, deep/off-channel and groundwater options | Independent engineering/environmental safety, cost/reliable water, permissions; no unapproved river works |
| WR-04 | Approved existing/smaller regulator demonstrator, if feasible | Qualified operator and local safety, verified flows/levels and downstream commitments; coordinated national review |
| IN-01 | Common ID/event/schema version specification and synthetic cross-project contracts | Compatibility tests with companion repositories; privacy/safety boundary review |
| IN-02 | Cylinder Seal civic-work/contract/payment/benefit adapters and shadow accounting | Use actual module interfaces; independent verification, licensed payments and no CBDC assumption |
| IN-03 | OSR GIS, BOM/asset/engineering evidence reuse and factory screening | Versioned exports; no copied safety software; domain-specific qualification |
| IN-04 | OSDC minimum deployment profile and cloud/service maturity integration | Live supported components, backup/restore, isolation, resource/cost measurements |
| IN-05 | Combined national energy/water/industrial/cashflow scenario model | Consistent inputs, no double counting, independent validation, constrained portfolio gates |
| PI-01 | Run minimum circular neighbourhood and operator pilot with field evaluation | Funded and approved scope, independent measurement, user feedback, safety and payments |
| PI-02 | Decide expand/modify/hold/stop by evidence; publish honest pilot results | Demonstrated service/quality, viable budgets, authority support and remediation of outstanding risks |

### 22.1 Release gates

- **G0 evidence-only:** missing authority, field data, funding or safety review; research and simulation only. No public operational claim.
- **G1 software prototype:** synthetic data, demonstrable workflows and tests; no live public funds, child accounts, dangerous hardware or control of infrastructure.
- **G2 hardware bench prototype:** supervised test specimens, independent hazard and sanitation/engineering plan; not public deployment or certification.
- **G3 controlled field pilot:** documented permissions, competent staff, funding, insurance, independent verifier, data/privacy and safeguarding review, working complaint/fallback routes, approved disposal and buyer contracts. Professional domain commissioning for EcoWater and any physical water controls.
- **G4 verified service:** sustained evidence of safe operation, payment/reconciliation, quality and maintenance; independently evaluated outcomes and actual unit economics. Publish limitations.
- **G5 controlled scale:** verified demand, legal/financial/engineering and environmental gates, procurement and redundancy; independent fiscal/technical audit. No blanket national deployment claim from one pilot.
- **Hold/rollback:** unmet legal, safety, funding, environmental, equity or performance threshold triggers investigation, redesign or safe transition. Honour earned wages and essential service obligations; do not abruptly stop treatment or critical controls.

## 23. Measurement, validation and test plan

### 23.1 Outcome measures and independent evaluation

Baseline before deployment, with comparable untreated/control locations where ethical and practical; repeat measurements at equivalent seasons and locations. All areas retain adequate basic services; do not withhold essential sanitation for an experiment. Record methodology, denominator, sample selection, uncertainty, seasonal changes, interventions outside EcoCollect and attribution. Citizen report counts alone are not condition measures; fewer complaints could mean cleaner streets or reduced trust. Collection volume may decrease due to prevention or due to missed collection. Verify independently.

| Domain | Metric / denominator | Desired direction |
|---|---|---|
| Prevention | kg waste generated/household/day; packaging units purchased/avoided; reuse cycles and losses | Lower actual generation; more safe reuse |
| Household | Refill total cost and household net savings; sustained composting; water/pest/odour impact | Lower costs, suitable adoption and safe operation |
| Junior | Voluntary participation, safe activity, family savings, safeguarding incidents | Education and no exploitation; no tonnage quotas |
| Cleanliness | Litter items or mass per 100 m of sampled street/road/bank; audited cleanliness score | Improvement across all areas |
| Dumping | Hotspot recurrence rate, size, time since restoration, resolved root causes | Reduce recurrence |
| Services | On-time scheduled visits, missed collection, coverage by population and zone, unresolved needs | Reliability and equitable coverage |
| Materials | Source-separated mass, contamination, verified actual reuse/recycling yield, stock age, rejects and final disposal | Higher genuine recovery, no unnecessary generation |
| Logistics | Vehicle-km, fuel/kWh per tonne AND per service unit, visits and route time | Lower avoidable logistics cost |
| Workers | Net earnings per hour after expenses, payment delays, training, injuries, appeals | Fair earnings and safety; timely payments |
| Governance | Settled vs committed funds, duplicates, irregularities, audit resolution, service withdrawal | No unfunded commitments, improved accountability |
| Wastewater | Verified compliant m³/day, pollutant mass prevented, bypass volume, lab results and uptime | Lower discharge pollution, safe operation |
| Water security | Incremental active storage, reliable demand served, intake outages, downstream compliance, salinity/quality, flood risk | Improved reliability without harm |
| Greening | Tree survival at 12/24 months, shade, water use and native habitat condition | Better liveability per unit water |
| Industry | Qualified local supplier share, actual unit costs, uptime, jobs, accepted output | Measurable local capability |
| Digital | Availability, offline recovery, security incidents, backup restore, resource use | Reliable and privacy-preserving operations |
| Economics | Actual cash revenue, verified savings, OPEX/CAPEX and funded service costs; separately measured public benefits | Affordable service and no double count |

Initial proposed six-month pilot goals (A, revise after baseline): 50% lower measured litter density in treated sites; 50% reduction in recurrence at targeted dumping hotspots; >95% scheduled task completion; 100% traceable deliveries to authorised destinations; >98% verified on-time operator payments; zero unfunded paid-task commitments and unauthorised burning by operators; all disputed jurisdictions tracked; independently reconciled financial/material records. Zero serious injuries is a safety objective, not evidence of adequate safety management; investigate near misses and stop unsafe activities. Wastewater, reuse and river standards must be set by competent authorities and verified project-specific engineering, not generic numeric goals. Do not claim national extrapolation from a small pilot without evidence.

### 23.2 Software verification

- Domain unit tests and property tests: legal state transitions; no double assignment, overspend, duplicate payouts/refunds, negative stock, invalid money/unit conversion, impossible batch mass without documented losses; reject stale quote/schema and missing evidence; ensure approvals independent of payee.
- Integration tests: offline event replay, concurrent claims, payment-provider timeouts and duplicate webhooks, reversal/refund, GPS inaccuracy and manual pins, data export/import, identity scopes, buyer rejection and split/merge lineage, sensor faults and clock drift, partial network outages, backup/restore and migration rollback.
- Simulation tests: route capacity by volume and weight, missed collection, unprofitable job premiums, fuel and demand variation, fairness and baseline coverage, seasonality, material contamination, buyer defaults, budget stress and environmental need without funds. Scenario outputs include model version, input hashes and assumptions.
- AI tests: representative local dataset, false acceptance/rejection, uncertainty, duplicate detection, reused images, spoofed evidence, drift, review burden, adverse incentives and bias. No automatic final compliance, criminal accusation or permanent ban.
- Security tests: role isolation, token/session lifecycle, payment and event replay, unauthorised payee changes, abuse/rate limits, secret rotation, patch/dependency and container scanning, backup restoration and incident exercises. Cross-project integrations must not leak PII or expose industrial write paths.
- UX tests: Arabic RTL, low-end devices, weak/offline connectivity, accessibility, users without phones, merchant workflows, operators' understandable net-income and safety details, simple cancellation/appeal. Field validation before scale.

### 23.3 Physical and specialist verification

| System | Validation requirements before public operation |
|---|---|
| Compost / household | Measured feed volume, residence/cure time, maturity, odours, pests, water use, drainage, summer exposure, durability and user instructions |
| Kiosk / storage | Legal metrology, material acceptance, stock/fire/hygiene limits, ergonomics, security, dust/heat, calibration, missed collection and overflow plans |
| Compactors | Competent mechanical/electrical design review, inaccessible danger zones, safe cleaning/jam clearance, independent guarding/interlock verification, no junior access, compatible output and maintenance |
| Refill / EcoWash | Food-contact materials, cleanability, validated microbiological/allergen performance, worst-case container geometry and dirty load, temperature/chemical/rinse/dry checks, safe UV enclosure, potable water source and hygienic layout, power failure and rejection behaviour |
| Recycling industrial | Trial buyer acceptance, actual yield/quality, material certification for end product, emissions/effluent/fire/worker safety, rejects route and lifecycle economics |
| EcoWater | Qualified treatment design, hydraulic loading and peak/failure tests, effluent labs, reliable aeration/power, sludge plan, containment, safe emergency routing, trained staff and funded service O&M |
| EcoReserve | Survey, hydraulic and structural/geotechnical review, calibrated model, independent flood/drought and ecological assessment, safe operating rules, downstream compliance and manual/local safety under failure |
| Shared rail / data infrastructure | Sector-specific professional commissioning, segregation, failure tests and independent safety assurance; shared interfaces do not transfer certification |

Record physical results, nonconformities and corrective actions. Do not release a public product or open a hazardous facility because a drawing or simulation passes. Engineering authority, acceptance scope and independent reviewers must be named. Ensure field measurements are representative, instruments calibrated and units consistent.

## 24. Open decisions, risk register and next actions

### 24.1 Decisions explicitly not yet made

| Open decision | Needed evidence / decision owner |
|---|---|
| Legal registration, asset ownership and fund model | Iraqi legal, accounting, public procurement and regulatory advisers; founding governance |
| Actual garden eligibility, household composition and uptake | Stratified local survey and six-month pilots |
| Whether to offer household subscriptions vs contracted public service | Affordability, service gap, willingness, actual operator economics and lawful terms |
| Local material prices and end buyers | Recent written RFQs, truck quotes, trial batches and settled purchases |
| Status of announced Iraqi recycling plants | Direct company/authority confirmation, commissioning and environmental review |
| Deposit and producer sponsorship model | Written agreements, eligible products, funding/clearing and consumer protection; not assumed EPR law |
| Refill product categories and equipment | Food-safety review, merchant margin and household total-cost tests, water quality |
| Whether EcoStation sensors/compactors and EcoWash justify investment | Comparative passive/supervised trials, certified components, safety, maintenance and unit economics |
| Existing sewage plant spare capacity, outlet flows and treatment options | Authority inventory, flow monitoring, laboratory analysis, diversion feasibility |
| Actual additional national river storage | Bathymetry, survey, rating/storage curves, existing baseline, inflows, ecology, flood/salinity and national authority approval |
| Safe and affordable treated-water reuse | Lab, irrigation/industrial requirements, salinity/soil, permits, actual demand |
| Funding scale and recurring O&M | Secured contracts, independent fiscal/engineering review, maintenance reserves and stress tests |
| Shared building/workshop and cloud capacity | Ownership and permit, structural/MEP/fire review, demand and actual cost; no assumed production site |
| Companion interfaces and shared libraries | Inspect current source/licences/releases, agree maintainers, compatibility and security tests |

### 24.2 High-priority risk register

| Risk | Consequence | Mitigation / stop condition |
|---|---|---|
| Government payment delay or corruption | Unpaid operators, abandoned service | Prefund/secure commitments, independent audit, reserves, continuity plan; stop unfunded new work |
| Lack of public adoption | Low throughput, no savings | Convenient affordable services, small pilots, alternative channels; do not scale equipment without use |
| Unviable recycling economics | Stockpiles, losses and illegal disposal | Verified buyer netback, contracts, fallback destinations, stock limits; halt unfunded acceptance |
| Higher waste rewarded | Manufactured waste and rebound | Prevention-first metrics, fixed maintenance pay, deposit controls, no self-report bounty |
| Child exploitation | Harm, missed education, illegal work | Parent-led safe household programme only; exclude from adult tasks and machinery; safeguarding review |
| Food hygiene failure | Illness or allergen cross-contact | Qualified sanitation, testing, dedicated containers, reject/withdraw unsafe process |
| Compactor/UV injury | Serious worker or public harm | Independent safety design, guards, interlocks, trained adult access; no unsafe public prototype |
| Untreated sewage bypass | Pollution and public health risk | Qualified operation, backup, independently monitored quality/flow and authorised contingency; safe escalation |
| Raised river levels without adequate treatment | Eutrophication, contamination, intake risk | Treat sources first, independent quality and hydraulic review; hold retention changes |
| Unauthorised/failed water control | Flooding, downstream shortages | National authority, local protection, flood capacity, manual fallback and independent engineering approval |
| Additional storage overstated | Poor investment and national water allocation | Incremental mass balance, verified baseline, evaporation and uncertainty; independent model audit |
| Shared platform cyber/privacy failure | Surveillance, theft or critical outages | Federated data and safety domains, least privilege, independent controls, restore and audit |
| Excessive capital or complexity | Unfinished infrastructure, unused hardware | Brownfield-first, simple modules, compare COTS, phase-gated investment, maintenance first |
| Ecological or cultural harm | Habitat loss, heritage or livelihood damage | Environmental/social safeguards, consultation, approvals and remediation; redesign or stop |

### 24.3 Immediate development order

1. Establish the standalone EcoCollect repo and evidence/assumptions register, using this file as initial master requirements. Identify actual project owners and legal/safety advisers. Do not reorganise the companion repos yet.
2. Create the Samawah baseline and authority/asset/buyer surveys. Request written quotations/specifications from Al-Shumookh, steel/plastics projects, Al-Mufid, Al-Baadya, Duhok and existing traders/collectors. Verify real destinations and costs before household price offers.
3. Build a synthetic-data MVP for GIS/reporting, funded tasks, verification, material records and receipts; test Arabic/offline UX and accounting invariants. Integrate licensed payment sandbox and Cylinder Seal shadow events only after boundary review.
4. Prototype passive home kits and staffed EcoPoints using existing shops; compare optional sensors and compaction without child access. Test reuse and safe bulk retail first; qualify cleaning before expanding to higher-risk food products.
5. Prepare separate professionally engineered EcoWater outlet studies and existing treatment diversion options; select a permitted small pilot with funded ongoing operation. Prepare EcoReserve inventory and national hydraulic study under water authority, not local improvised gate construction.
6. Map actual transferable OSR manufacturing/GIS/evidence tools and OSDC hosting components; deploy minimum viable infrastructure and verify operational separation. Build shared supplier and industrial demand model from real orders, not aggregate hypothetical demand.
7. Run monitored pilots, publish independently evaluated physical and economic results, revise or terminate unsuccessful approaches. Scale only after demonstrated readiness and funded obligations.

## 25. International precedents and source register

### 25.1 International innovation catalogue

The objective is to reuse proven methods rather than invent everything. The earlier research identified the following precedents. Unless specifically marked V in the source register, treat examples and performance figures as leads (R) requiring refreshed original-source and operating-economics validation. Company claims are not independent audits. No partnership is implied.

| Precedent | Relevant lesson / research action |
|---|---|
| SWaCH, Pune, India | Self-employed waste collector cooperative, household fees and municipal support, recycling income; investigate integration of informal workers, rights and actual O&M. [SWaCH](https://swachcoop.com/) |
| Bank Sampah, Indonesia | Staffed neighbourhood waste banks, simple weighing and material savings; adapt through existing retailers. |
| Wecyclers, Nigeria | Low-cost cargo cycles/tricycles, household rewards, material aggregation and franchise/enterprise logistics. [Wecyclers](https://wecyclers.com/) |
| Plstka and Bekia, Egypt | Arabic recycling collection and rewards; examine actual retention, price and payment practices. [Plstka](https://www.plstka.com/en) |
| Ecoenel, Brazil | Recycling credits against household bills; possible merchant/collection/mobile-credit equivalents, subject to contracts. Earlier report cited 500 t and R$247k credits in São Paulo Q1 2026. |
| Restore Solutions Smart Eco-llection Bin, Philippines | Supervised/automated rewards for clean sachets/wrappers, producer participation and downstream products; consider batch verification instead of per-wrapper expensive automation. |
| Obaggo, USA | Heat/pressure film densification at home; useful standard output concept, but avoid household heat processing initially. [Obaggo](https://www.obaggo.com/) |
| Clear Drop, USA | Soft plastic compactor blocks and collection network; high-cost consumer appliance not default in Iraq. |
| Recycle BC, Canada | Retail/depot flexible-packaging collection, compatible downstream process; simplify household sorting only where buyer supports mixed stream. [Recycle BC](https://recyclebc.ca/) |
| FlexCollect, UK | Bagged flexible film through existing collections; earlier final trial report ~160k households, 400+ t, ten authorities; later LGA analysis noted low yields and poor economics. [Report](https://flexibleplasticfund.org.uk/flexcollect-report-2025) |
| Japan / JICA Takakura | Low-cost biological household compost baskets, municipal support and hybrid return systems. [JICA guidance](https://www.jica.go.jp/english/activities/issues/env_manage/study_takakura.html) |
| Eawag black soldier fly processing | Potential farm/market organics route; specialist sanitation/feed controls and climate suitability, not household default. [Technical resources](https://www.eawag.ch/en/department/sandec/projects/mswm/black-soldier-fly-biowaste-processing/) |
| Ricron Panels, India | Specialist mixed/multilayer plastic panels and furniture; test fire, UV, mechanical and emissions performance. |
| Precious Plastic, Netherlands/global | Open-source shredders, extruders, presses and local manufacturing guidance; qualified machine design and suitable feedstock essential. [Precious Plastic](https://www.preciousplastic.com/) |
| Sungai Watch / Sungai Design, Indonesia | River waste interception, sorting and recovered-plastic furniture; premium product demand absorbs only part of collection. [Sungai Watch](https://sungai.watch/) |
| Algramo, Chile | Reusable packaging and dispensing small quantities economically; use simple merchant-assisted refill first. |
| Alner, Indonesia | Refill/return through existing neighbourhood shops and waste banks; use distributor return logistics. |
| CEFLEX | Flexible packaging design for recyclability and material compatibility. [Design guidelines](https://guidelines.ceflex.eu/guidelines/) |
| HolyGrail digital watermarks | Advanced packaging identification/sorting, producer collaboration; database/barcode and supervised acceptance first. |
| CreaSolv, Newcycling, Saperatec and BOSS-2D | Advanced separation/delamination/solvent/density processes; research and qualified industrial partnerships, not assumed household or pilot capabilities. |
| Posimat / Traktech / Winterhalter / Hobart | Air rinse/particle removal for suitable clean containers and efficient professional wet washing; combine only with validated hygienic processes. [S15] |
| India drain treatment and international constructed wetlands | Supplementary decentralised treatment, clogging and hydraulic risks; intercept source sewage, professionally assess. |
| River Murray, Australia; Luanhe, China; Tempe, USA | Coordinated pools, variable levels, adjustable barrages and harsh-climate maintenance trade-offs; site-specific feasibility. [S22] |

### 25.2 Key references and evidence status

Dates and status are important: links to public sources and repository branches may change. Archive or pin exact versions and record retrieval dates when building the evidence register. This consolidation rechecked selected high-impact sources on 10 December 2026; earlier research leads are retained for completeness but not presented as freshly verified. No supplier was contacted, no laboratory or field survey undertaken and no binding commercial quotation obtained.

| Ref | Source | Status / use |
|---|---|---|
| S01 | [Iraqi Commission of Statistics and GIS — Environmental Statistics 2025, municipal services](https://www.cosit.gov.iq/documents/environment/stat/Full%20Report/%D8%A7%D9%84%D8%A7%D8%AD%D8%B5%D8%A7%D8%A1%D8%A7%D8%AA%20%D8%A7%D9%84%D8%A8%D9%8A%D8%A6%D9%8A%D8%A9%20%D9%84%D9%84%D8%B9%D8%B1%D8%A7%D9%82%20%D9%82%D8%B7%D8%A7%D8%B9%20%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA%20%D8%A7%D9%84%D8%A8%D9%84%D8%AF%D9%8A%D8%A9%202025.pdf#page=24), published 2026, Table 2, printed p.15 | V: original table/page image checked; scope of total is report coverage (not all Iraq). Table 5 tonnage still to recheck. |
| S02 | [World Bank — Tigris Adaptation and Healthy River, concept PID P513829, 25 May 2026](https://documents1.worldbank.org/curated/en/099052526092071737/pdf/P513829-9134ed47-b72c-4b74-8fc5-51a57ca79d51.pdf#page=5), paras 6–7, printed p.4 | V: page image checked. Concept-stage source, not evidence of project approval or commissioning. |
| S03 | [UN Iraq — Rain Brief, 5 June 2026](https://iraq.un.org/en/316784-rain-brief-recent-rainfall-and-water-situation-iraq) | V: historical live storage and national water stress snapshot. |
| S04 | [WITS/UN Comtrade — Türkiye imports, HS 3915, 2024](https://wits.worldbank.org/trade/comtrade/en/country/TUR/year/2024/tradeflow/Imports/partner/ALL/product/3915) | V: Iraq row. Declared trade values, not buyer offers. |
| S05 | [WITS — Türkiye imports, HS 391510, 2024](https://wits.worldbank.org/trade/comtrade/en/country/TUR/year/2024/tradeflow/Imports/partner/ALL/product/391510) | V: PE scrap Iraq row. No film-specific breakdown. |
| S06 | [WITS — Türkiye imports, HS 470710, 2024](https://wits.worldbank.org/trade/comtrade/en/country/TUR/year/2024/tradeflow/Imports/partner/ALL/product/470710) | V: Iraqi kraft paper scrap values/quantity. |
| S07 | [WITS — Türkiye imports, HS 760200, 2024](https://wits.worldbank.org/trade/comtrade/en/country/TUR/year/2024/tradeflow/Imports/partner/ALL/product/760200) | V: Iraqi aluminium scrap row; not just cans. |
| S08 | [Al-Muthanna Investment Commission — Al-Shumookh paper factory announcement](https://miciraq.gov.iq/?p=410) | V: announced capacity/progress and wastewater plans; actual operation U. |
| S09 | [Al-Shumookh Paper Production Co. — company description](https://www.alshomokhpaper.com/about.html) | V: designed recovered-paper feedstock, 500 t/day and Al-Najmi location. Commissioning/purchase demand U. Public contacts listed on company site. |
| S10 | [Al-Muthanna Investment Commission — aluminium and plastics project](https://miciraq.gov.iq/?p=15) | R: earlier announcement; site verification barrier prevented refreshing detailed figures. Obtain original notice and direct confirmation. |
| S11 | [Al-Muthanna Investment Commission — Samawah steel factory](https://miciraq.gov.iq/?p=565) | V: announced 80% progress, 500 t/day initial, 1,000 future target. Actual operation U. |
| S12 | [Iraqi National Investment Commission — Muthanna industrial opportunities](https://investpromo.gov.iq/muthana-industry-and-minerals-sector/) | V: general waste sorting/recycling opportunity listed; not evidence of construction. Exact 20-donum site from earlier research R. |
| S13 | [Al-Mufid International](https://www.almufidrecycle.com/) | R: company PET processing lead; refresh operating capacity and purchasing terms. |
| S14 | [Al Rawafed Plastic](https://alrawafidplastic.com/en/about-us/) | R: manufacturer lead; recycled feedstock acceptance U. |
| S15 | [Posimat air rinsing](https://www.posimat.com/en/other-solutions/rinsers/posirinser-air-rinser), [Traktech](https://www.traktechsl.com/rinsers-for-bottles/?lang=en), [Winterhalter reusable warewashing](https://www.winterhalter.com/uk-en/applications/reusables-warewashing/) | R: technology precedents. Check actual performance/specs and food-safety suitability. |
| S16 | [VNG International — Green Plastic Factory Iraq procurement package](https://www.vng-international.nl/app/data/uploads/2025/01/VNG-International-SDLG-Iraq-%E2%80%93-Green-Plastic-Factory-Information-Package.pdf), [Save Plastics Iraq project](https://saveliving.nl/project/iraq/) | R: original tender and technology partner lead from earlier review; not freshly checked page images or actual operating economics. |
| S17 | [WITS trade database](https://wits.worldbank.org/) | R: Iraqi 2024 polyethylene imports in earlier review; refresh exact HS 3901 subcategories, values, period and grades. |
| S18 | [UNICEF Iraq MBBR procurement notice 9181798](https://www.ungm.org/Public/Notice/196239), 29 March 2023 | V: Annex L1–L7 drawings listed for 25–200 m³/day and regional BoQs. Actual drawings not independently engineered or certified here. |
| S19 | UNICEF Iraq — Baghdad Medical City 2023 and MBBR 2021–25 reports | R: retrieve original installation and performance records through [UNICEF Iraq](https://www.unicef.org/iraq/). |
| S20 | IOM/UNEP — Islah, Dhi Qar constructed wetland, Feb 2026 | R: retrieve project handover, as-built and performance reports; confirm design vs actual flow. |
| S21 | WHO wastewater reuse guidance; UNICEF Erbil greywater project; local Al-Muthanna pollution reports | R: refresh original guidance and project records; apply current Iraqi standards. [WHO](https://www.who.int/) |
| S22 | [Murray–Darling Basin Authority](https://www.mdba.gov.au/), Luanhe barrage engineering study (2022), [City of Tempe](https://www.tempe.gov/), [HEC-RAS documentation](https://www.hec.usace.army.mil/confluence/rasdocs/rasum/latest/introduction-to-hec-ras) | R: international precedents and hydraulic modelling reference; retrieve site-specific primary papers before design. |
| S23 | [Cylinder Seal README](https://github.com/modernecotech/cylinder_seal/blob/main/README.md) | V: directly inspected during conversation, conceptual/pilot-grade scope. |
| S24 | [Cylinder Seal civic work](https://github.com/modernecotech/cylinder_seal/blob/main/docs/national-civic-work-system.md) | V: inspected selected content; initial models, not deployable marketplace. |
| S25 | [Cylinder Seal unified model](https://github.com/modernecotech/cylinder_seal/blob/main/docs/unified-economic-model.md), [INDHC ten-year plan](https://github.com/modernecotech/cylinder_seal/blob/main/docs/indhc-10-year-plan.md) | V: inspected selected content; not official budgets or forecasts. |
| S26 | [Cylinder Seal environmental/social safeguards](https://github.com/modernecotech/cylinder_seal/blob/main/docs/environmental-social-cultural-safeguards.md) | V: inspected selected content; not regulatory approvals. |
| S27 | [OpenSourceRail README](https://github.com/modernecotech/OpenSourceRail/blob/main/README.md) | V: inspected current scope and v0.7.2/v0.8 boundary during conversation. |
| S28 | [OpenSourceDataCentre README](https://github.com/modernecotech/OpenSourceDataCentre/blob/main/README.md) | V: inspected architecture, reference capacities and prototype boundary during conversation. |

### 25.3 Research queue for source expansion

Retrieve exact primary documents (title, publisher, publication date, page/table, version and URL) for Iraq's National Environment Strategy 2024–2030, National Development Plan, Samawah waste composition and meteorological studies, SEI Basra circular economy study, Arab Barometer Iraq 2021–22, UNAMI informal waste worker safety and UN-Habitat Basra collector pilot, current laws/regulations in §15, OECD deposit-return and procurement integrity guidance, UNEP Mosul debris recycling, JICA composting, UK FlexCollect/LGA film economics, food hygiene/UV/air-rinse research, Iraqi water allocation and national centre mandates, existing barrages and water supply data, and Turkish price/trade/import regulations. Where exact links were not retained from earlier research, do not manufacture citations: obtain them in the next evidence-validation task. Store raw public trade datasets and calculations, not just rounded values. Confirm source recency before presenting any figure as current.

---

## Closing development mandate

EcoCollect is intended to be a practical, independently useful environmental system that can gradually connect to the other three open projects. Cylinder Seal supplies the proposed economic and accountability framework; OpenSourceRail supplies a transferable engineering and manufacturing methodology and mobility infrastructure; OpenSourceDataCentre supplies a path to sovereign computing; EcoCollect turns these capabilities into healthier communities, cleaner waterways, resource efficiency and reliable environmental services.

**Success is not tonnes of rubbish collected, money spent, machinery installed, or a river made visually fuller. Success is less preventable waste and pollution, safer and more affordable services, genuine water security, fair local employment, and measurable improvements in everyday life at sustainable lifecycle cost.**

End of master development specification.
