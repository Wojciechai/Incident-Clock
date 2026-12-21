import csv
import sqlite3
import sys
from pathlib import Path


def report(path):
    db = sqlite3.connect(":memory:")
    db.execute("CREATE TABLE incidents(service TEXT, start INTEGER, finish INTEGER CHECK(finish>start AND start>=0))")
    with open(path, encoding="utf-8-sig", newline="") as stream:
        for row in csv.DictReader(stream):
            db.execute("INSERT INTO incidents VALUES(?,?,?)",
                       (row["service"], int(row["start"]), int(row["end"])))
    sql = Path(__file__).with_name("outages.sql").read_text(encoding="utf-8")
    rows = db.execute(sql).fetchall()
    db.close()
    return rows


if __name__ == "__main__":
    for service, count, minutes in report(sys.argv[1]):
        print(f"{service}: {count} outages, {minutes} min")
