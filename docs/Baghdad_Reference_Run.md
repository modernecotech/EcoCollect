# Baghdad reference run

The public evidence run joins real municipal statistics, actual mapped road and water context, and the published Baghdad railway proposal. It checks the civic-work handoff and restores the resulting public bundle on the local host. Operational eligibility, service delivery, settlement and field outcomes still require authorised source records.

## Run it

Use Python 3.13, Git and Rust 1.100.0. Run these commands from the EcoCollect checkout. The preparation command fetches the exact companion commits into a versioned directory under `build/companions`. The first Cargo build may download the dependencies pinned by Cylinder Seal.

```bash
python3 tools/companions.py
python3 tools/baghdad-dossier.py build build/baghdad
python3 tools/baghdad-dossier.py verify --reference build/baghdad
python3 -m pip install -r requirements-ci.txt
python3 tools/check-contracts.py build/baghdad
python3 -m unittest discover -s tests -v
```

With the validation dependencies installed, `python3 tools/baghdad-dossier.py replay build/baghdad` prepares the pins, builds and verifies the dossier, and writes `execution-receipt.json`. This receipt records the EcoCollect revision, whether its checkout was clean, companion and data revisions, tool versions, input and output digests, and the checks that passed. It travels alongside the canonical bundle and restore receipt.

Use a fresh output path to build another dossier. For a different checkout layout, pass the same `--workspace` to the preparation and build commands. Existing checkouts at that location must match the pinned revisions and have clean tracked files. Verification uses the dossier files directly and can run without the companion checkouts. Use plain `verify` for older dossiers. Start reading at `build/baghdad/README.md`.

