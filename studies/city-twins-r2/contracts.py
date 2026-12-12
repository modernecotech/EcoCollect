"""Validate synthetic OCDS / OC4IDS publication packages using pinned schemas offline."""
import json
from pathlib import Path
from jsonschema import Draft4Validator,FormatChecker
from referencing import Registry,Resource
ROOT=Path(__file__).resolve().parent

def main():
    folder=ROOT/"standards"
    schemas=[json.loads(f.read_bytes()) for f in folder.glob("*-schema.json")]
    registry=Registry().with_resources((s["id"],Resource.from_contents(s)) for s in schemas)
    provider={"name":"City twins simulation publisher"}
    stamp="2027-01-01T00:00:00Z"
    ocid="ocds-213czf-SIM-BGD-R2";pid="oc4ids-bu9hgi-SIM-BGD-R2"
    project_value=round(json.loads((ROOT/"metropolitan/inputs/rail.json").read_bytes())["cost"]["cost_cases"]["base"]["installed_planning_usd_m"]*1e6)
    # This individual planning package is a whole-network direct scope, counted inside the project budget.
    direct=json.loads((ROOT/"metropolitan/inputs/rail.json").read_bytes())["cost"]["cost_cases"]["base"]["direct_scope_usd_m"]["track_walkways"]*1e6
    buyer={"id":"sim-buyer","name":"Simulated Baghdad infrastructure buyer"}
    ocds={"uri":"https://example.invalid/simulation/ocds","version":"1.1","publishedDate":stamp,"publisher":provider,
       "releases":[{"ocid":ocid,"id":ocid+"-planning-1","date":stamp,"tag":["planning"],"initiationType":"tender","language":"en",
                "parties":[dict(**buyer,roles=["buyer"])],"buyer":buyer,
                "planning":{"rationale":"Simulated planning exercise for track and walkways on the existing metropolitan plan.",
                            "budget":{"id":"SIM-track","projectID":pid,"amount":{"amount":round(direct),"currency":"USD"}}}}]}
    oc4ids={"uri":"https://example.invalid/simulation/oc4ids","version":"0.9","publishedDate":stamp,"publisher":provider,
            "projects":[{"id":pid,"updated":stamp,"title":"Baghdad metropolitan railway — simulated planning record","language":"en",
                "description":"Constant 2026 USD planning allowance. Open scope and engineering holds remain in the network study.",
                "status":"preparation","sector":["transport"],"publicAuthority":buyer,"parties":[dict(**buyer,roles=["publicAuthority"])],
                "budget":{"amount":{"amount":project_value,"currency":"USD"}},
                "contractingProcesses":[{"id":"SIM-track","summary":{"ocid":ocid,"title":"Track and walkways planning scenario"}}]}]}
    for name,obj,schemafile in (("ocds",ocds,"release-package-schema.json"),("oc4ids",oc4ids,"project-package-schema.json")):
        schema=json.loads((folder/schemafile).read_bytes())
        Draft4Validator(schema,registry=registry,format_checker=FormatChecker()).validate(obj)
        (folder/(name+"-simulation.json")).write_text(json.dumps(obj,indent=2,ensure_ascii=False)+"\n")
    print("Both synthetic packages pass the pinned schemas, including references to nested schemas.")
if __name__=="__main__":main()

