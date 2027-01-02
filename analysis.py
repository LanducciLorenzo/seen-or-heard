"""Seen or Heard?: analysis plan in code (draft, written before any data).

  python analysis.py data/*.csv     analyse the files downloaded from the page
  python analysis.py --simulate     run the same analysis on invented data
  python analysis.py --sample-size  how many people are needed

Measure: false memory = "yes" answers to typical words that were never there (lures)
         minus "yes" answers to typical words of groups that were not studied (base).
Main tests: false memory is lower after pictures than after written words (H1)
            and than after heard words (H2). Paired t-tests, two-sided, Holm's correction.
            H1 is the stricter one: both formats use the eyes, so only the picture differs.

Needs numpy, pandas, scipy and statsmodels.
Written by Lorenzo Landucci with the help of AI coding tools.
"""
import sys
import numpy as np
import pandas as pd
from scipy import stats
from statsmodels.stats.power import TTestPower

FORMATS = ["pictures", "written", "heard"]
ROLES = ["old", "lure", "base"]
STYLE = ["images1", "images2", "images3", "words1", "words2", "words3"]


def one_row_per_person(trials):
    """Share of "yes" answers for each format and kind of word, one row per person."""
    yes = trials.assign(yes=(trials["answer"] == "old").astype(float))
    rates = yes.pivot_table(index="participant", columns=["format", "role"], values="yes")
    rates = rates.reindex(columns=pd.MultiIndex.from_product([FORMATS, ROLES]))
    p = pd.DataFrame(index=rates.index)
    for f in FORMATS:
        for r in ROLES:
            p[f"{r}_{f}"] = rates[(f, r)]
        p[f"false_{f}"] = p[f"lure_{f}"] - p[f"base_{f}"]
        p[f"hits_{f}"] = p[f"old_{f}"] - p[f"base_{f}"]
    first = trials.groupby("participant").first()
    p = p.join(first[["preview", "times", "wrote_down", "sound_problem"]])
    # Above zero: describes themselves as thinking more in pictures than in words
    p["visual_style"] = first[STYLE[:3]].mean(axis=1) - first[STYLE[3:]].mean(axis=1)
    return p


def exclude(p):
    """Exclusions: short previews, second goes, notes taken, sound problems, a format missing."""
    reasons = {
        "short preview": p["preview"] == 1,
        "not the first time": p["times"] > 1,
        "wrote words down or got help": p["wrote_down"] == 1,
        "trouble hearing the words": p["sound_problem"] == 1,
        "a format is missing": p[[f"false_{f}" for f in FORMATS]].isna().any(axis=1),
    }
    out = pd.concat(reasons, axis=1)
    print(f"People: {len(p)}, kept: {(~out.any(axis=1)).sum()}, excluded: {out.any(axis=1).sum()}")
    for reason, n in out.sum().items():
        if n:
            print(f"  {reason}: {n}")       # one person can have more than one reason
    return p[~out.any(axis=1)]


def compare(p, a, b):
    """Paired t-test, because everybody does every format."""
    d = p[a] - p[b]
    test = stats.ttest_rel(p[a], p[b])
    low, high = test.confidence_interval(0.95)
    return {"difference": d.mean(), "low": low, "high": high, "dz": d.mean() / d.std(ddof=1), "p": test.pvalue}


def holm(ps):
    """Holm's correction for testing more than one main hypothesis."""
    order, out, worst = np.argsort(ps), np.empty(len(ps)), 0.0
    for rank, i in enumerate(order):
        worst = max(worst, min(1.0, ps[i] * (len(ps) - rank)))
        out[i] = worst
    return out


def line(name, r):
    return f"  {name:32s} {r['difference']:+.3f}  95% CI [{r['low']:+.3f}, {r['high']:+.3f}]  dz = {r['dz']:+.2f}"


def report(trials):
    p = exclude(one_row_per_person(trials))
    if len(p) < 3:
        sys.exit("At least three people are needed before anything can be compared.")
    print('\nShare of "yes" answers')
    print(pd.DataFrame({r: [p[f"{r}_{f}"].mean() for f in FORMATS] for r in ROLES + ["false"]},
                       index=FORMATS).round(3).to_string())

    main = [("H1 pictures - written", "false_pictures", "false_written"),
            ("H2 pictures - heard", "false_pictures", "false_heard")]
    res = [compare(p, a, b) for _, a, b in main]
    print("\nMain tests: false memory")
    for (name, _, _), r, adj in zip(main, res, holm([r["p"] for r in res])):
        r["p_holm"] = adj
        print(line(name, r) + f"  p = {r['p']:.4f}  Holm p = {adj:.4f}")

    print("\nSecondary, not corrected")
    print(line("false memory, written - heard", compare(p, "false_written", "false_heard")))
    print(line("true memory, pictures - written", compare(p, "hits_pictures", "hits_written")))
    print(line("true memory, pictures - heard", compare(p, "hits_pictures", "hits_heard")))

    benefit = p["false_written"] - p["false_pictures"]
    if p["visual_style"].nunique() > 1 and benefit.nunique() > 1:
        r = stats.pearsonr(p["visual_style"], benefit)
        print(f"\nExploratory: visual style and the benefit of pictures, r = {r.statistic:+.2f}, p = {r.pvalue:.3f}")
    return res


def simulate(n=144, lures=(0.30, 0.42, 0.50), seed=1):
    """Invented people. The sizes are guesses, used only to check that the code works."""
    rng = np.random.default_rng(seed)
    rates = {"old": (0.88, 0.76, 0.74), "lure": lures, "base": (0.10, 0.14, 0.15)}
    items = {"old": 16, "lure": 8, "base": 8}
    out = []
    for k in range(n):
        tendency = rng.normal(0, 0.6)       # some people say yes more often than others
        person = dict(participant=f"p{k}", preview=0, times=1, wrote_down=int(rng.random() < .03),
                      sound_problem=int(rng.random() < .03), **{s: int(rng.integers(1, 6)) for s in STYLE})
        for i, f in enumerate(FORMATS):
            for role in ROLES:
                q = rates[role][i]
                q = 1 / (1 + np.exp(-(np.log(q / (1 - q)) + tendency)))
                out += [{**person, "format": f, "role": role, "answer": "old" if yes else "new"}
                        for yes in rng.random(items[role]) < q]
    return pd.DataFrame(out)


def sample_size(dz=0.30, power=0.80):
    """Holm's strictest step tests one of the two hypotheses at 0.05 / 2."""
    n = int(np.ceil(TTestPower().solve_power(effect_size=dz, alpha=0.05 / 2, power=power)))
    print(f"To find dz = {dz:.2f} with {power:.0%} power at alpha = 0.025: {n} people.")
    print(f"Rounded up to fill the 36 counterbalancing versions equally: {int(np.ceil(n / 36)) * 36} people.")


if __name__ == "__main__":
    args = sys.argv[1:]
    if args == ["--simulate"]:
        report(simulate())
    elif args == ["--sample-size"]:
        sample_size()
    elif args:
        report(pd.concat([pd.read_csv(f, dtype={"participant": str}) for f in args], ignore_index=True))
    else:
        print(__doc__)