The [reference run manifest](../data/baghdad/reference-run.json) records the tested companion commits, the OpenSourceRail publication ID and the locally verified bundle and archive hashes. The reference check compares the canonical bundle digest. The restore check compares the archive with its receipt and verifies every restored file. [EcoCollect CI](https://github.com/modernecotech/EcoCollect/actions/workflows/ci.yml) runs these checks and uploads the public dossier from each successful build.

The [Baghdad v1 schemas](../contracts/baghdad-v1.schema.json) describe the current file interfaces, including the restricted field packet and review receipt. The dossier check validates each public interface by filename. The restricted reviewer checks evidence links and custody relationships offline.

## Test a companion upgrade

Run the accepted replay first. Then supply a full companion commit to the candidate replay. The current baseline includes the Rail exporter tested in the [recorded upgrade run](https://github.com/modernecotech/EcoCollect/actions/runs/48803375175). This example tests a newer OSDC companion while retaining the accepted geography source.

```bash
python3 tools/baghdad-dossier.py replay build/accepted
python3 tools/baghdad-dossier.py replay build/osdc-upgrade --accepted build/accepted \
  --candidate OpenSourceDataCentre 14e6ebeb0ae802b5c5b542391b99142156f3c3e4
```

The candidate must preserve the case inputs, evidence classes, civic-work review and controls, and verified restore. A new Rail data commit requires an explicit `--geography-source-revision`. Its release must retain the expected layer kinds and observed or proposed labels. Review changed geography and provenance before updating the accepted manifest. Candidate results have their own digest and receipt. The same checks are available by running EcoCollect CI manually with an exact companion commit from the reviewed repository. [EcoCollect CI](https://github.com/modernecotech/EcoCollect/actions/workflows/ci.yml)

| Producer | Output | What the run verifies |
| --- | --- | --- |
| EcoCollect | `municipal-baseline.json`, `bundle.json` | Published coverage reconciles to population counts separately for the Baghdad Mayoralty and outskirts. The manifest records each artifact digest and the checked-out companion revisions. |
| OpenSourceRail | `geo/geo-release.json` and three GeoJSON layers | Observed road and water context remains distinct from the proposed rail network. Source revisions, scope, attribution and the published planning candidate travel with the data. |
| Cylinder Seal | `civic-work-intake.json`, `civic-work-review.json` | The intake is tied to the municipal baseline. The review lists missing records and preserves the settlement state. Its default programme controls describe the software profile rather than agreed field policy. |
| OpenSourceDataCentre | `deployment/public-dossier.zip`, `deployment/deployment-evidence.json` | The public bundle is backed up, restored into a fresh directory and checked file by file. The receipt covers the evidence files on this host. Platform commissioning and recovery objectives require separate evidence. |

The data is transcribed from the Iraq Commission of Statistics and Geographic Information Systems' environmental statistics report for the 2025 municipal services sector. The source register retains PDF pages 24 and 25 for tables 2 and 3. The indexed official tables supplied the figures for this run. Direct download from the legacy publisher URL redirected to an unavailable file during verification. [Baseline data and source links](../data/baghdad/municipal-services-2025.json)

The coverage figures describe published reporting areas. Use a locally reviewed boundary and verified schedules before drawing conclusions about any district or collection route. Confirm access restrictions, availability and authorised receiving points with the responsible operator. The rail layer describes a proposal. Its source geometry stays available for planning comparisons.

In May 2025, Kalima reported a signed Karrada collection contract. In early July, the Iraqi Media Network relayed the municipality's account of a signed three-year contract and a handover. Al-Mada named the reported operator. Later in July, Azzaman described signing as forthcoming. The procurement custodian must confirm which agreement covers the reported handover and provide the records for field review. [Public leads register](../data/baghdad/public-case-leads.json) · [May report](https://www.kalimaiq.org/news/details/39184) · [Al-Mada handover report](https://almadapaper.net/wp-content/uploads/2025/07/080720255938.pdf#page=4) · [Azzaman July report](https://www.azzaman-iraq.com/vrsfls/cntnt/file/66857.pdf#page=3)

Baghdad Mayoralty's 2025 statistical report lists **254,067 tonnes of waste collected** for the Karrada municipal department. This is a full-year municipal total. Attribution to a particular contract, work order or receiving facility requires the linked records from the responsible custodians. Use the figure as public district context when reviewing a field packet. [Mayoralty statistical report, printed page 9](https://api.amanatbaghdad.gov.iq/files/2bcd79ee-b221-4c17-9c4e-73edb58a814a.pdf#page=10)

## Serve the accepted dossier

The EcoCollect container loads the accepted public dossier into PostgreSQL and serves it at `GET /api/v1/baghdad/evidence`. The `/healthz` route checks that the service can read the expected evidence snapshot. The response retains the civic-work and settlement status from the accepted dossier.

OpenSourceDataCentre provides the deployment and recovery rehearsal. The API uses a read-only database identity. The accepted snapshot recovered onto a fresh Debian guest with its own Docker Engine and returned the same response. [Deployment and recovery procedure](https://github.com/modernecotech/OpenSourceDataCentre/blob/main/docs/commissioning/backup-restore-test.md#baghdad-public-api-recovery) · [Clean-host recovery evidence](https://github.com/modernecotech/OpenSourceDataCentre/blob/main/docs/commissioning/evidence/baghdad-clean-host-recovery.json)

## Evidence handoff for the first field case

| Required record | Custodian or reviewer | Minimum information to obtain under authorised access |
| --- | --- | --- |
| Local authority | Responsible Baghdad municipal body or delegated service operator | Scope and effective dates, authority reference, service boundary and escalation responsibility. |
| Funded commitment | Programme finance owner | Approved scope, funding source, budget or spending limit, approved pricing and applicable dates. |
| Assignment | Service operator | Work order, assigned service area, schedule, confirmed eligibility and work performed. |
| Independent verification | Agreed independent verifier | Dated decision, verifier authority, evidence references and any open disputes. |
| Receiving receipt | Authorised receiving facility | Dated custody receipt, destination reference, unit and quantity or documented rejection. |
| Provider confirmation | Payment provider and finance reconciler | Linked transaction and funding references, amount, currency, effective time and reconciled outcome or reversal. |

Keep originals with their custodians. Review the access and publication scope before bringing opaque references into the integration. `civic-work-review.json` shows which inputs are missing. A supplied reference enters document review. Settlement moves through an authorised reconciliation process using provider records. The public backup path handles approved aggregate records and planning artifacts.

## Review a restricted field packet

The field reviewer accepts a JSON object with `schema` set to `ecocollect.field-case.v1`, `data_class` set to `restricted`, a steward-assigned `case_id`, `reporting_area_id`, the SHA-256 of `data/baghdad/municipal-services-2025.json` and a `records` object. Choose one of the reporting area IDs in the baseline. Put `null` in each of the six named slots whose source record is pending. For a supplied record, include its opaque `id`, `custodian_id`, `source_sha256` and a `links` object. The source digest identifies the original held by the custodian. An authorised reviewer compares that digest with the original during document review.

| Record slot | Required linked record IDs |
| --- | --- |
| `local_authority` | Empty `links` object |
| `funded_commitment` | `local_authority` |
| `assignment` | `local_authority`, `funded_commitment` |
| `independent_verification` | `assignment` |
| `receiving_receipt` | `assignment` |
| `provider_confirmation` | `funded_commitment`, `assignment`, `independent_verification` |

Run the public baseline once to prepare the pinned Cargo dependencies. Use existing restricted storage outside the project checkouts and choose a fresh output file.

```bash
python3 tools/check-contracts.py --kind field-case /secure/path/field-case.json
python3 tools/field-case.py /secure/path/field-case.json --output /secure/path/field-review.json
python3 tools/check-contracts.py --kind field-review /secure/path/field-review.json
```

The reviewer checks present links, rejects reused or conflicting record IDs and checks that the assignment and verifier declare separate custodians. It runs Cylinder Seal offline and writes a restricted receipt with owner-only permissions. Pending source records stay pending. A complete packet goes to document review, and a provider reference goes to reconciliation. The receipt contains case and status metadata and digests. The public bundle builder has its own fixed public input list.

The schema checks validate the packet and receipt shapes and reject unsupported versions. Correction and reversal events belong to the authorised reconciliation process and require their own contract before they can enter this exchange.

## Read or operate the case page

Read the [resident case](Baghdad_Collection_Case.md) in the repository or open `/baghdad` on the running public service. The loader checks the accepted dossier before publishing it. The page also checks its reviewed bundle identifier against PostgreSQL on each request. When promoting a new dossier, review the case text and update both its displayed digest and its leading bundle marker. A mismatch returns HTTP 503.

The **Baghdad API and recovery** job uses the accepted artifact from the same workflow run, the application's Dockerfile and a pinned OSDC deployment checkout. It compares the public JSON with the dossier, checks database permissions and verifies identical API and resident-page responses after restoration. The OSDC workflow runs the same rehearsal against its pinned EcoCollect release. [Deployment and test procedure](https://github.com/modernecotech/OpenSourceDataCentre/blob/main/docs/commissioning/backup-restore-test.md#regular-integration-check)

Both service jobs validate replay and recovery receipts against the same v1 contract and retain a portable release package. Stage the previous and proposed packages to rehearse changing the public endpoint and returning it to the previous snapshot. [Publication and rollback procedure](https://github.com/modernecotech/OpenSourceDataCentre/blob/main/docs/commissioning/backup-restore-test.md#publish-a-baghdad-snapshot-and-return-to-the-previous-release)
