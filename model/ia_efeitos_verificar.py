"""Confere extremos e amostra sistemática com o isolador de raízes racionais."""
from fractions import Fraction as F
from pathlib import Path
import csv
import gzip
from ia_distribuicoes import solve

BASE = "quality_reports/2026-12-18_ia_efeitos"


def read(suffix):
    name = BASE+suffix
    opener = gzip.open if name.endswith(".gz") else open
    with opener(name, "rt", encoding="utf-8") as stream:
        yield from csv.DictReader(stream)


def main():
    if not __debug__:
        raise RuntimeError("Executar sem -O")
    scenarios = {r["id"]: r for r in read("_cenarios.csv")}
    def key(r):
        return r["id"], F(r["mu"]), F(r["d"])
    edges = {key(r) for r in read("_extremos.csv")}
    selected = {}
    for i, row in enumerate(read("_grade.csv.gz")):
        if i % 509 == 0 or key(row) in edges:
            selected[key(row)] = row
    assert edges <= selected.keys()
    for i, row in enumerate(read("_corte.csv")):
        if i % 51 == 0 or row["mu"] in ("0.5345","0.5348"):
            selected[key(row)] = row
    max_error = F(0)
    multiple = 0
    for (case, mu, d), row in selected.items():
        param = scenarios[case]
        b, h, c, e = (F(param[k]) for k in ("B","h","c","e"))
        for label, value in (("F",b),("O",b-d)):
            states = solve(value,h,c,mu,e,param["b"])
            assert len(states) == int(row["roots"+label]), (case,mu,d,label,states)
            if len(states)>1:
                multiple += 1
                continue
            for name,x in zip(("n","exig","q","a","A"),states[0]):
                error = abs(F(row[name+label])-x)
                assert error < F("1e-7"), (case,mu,d,name,error)
                max_error = max(max_error,error)
    Path(BASE+"_checagem.md").write_text(
        "# Verificação independente das raízes\n\n"
        f"Recalculados {len(selected)} pares, incluindo {len(edges)} combinações "
        "distintas dos extremos, amostra sistemática das grades e pontos anteriores. "
        f"Em {multiple} regimes com mais de uma raiz foi verificada a contagem. "
        "Contagens concordantes. Maior diferença absoluta nas variáveis de regimes "
        f"com uma raiz = {float(max_error):.4g}.\n",encoding="utf-8")


if __name__ == "__main__":
    main()
