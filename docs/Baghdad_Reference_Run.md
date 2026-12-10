# Baghdad reference run

The public evidence run joins real municipal statistics, actual mapped road and water context, and the published Baghdad railway proposal. It checks the civic-work handoff and restores the resulting public bundle on the local host. Operational eligibility, service delivery, settlement and field outcomes still require authorised source records.

## Run it

Use Python 3.13 and Cargo with `cylinder_seal`, `OpenSourceRail` and `OpenSourceDataCentre` beside `EcoCollect`. The first Cargo build may download the dependencies pinned by Cylinder Seal. Run these commands from the EcoCollect checkout.

```bash
python3 tools/baghdad-dossier.py build build/baghdad
python3 tools/baghdad-dossier.py verify build/baghdad
python3 -m unittest discover -s tests -v
```

Use a fresh path to build another dossier. For a different checkout layout, pass `--workspace` to `build`. Verification uses the dossier files directly and can run without the companion checkouts. Start reading at `build/baghdad/README.md`.

The [reference run manifest](../data/baghdad/reference-run.json) records the tested companion commits, the OpenSourceRail publication ID and the verified bundle hashes. Compare it with the new run's bundle manifest before attributing any differences to the municipal data.

| Producer | Output | What the run verifies |
| --- | --- | --- |
| EcoCollect | `municipal-baseline.json`, `bundle.json` | Published coverage reconciles to population counts separately for the Baghdad Mayoralty and outskirts. The manifest records each artifact digest and the checked-out companion revisions. |
| OpenSourceRail | `geo/geo-release.json` and three GeoJSON layers | Observed road and water context remains distinct from the proposed rail network. Source revisions, scope, attribution and the published planning candidate travel with the data. |
| Cylinder Seal | `civic-work-intake.json`, `civic-work-review.json` | The intake is tied to the municipal baseline. The review lists missing records and preserves the settlement state. Its default programme controls describe the software profile rather than agreed field policy. |
| OpenSourceDataCentre | `deployment/public-dossier.zip`, `deployment/deployment-evidence.json` | The public bundle is backed up, restored into a fresh directory and checked file by file. The receipt covers the evidence files on this host. Platform commissioning and recovery objectives require separate evidence. |

The data is transcribed from the Iraq Commission of Statistics and Geographic Information Systems' environmental statistics report for the 2025 municipal services sector. The source register retains PDF pages 24 and 25 for tables 2 and 3. The indexed official tables supplied the figures for this run. Direct download from the legacy publisher URL redirected to an unavailable file during verification. [Baseline data and source links](../data/baghdad/municipal-services-2025.json)

The coverage figures describe published reporting areas. Use a locally reviewed boundary and verified schedules before drawing conclusions about any district or collection route. Confirm access restrictions, availability and authorised receiving points with the responsible operator. The rail layer describes a proposal. Its source geometry stays available for planning comparisons.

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
