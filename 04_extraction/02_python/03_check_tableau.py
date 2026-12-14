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

    controls = ("Purchased", "State", "Category", "Route", "SellerGroup")
    # Use explicit shared filter groups for all five controls.
    expected = {str(i): field for i, field in enumerate(controls, 3)}
    sheets = xml.findall("worksheets/worksheet")
    dashboards = xml.findall("dashboards/dashboard")
    assert len(sheets) == 24 and len(dashboards) == 3
    hidden = xml.findall("windows/window[@class='worksheet'][@hidden='true']")
    assert {w.get("name") for w in hidden} == {w.get("name") for w in sheets}
    param = xml.find("datasources/datasource[@name='Parameters']/column")
    assert [m.get("value").strip('"') for m in param.findall("members/member")] == ["Day", "Week", "Month"]
    assert param.get("value") == '"Month"'
    source = xml.find("datasources/datasource[@name='federated.daily']")
    for field, denominator in [("ReturnTrend", "Eligible"), ("LateTrend", "Measured")]:
        calc = source.find(f"column[@name='[{field}]']/calculation")
        assert f"SUM([{denominator}]) >= 2" in calc.get("formula")
    for sheet in sheets:
        filters = sheet.findall("table/view/filter[@filter-group]")
        groups = {f.get("filter-group"): f.get("column").split(":")[1] for f in filters}
        assert groups == expected, sheet.get("name")
    for dashboard in dashboards:
        cards = dashboard.findall("zones/zone[@type-v2='filter']")
        assert {card.get("param").split(":")[1] for card in cards} == set(controls)
        visible = {
            z.get("name") for z in dashboard.findall("zones/zone")
            if z.get("name") and not z.get("type-v2")
        }
        assert len(visible) == 8 and all(card.get("name") in visible for card in cards)
        assert dashboard.find("zones/zone[@param='[Parameters].[Grain]']") is not None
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
