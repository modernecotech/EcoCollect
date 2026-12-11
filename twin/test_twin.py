import sys
import unittest
from pathlib import Path

from mcp import ClientSession, StdioServerParameters, stdio_client

from model import SOURCES, simulate, weather


class TwinTests(unittest.TestCase):
    def test_source_reconciliation(self):
        waste = SOURCES["waste"]
        self.assertEqual(sum(waste["district_t"].values()), waste["reported_total_t"])
        air = SOURCES["airport"]
        self.assertEqual(sum(air["monthly_movements"]), air["annual_movements"])
        self.assertEqual(sum(r["source"].startswith("NOAA") for r in weather()), 235)

    def test_custody_cash_and_recourse(self):
        summary, rows = simulate("rehabilitation", "combined", 16, 42)
        self.assertEqual(sum(r["demand_kg"] for r in rows), 254067000)
        backlog, paid, invoiced = 0, 0, 0
        self.assertTrue(any(r["appeal_resolved_in_window_on"] for r in rows))
        for row in rows:
            backlog += row["demand_kg"] - row["received_kg"]
            self.assertEqual(row["backlog_kg"], backlog)
            self.assertEqual(row["dispatched_kg"], row["received_kg"] + row["returned_kg"])
            if row["payment_reference"]:
                self.assertLess(row["verified_in_window_on"], row["settled_in_window_on"])
            paid += row["settled_today_cents"]
            invoiced += row["invoice_cents"]
            self.assertLessEqual(paid, invoiced)
        self.assertEqual(paid, sum(r["invoice_cents"] for r in rows if r["payment_reference"]))
        self.assertLessEqual(invoiced + summary["capital_usd"] * 100, round(summary["funding_usd"] * 100))
        self.assertTrue(all(r["received_kg"] == 0 for r in rows[175:182]))
        self.assertEqual(rows[180]["site_downtime_hours"], 23)
        self.assertEqual(rows[181]["site_downtime_hours"], 24)

    def test_disruption_sensitivity_and_replay(self):
        lower, rows = simulate(trials=4, district="dora", funding_scale=0.5)
        self.assertEqual((lower, rows), simulate(trials=4, district="dora", funding_scale=0.5))
        normal, _ = simulate(trials=4, district="dora")
        self.assertGreater(lower["outcomes"]["closing_backlog_t"]["p50"], normal["outcomes"]["closing_backlog_t"]["p50"])
        with self.assertRaises(ValueError):
            simulate(trials=4097)


class AgentTools(unittest.IsolatedAsyncioTestCase):
    async def test_stdio_comparison_and_work_order(self):
        params = StdioServerParameters(command=sys.executable, args=[str(Path(__file__).with_name("server.py"))])
        async with stdio_client(params) as streams, ClientSession(*streams) as client:
            await client.initialize()
            tools = await client.list_tools()
            self.assertEqual({t.name for t in tools.tools}, {"twin_inputs", "compare_investments", "inspect_work_order"})
            result = await client.call_tool("compare_investments", {"trials": 2})
            self.assertFalse(result.is_error, result.content)
            self.assertEqual(len(result.structured_content["options"]), 3)
            row = await client.call_tool("inspect_work_order", {"trials": 2, "day_of_year": 181, "shock": "grid-outage"})
            self.assertEqual(row.structured_content["intake_channel"], "offline")
            invalid = await client.call_tool("inspect_work_order", {"day_of_year": 0})
            self.assertTrue(invalid.is_error)
