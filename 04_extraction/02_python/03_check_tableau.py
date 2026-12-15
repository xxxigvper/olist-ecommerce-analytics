"""Compare Tableau's packaged daily source with the published Olist analyses."""
from pathlib import Path
from xml.etree import ElementTree
from zipfile import ZipFile

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
EXPORTS = ROOT / "04_extraction" / "03_exports"


def match(actual, expected):
    np.testing.assert_allclose(actual, expected, atol=0.005, rtol=0)


def main():
    with ZipFile(ROOT / "05_visualization" / "Olist.twbx") as package:
        workbook, = [n for n in package.namelist() if n.endswith(".twb")]
        xml = ElementTree.fromstring(package.read(workbook))
        with package.open("Data/Daily.csv") as source:
            df = pd.read_csv(source, parse_dates=["Purchased"])

    dimensions = "Purchased State Route SellerGroup Category Segment Plan DelayBand".split()
    metrics = (
        "Orders Revenue Freight LeaderSales NewBuyers Eligible Returned Measured Misses "
        "Reviews LowScores PostReviews PostLow"
    ).split()
    assert df.columns.tolist() == dimensions + metrics
    assert not df.duplicated(dimensions).any()
    assert df.Orders.ge(1).all()

    controls = ("State", "Category", "Route", "SellerGroup")
    # Use explicit shared filter groups for the four dimensions. Date parameters also reach the prior period.
    expected = {str(i): field for i, field in enumerate(controls, 4)}
    sheets = xml.findall("worksheets/worksheet")
    dashboards = xml.findall("dashboards/dashboard")
    assert len(sheets) == 48 and len(dashboards) == 4
    hidden = xml.findall("windows/window[@class='worksheet'][@hidden='true']")
    assert {w.get("name") for w in hidden} == {w.get("name") for w in sheets}
    param = xml.find("datasources/datasource[@name='Parameters']/column")
    assert [m.get("value").strip('"') for m in param.findall("members/member")] == ["Day", "Week", "Month"]
    assert param.get("value") == '"Month"'
    source = xml.find("datasources/datasource[@name='federated.daily']")
    for field, denominator in [("ReturnTrend", "Eligible"), ("LateTrend", "Measured")]:
        calc = source.find(f"column[@name='[{field}]']/calculation")
        assert f"SUM([{denominator}]) >= 2" in calc.get("formula")
    # The change labels need both time windows. The other views only use the selection.
    for sheet in sheets:
        filters = sheet.findall("table/view/filter[@filter-group]")
        groups = {f.get("filter-group"): f.get("column").split(":")[1] for f in filters}
        assert groups == expected, sheet.get("name")
        period = sheet.find("table/view/filter[@column='[federated.daily].[none:InRange:nk]']")
        comparison = sheet.get("name").endswith(" comparison")
        assert (period is None) == comparison
        if not comparison:
            assert period.find("groupfilter").get("member") == '"Keep"'
    pages = ["00 Data Dictionary", "01 Sales", "02 Customers", "03 Operations"]
    assert [db.get("name") for db in dashboards] == pages
    windows = xml.findall("windows/window[@class='dashboard']")
    ids = {w.get("name"): w.find("simple-id").get("uuid") for w in windows}
    assert len(set(ids.values())) == len(pages)
    assert list(ids) == pages and windows[0].get("maximized") == "true"
    dates = xml.findall("datasources/datasource[@name='Parameters']/column[@datatype='date']")
    assert [d.get("value") for d in dates] == ["#2016-09-15#", "#2018-08-29#"]
    assert all(d.get("param-domain-type") == "any" and d.find("range") is None for d in dates)
    definitions = {r.text for r in dashboards[0].findall("zones/zone/formatted-text/run")}
    labels = {s.get("name").split(" - ", 1)[1][:-11] for s in sheets if s.get("name").endswith(" comparison")}
    assert len(labels) == 12 and labels <= definitions
    for dashboard in dashboards:
        actions = [b.get("action") for b in dashboard.findall("zones/zone/button")]
        assert actions == [f'tabdoc:goto-sheet window-id="{ids[page]}"' for page in pages]
    for dashboard in dashboards[1:]:
        cards = dashboard.findall("zones/zone[@type-v2='filter']")
        assert {card.get("param").split(":")[1] for card in cards} == set(controls)
        visible = {
            z.get("name") for z in dashboard.findall("zones/zone")
            if z.get("name") and not z.get("type-v2")
        }
        assert len(visible) == 16 and all(card.get("name") in visible for card in cards)
        params = dashboard.findall("zones/zone[@type-v2='paramctrl']")
        assert [c.get("param") for c in params] == [
            "[Parameters].[Grain]", "[Parameters].[From]", "[Parameters].[To]"
        ]
        assert all(c.get("mode") == "type_in" for c in params[1:])
        assert sum(n.endswith(" trend") for n in visible) == 4
        assert sum(n.endswith(" comparison") for n in visible) == 4

    # 1–30 April vs 2–31 March. Both windows include 30 days.
    current = df[df.Purchased.between("2018-04-01", "2018-04-30")].sum(numeric_only=True)
    prior = df[df.Purchased.between("2018-03-02", "2018-03-31")].sum(numeric_only=True)
    match([current.Orders, prior.Orders], [6798, 6735])
    match((current.Revenue / prior.Revenue - 1) * 100, 6.4626)
    match((current.Misses / current.Measured - prior.Misses / prior.Measured) * 100, -14.1624)
    match((current.Returned / current.Eligible - prior.Returned / prior.Eligible) * 100, 0.3081)
    assert df["Returned"].le(df["Eligible"]).all()
    assert df["Eligible"].le(df["NewBuyers"]).all()
    assert df["Misses"].le(df["Measured"]).all()

    monthly = pd.read_csv(EXPORTS / "01_monthly.csv", parse_dates=["month_start"])
    totals = df.groupby(df.Purchased.dt.to_period("M"))[["Orders", "Revenue", "Freight"]].sum()
    assert totals.index.equals(pd.PeriodIndex(monthly.month_start, freq="M"))
    match(totals.values, monthly[["total_orders", "total_revenue", "total_freight"]].values)
    peak = df.loc[df.Purchased == "2017-11-24", ["Orders", "Revenue"]].sum()
    match(peak.values, [1147, 149916.58])
    by_day = df.groupby("Purchased").Revenue.sum()
    match(by_day.groupby(by_day.index.to_period("M")).max(), monthly.peak_sales_brl)

    repeat = pd.read_csv(EXPORTS / "04_repeat.csv").set_index("days_after_first").loc[90]
    match([df.Eligible.sum(), df.Returned.sum()], [repeat.eligible_buyers, repeat.repeat_buyers])
    routes = pd.read_csv(EXPORTS / "06_delivery.csv").set_index("route").drop("All")
    match(df.groupby("Route")[["Measured", "Misses"]].sum().loc[routes.index].values,
          routes[["orders", "late"]].values)
    sellers = pd.read_csv(EXPORTS / "09_seller_screen.csv")
    screen = sellers.query("sales_band == 'High' and risk == 'Flagged' and post_screen == 'Flagged'")
    subset = df[df.SellerGroup == "Flagged twice"]
    match([subset.Orders.sum(), subset.Revenue.sum()], [screen.orders.sum(), screen.revenue.sum()])

    # Reconcile the same H1 slice under daily, Monday-week and monthly grouping.
    sp = df[(df.State == "SP") & df.Purchased.between("2018-01-01", "2018-06-30")]
    reference = pd.read_csv(EXPORTS / "03_state.csv").set_index("state_code").loc["SP"]
    for grain in ("D", "W-SUN", "M"):
        buckets = sp.groupby(sp.Purchased.dt.to_period(grain))[["Orders", "Revenue"]].sum()
        match(buckets.sum().values, [reference.orders_18, reference.revenue_18])
    print(f"Matched {len(df):,} daily groups, {len(sheets)} sheets and {len(dashboards)} dashboards.")


if __name__ == "__main__":
    main()
