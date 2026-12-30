"""Python 3.10+; thử dữ liệu cục bộ, không kết nối CSDL nhóm."""
import csv
import json
import logging
import sqlite3
import time
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent
URL = "https://datafiles.chinhphu.vn/cpp/files/vbpq/2020/11/34-2.pdf"
SCHEMA = """
PRAGMA foreign_keys=ON;
CREATE TABLE IF NOT EXISTS source(url TEXT PRIMARY KEY NOT NULL, year INTEGER NOT NULL);
CREATE TABLE IF NOT EXISTS sector(code TEXT PRIMARY KEY NOT NULL CHECK(length(code)=4));
CREATE TABLE IF NOT EXISTS job(title TEXT PRIMARY KEY NOT NULL, code TEXT NOT NULL REFERENCES sector,
 url TEXT NOT NULL REFERENCES source, page INTEGER NOT NULL CHECK(page>0));
CREATE TABLE IF NOT EXISTS skill(name TEXT PRIMARY KEY NOT NULL);
CREATE TABLE IF NOT EXISTS job_skill(title TEXT REFERENCES job, name TEXT REFERENCES skill,
 PRIMARY KEY(title,name)) WITHOUT ROWID;
CREATE TABLE IF NOT EXISTS trend(title TEXT REFERENCES job, year INTEGER, url TEXT REFERENCES source,
 growth_pct REAL NOT NULL CHECK(growth_pct>=-100), PRIMARY KEY(title,year,url)) WITHOUT ROWID;
CREATE TABLE IF NOT EXISTS profile(id INTEGER PRIMARY KEY, audience TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS session(id INTEGER PRIMARY KEY, profile_id INTEGER NOT NULL REFERENCES profile);
CREATE TABLE IF NOT EXISTS message(session_id INTEGER REFERENCES session, seq INTEGER CHECK(seq>0),
 role TEXT NOT NULL CHECK(role IN ('user','assistant')), body TEXT NOT NULL,
 PRIMARY KEY(session_id,seq)) WITHOUT ROWID;
CREATE INDEX IF NOT EXISTS by_sector ON job(code);
"""


def sync(db):
    with (ROOT / "nghe.csv").open(encoding="utf8", newline="") as f:
        rows = [[unicodedata.normalize("NFC", " ".join(v.split())) for v in r]
                for r in list(csv.reader(f))[1:]]
    if len({r[2] for r in rows}) != len(rows) or len(rows) < 15:
        raise ValueError("Trùng tên hoặc thiếu mẫu")
    with db:
        db.execute("INSERT OR IGNORE INTO source VALUES (?,2020)", (URL,))
        for code, page, title, skill in rows:
            if not (code.isdecimal() and title and skill and 93 <= int(page) <= 107):
                raise ValueError(title)
            db.execute("INSERT OR IGNORE INTO sector VALUES (?)", (code,))
            db.execute("""INSERT INTO job VALUES (?,?,?,?) ON CONFLICT(title)
                       DO UPDATE SET code=excluded.code,url=excluded.url,page=excluded.page""",
                       (title, code, URL, int(page)))
            db.execute("INSERT OR IGNORE INTO skill VALUES (?)", (skill,))
            db.execute("INSERT OR IGNORE INTO job_skill VALUES (?,?)", (title, skill))
        db.execute("REINDEX by_sector")
        if db.execute("PRAGMA foreign_key_check").fetchall():
            raise ValueError("Sai khóa ngoại")
    logging.info("source=%s upsert=%d index=by_sector status=ok", URL, len(rows))


def charts(db, code):
    growth = db.execute("""SELECT year, title, growth_pct, trend.url FROM trend
        JOIN job USING(title) WHERE code=? ORDER BY year,title""", (code,))
    skills = db.execute("""SELECT name,count(*) FROM job_skill JOIN job USING(title)
        WHERE code=? GROUP BY name ORDER BY name""", (code,))
    return {"code": code, "growth": growth.fetchall(), "skills": skills.fetchall()}


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(message)s")
    db = sqlite3.connect(":memory:")
    db.executescript(SCHEMA)
    sync(db)
    sync(db)
    assert db.execute("SELECT count(*) FROM job").fetchone()[0] == 20
    for sql in ["INSERT INTO job_skill VALUES ('?','?')",
                "INSERT INTO job SELECT * FROM job LIMIT 1",
                "INSERT INTO message VALUES (1,1,'user','test')"]:
        try:
            db.execute(sql)
        except sqlite3.IntegrityError:
            db.rollback()
        else:
            raise AssertionError(sql)
    backup = sqlite3.connect(":memory:")
    db.backup(backup)
    assert list(db.iterdump()) == list(backup.iterdump())
    start = time.perf_counter()
    for _ in range(1000):
        payload = charts(backup, "2512")
    print(json.dumps(payload, ensure_ascii=False))
    print("1000 filters (ms):", round(1000*(time.perf_counter()-start), 2))
    print("CSV bytes:", (ROOT/"nghe.csv").stat().st_size, "DB bytes:", len(db.serialize()))
