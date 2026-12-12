# National resources

The Iraqi transition study in Cylinder Seal imports this [physical module](physical.py), its [technology profile](technology.json) and the frozen [R2 integrated account](../studies/city-twins-r2/results/baghdad-integrated.csv). The model uses one case, `metro_12y` with `current`. It preserves the metropolitan allocation and the district replacement. That account includes hosting and the full proposed railway.

Every technology parameter is hypothetical. Prices are constant USD, power flows in GWh, water flows in million m³ and material flows in tonnes. Qualification is a scenario admission flag. It cannot certify a product. Cooling surfaces and storage pathways require Iraqi field or supplier evidence. Annualised cycles do not size a real storage installation.

For adjacent checkouts, run `python3 -B sync_inputs.py` in `../cylinder_seal/national` relative to the EcoCollect repository root. After an intentional revision, refresh the snapshots there, run the national tests and regenerate the comparison. Leave the existing R2 sources and receipts intact.

The national extension reserves essential electricity first, then allocates minimum shares for pumps, food, repairs and computing before sharing the residual. The priority shares in the profile are assumptions. Reprocessing needs a matching resin buyer, a funded take-back service, wash water, power and an acceptable grade. Rejected tonnes stay visible. The least-cost storage option compares qualified electric service only.

Run `python3 -B national/extend_city.py` to reproduce [2047–51](city-tail.csv) from the [metropolitan schedules](../studies/city-twins-r2/metropolitan/results/annual.csv). Only the 2046 current district service and its share remain fixed. City cash, hosting and railway operations follow the published year. The original twenty-year R2 study remains intact. Test with `python3 -B -m unittest discover -s tests -p test_national_physical.py`.
