import pathlib, duckdb, yaml

cfg = yaml.safe_load(open("config.yaml"))
con = duckdb.connect()
for name, file in cfg["files"].items():
    path = pathlib.Path(cfg["data_dir"]) / file
    rel = con.read_csv(str(path), all_varchar=True, header=True)
    key = rel.columns[0]
    rows, ids = con.execute(f"select count(*), count(distinct {key}) from rel").fetchone()
    print(name, "| rows:", rows, f"| distinct {key}:", ids)
    print("   columns:", rel.columns)
