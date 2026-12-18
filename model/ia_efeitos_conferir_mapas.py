"""Checagem das coordenadas críticas e de casos múltiplos dos mapas."""
from ia_efeitos_verificar import read, F, solve, Path, BASE


def main():
    if not __debug__:
        raise RuntimeError("Executar sem -O")
    design = {r["id"]: r for r in read("_desenho.csv")}
    def key(row):
        return row["id"], F(row["mu"])
    targets = {key(r) for r in read("_extremos_mapas.csv")}
    sample = {}
    for i,r in enumerate(read("_mapas.csv.gz")):
        if i % 811 == 0 or key(r) in targets:
            sample[key(r)] = r
    assert targets <= sample.keys()
    for r in read("_corte.csv"):
        if F(".529") <= F(r["mu"]) <= F(".544"):
            sample[key(r)] = r
    design["1"] = next(read("_cenarios.csv"))
    peak, multi = F(0), 0
    for (case,mu),row in sample.items():
        param = design[case]
        scores = []
        for label,discount in (("F",F(0)),("O",F(".03"))):
            states = solve(F(param["B"])-discount,F(".38"),F(".4"),mu,F(param["e"]),"1")
            assert len(states)==int(row["roots"+label]), (case,mu,label)
            if len(states)>1:
                multi += 1
                continue
            n,pi,q,a,A = states[0][:5]
            tasks = 16+(2-q)*(n-n*n/2)
            gross = tasks+F(".38")*(1-n*q)
            scores.append((n,pi,A,q,tasks,gross))
            for col,val in zip(("n","exig","A","q","tasks","gross"),scores[-1]):
                peak = max(peak,abs(val-F(row[col+label])))
        if len(scores)==2:
            f,o = scores
            for j,col in enumerate(("d_share","d_exig","d_align","d_cut","d_tasks","d_gross")):
                val = 100*(o[j]-f[j])/(f[j] if j>=4 else 1)
                peak = max(peak,abs(val-F(row[col])))
            if row["publish"]:
                assert (row["publish"]=="TRUE") == (f[2]-o[2]>F(".2"))
    assert peak<F("1e-6"), peak
    Path(BASE+"_checagem_mapas.md").write_text(
        f"# Verificação dos mapas\n\n{len(sample)} pares, incluindo {len(targets)} pontos "
        f"distintos de extremos e o trecho central da referência. {multi} regimes múltiplos. "
        f"Contagens de raízes concordantes. Erro máximo absoluto de níveis e variações {float(peak):.4g}.\n",
        encoding="utf-8")


if __name__ == "__main__":
    main()
