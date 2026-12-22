"""Analysis of water meter billing records."""

import matplotlib.pyplot as plt
import networkx as nx
import pandas as pd

METER = "Meter Number"
VENDOR = "Vendor Name"
MONTH = "Revenue Month"
USE = "Consumption (HCF)"
REQUIRED = [METER, VENDOR, MONTH, USE]


def load(file) -> pd.DataFrame:
    data = pd.read_excel(file)
    missing = [column for column in REQUIRED if column not in data.columns]
    if missing:
        raise ValueError(f"The file is missing these columns: {', '.join(missing)}")
    data = data.dropna(subset=REQUIRED)
    if data.empty:
        raise ValueError("The file has no complete records.")
    return data.astype({METER: str, VENDOR: str, MONTH: str})


def monthly_use(data: pd.DataFrame, meter: str) -> pd.Series:
    return data[data[METER] == meter].groupby(MONTH)[USE].sum().sort_index()


def meter_summary(data: pd.DataFrame) -> pd.DataFrame:
    """Total, average and month-to-month variation in use for every meter."""
    monthly = data.groupby([METER, MONTH])[USE].sum()
    summary = monthly.groupby(METER).agg(["count", "sum", "mean", "min", "max", "std"])
    summary["variation"] = summary["std"] / summary["mean"].where(summary["mean"] > 0)
    summary = summary.drop(columns="std")
    summary.columns = ["Months", "Total", "Average", "Lowest", "Highest", "Variation"]
    return summary.sort_values("Total", ascending=False)


def network_figure(data: pd.DataFrame):
    """Draw suppliers and meters, with thicker lines for higher consumption."""
    use = data.groupby([VENDOR, METER])[USE].sum()
    graph = nx.Graph()
    for (vendor, meter), amount in use.items():
        graph.add_edge(vendor, meter, use=amount)
    vendors = set(data[VENDOR])
    colors = ["#1d6fa5" if node in vendors else "#9ad1f0" for node in graph]
    largest = max(use.max(), 1)
    widths = [1 + 5 * edge["use"] / largest for *_, edge in graph.edges(data=True)]

    figure, axes = plt.subplots(figsize=(9, 5))
    layout = nx.spring_layout(graph, seed=1)
    nx.draw_networkx(graph, layout, ax=axes, node_color=colors, width=widths, edge_color="gray", font_size=9)
    labels = {(a, b): f"{edge['use']:g} HCF" for a, b, edge in graph.edges(data=True)}
    nx.draw_networkx_edge_labels(graph, layout, labels, ax=axes, font_size=8)
    axes.margins(0.2)
    axes.axis("off")
    return figure


def build_prompt(meter: str, use: pd.Series) -> str:
    history = "\n".join(f"- {month}: {value:g} HCF" for month, value in use.items())
    return (
        f"Monthly water consumption of meter {meter} (1 HCF = 100 cubic feet):\n{history}\n\n"
        "Point out unusual months, list likely causes to check, and suggest practical ways "
        "to reduce use and even out the fluctuations. Use only these figures."
    )
