# CS 31 Pthon_Final Project
# Nazar Hammam
"""
2022 California Governor Election — County Analysis
CS31 project: read county results, compare candidates, and export summaries.
Place the CSV beside this file or update DATA_FILE_PATH.
"""
import csv
from pathlib import Path
from typing import Any

DATA_FILE_PATH = Path(r"C:\Nazar Hammam\lectures\LBCC\Fall2026\CS 31_Python\Projects\Final Project\Final Project Update\Data\california_2022_governor_county_results.csv")
OUTPUT_DIR = Path(__file__).resolve().parent / "Output"
CANDIDATES = ("Gavin Newsom", "Brian Dahle")
FIELDS = ["County", "County_Seat_City", "Winner", "Gavin Newsom_Votes", "Gavin Newsom_Pct",
          "Brian Dahle_Votes", "Brian Dahle_Pct", "Newsom_Margin_Pct", "Total_Votes"]


def load_data(path: Path) -> dict[tuple[str, str], dict[str, Any]]:
    data: dict[tuple[str, str], dict[str, Any]] = {}
    with path.open(encoding="utf-8-sig", newline="") as file:
        for row in csv.DictReader(file):
            county, candidate = (row.get("County") or "").strip(), (row.get("Candidate") or "").strip()
            if candidate not in CANDIDATES or not county: continue
            key: tuple[str, str] = (county, candidate)
            if key not in data:
                data[key] = {"votes": 0, "seat": (row.get("County_Seat_City") or "").strip()}
            raw = (row.get("Votes") or "0").replace(",", "").strip()
            data[key]["votes"] += int(float(raw)) if raw else 0
    return data


def summarize(data: dict[tuple[str, str], dict[str, Any]]) -> list[dict[str, Any]]:
    counties: dict[str, dict[str, Any]] = {}
    for (county, candidate), info in data.items():
        item = counties.setdefault(county, {"County": county, "County_Seat_City": info["seat"]})
        item[candidate + "_Votes"] = info["votes"]
    results: list[dict[str, Any]] = []
    for item in counties.values():
        n, d = item.get(CANDIDATES[0] + "_Votes", 0), item.get(CANDIDATES[1] + "_Votes", 0)
        total = n + d
        npct, dpct = (100 * n / total, 100 * d / total) if total else (0.0, 0.0)
        margin = round(npct - dpct, 2)
        item.update({"Gavin Newsom_Votes": n, "Brian Dahle_Votes": d, "Gavin Newsom_Pct": round(npct, 2),
                     "Brian Dahle_Pct": round(dpct, 2), "Total_Votes": total, "Newsom_Margin_Pct": margin,
                     "Abs_Margin_Pct": abs(margin), "Winner": "Gavin Newsom (D)" if n > d else "Brian Dahle (R)"})
        results.append(item)
    return sorted(results, key=lambda x: x["County"])


def export_csv(records: list[dict[str, Any]], path: Path) -> None:
    with path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)  # type: ignore[arg-type]
        writer.writeheader()
        writer.writerows({f: row.get(f, 0) for f in FIELDS} for row in records)


def show_table(records: list[dict[str, Any]], title: str) -> None:
    print(f"\n{title} — {len(records)} counties\n{'County':<18} {'Winner':<20} {'Newsom %':>9} {'Dahle %':>9} {'Votes':>12}")
    for r in records:
        print(f"{r['County']:<18} {r['Winner']:<20} {r['Gavin Newsom_Pct']:>8.2f}% {r['Brian Dahle_Pct']:>8.2f}% {r['Total_Votes']:>12,}")


def report(results: list[dict[str, Any]]) -> None:
    total = sum(r["Total_Votes"] for r in results)
    newsom, dahle = sum(r["Gavin Newsom_Votes"] for r in results), sum(r["Brian Dahle_Votes"] for r in results)
    n_won = sum(1 for r in results if r["Winner"] == "Gavin Newsom (D)")
    print(f"\n2022 CALIFORNIA GOVERNOR ELECTION\nCounties: {len(results)} | Two-candidate votes: {total:,}")
    if total:
        print(f"Gavin Newsom (D): {newsom:,} ({newsom / total:.1%}) — {n_won} counties")
        print(f"Brian Dahle (R) : {dahle:,} ({dahle / total:.1%}) — {len(results) - n_won} counties")
    show_table(sorted(results, key=lambda r: r["Total_Votes"], reverse=True)[:10], "TOP 10 COUNTIES BY VOTES")


def county_menu(results: list[dict[str, Any]]) -> None:
    filters = {"all": lambda r: True, "newsom": lambda r: r["Winner"] == "Gavin Newsom (D)",
               "dahle": lambda r: r["Winner"] == "Brian Dahle (R)", "close": lambda r: r["Abs_Margin_Pct"] < 10}
    print("\nFilter options: county name (e.g. Los Angeles), 'all', 'newsom' (Gavin Newsom wins), "
          "'dahle' (Brian Dahle wins), 'close' (<10% margin), or 'exit'")
    while True:
        query = input("Enter filter or county name: ").strip().lower()
        if query in ("", "exit"): break
        names = [name.strip() for name in query.split(",")]
        found = [r for r in results if filters.get(query, lambda x: any(n in x["County"].lower() for n in names))(r)]
        if found:
            show_table(found, "COUNTY SEARCH RESULTS")
            export_csv(found, OUTPUT_DIR / "filtered_counties.csv")
            print("Filtered results saved in Output/filtered_counties.csv.")
        else:
            print("No matching counties. Check the spelling and try again.")


def main() -> None:
    path = DATA_FILE_PATH if DATA_FILE_PATH.exists() else Path(input("Enter full CSV path: ").strip('"'))
    if not path.is_file():
        return print("Dataset not found. Check the CSV file path.")
    OUTPUT_DIR.mkdir(exist_ok=True)
    results = summarize(load_data(path))
    if not results:
        return print("No matching Gavin Newsom or Brian Dahle records were found.")
    report(results)
    export_csv(results, OUTPUT_DIR / "county_summary.csv")
    print("Full summary saved in Output/county_summary.csv.")
    county_menu(results)


if __name__ == "__main__":
    main()
