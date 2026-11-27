# -*- coding: utf-8 -*-
"""
Build rankings, sensitivity analyses, CSV supplements and LaTeX tables from the
scored candidate pools (data_control.py, data_robotics.py).

Usage:  python build_rankings.py  (run from the supplementary/ folder)
Outputs: ../tables/*.tex, ./scores_*.csv, ./rank_stats.json
"""
import csv
import json
import os
import re
import sys

import numpy as np
from scipy.stats import kendalltau, spearmanr

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from data_control import C  # noqa: E402
from data_robotics import R  # noqa: E402

TAB = os.path.join(HERE, "..", "tables")
os.makedirs(TAB, exist_ok=True)

CRIT = ["I", "F", "S", "T", "E", "R"]
W_BASE = np.array([0.35, 0.20, 0.15, 0.10, 0.10, 0.10])
SCHEMES = {
    "Baseline (impact-first)": W_BASE,
    "Equal weights": np.ones(6) / 6,
    "Impact-heavy (I = 50%)": np.r_[0.50, 0.50 * W_BASE[1:] / W_BASE[1:].sum()],
    "Citation-heavy (S = 35%)": np.array([0.20, 0.15, 0.35, 0.10, 0.10, 0.10]),
    "No peer recognition (R = 0)": np.r_[W_BASE[:5] / W_BASE[:5].sum(), 0.0],
}
TOPN = 100
N_MC = 20000
RNG = np.random.default_rng(20261127)


def composite(rec, w=W_BASE):
    return 100.0 * float(np.dot(w, [rec[c] for c in CRIT])) / 10.0


PTOP = {}  # name -> probability of top-100 membership under impact-first re-weighting


def rank_pool(pool, w=W_BASE):
    """Return list of records sorted by composite with documented tie-breakers:
    I, then F, then S, then T, then robustness (P_100), then name."""
    return sorted(pool, key=lambda r_: (-round(composite(r_, w), 6), -r_["I"], -r_["F"],
                                        -r_["S"], -r_["T"],
                                        -PTOP.get((r_["field"], r_["name"]), 0.0),
                                        r_["name"]))


def monte_carlo(pool):
    """Dirichlet weights centred on the baseline, conditioned on impact carrying the
    single largest weight (the study's design constraint)."""
    alpha = 30.0 * W_BASE
    X = np.array([[r_[c] for c in CRIT] for r_ in pool], dtype=float)
    names = [r_["name"] for r_ in pool]
    ranks, kept = [], 0
    while kept < N_MC:
        w = RNG.dirichlet(alpha, size=4096)
        w = w[np.argmax(w, axis=1) == 0][: N_MC - kept]
        if len(w) == 0:
            continue
        sc = X @ w.T + 1e-6 * X[:, [0]] + 1e-8 * X[:, [1]]
        order = np.argsort(-sc, axis=0, kind="stable")
        rk = np.empty_like(order)
        for j in range(order.shape[1]):
            rk[order[:, j], j] = np.arange(1, len(names) + 1)
        ranks.append(rk)
        kept += w.shape[0]
    ranks = np.concatenate(ranks, axis=1)
    out = {}
    for i, n in enumerate(names):
        rr = ranks[i]
        out[n] = dict(median=float(np.median(rr)), p05=float(np.percentile(rr, 5)),
                      p95=float(np.percentile(rr, 95)),
                      p_top100=float(np.mean(rr <= TOPN)), p_top10=float(np.mean(rr <= 10)))
    return out, int(ranks.shape[1])


MC = {}
for _field, _pool in (("control", C), ("robotics", R)):
    MC[_field], _n = monte_carlo(_pool)
    MC[_field + "_n"] = _n
    _fname = "Control" if _field == "control" else "Robotics"
    for _n2, _v in MC[_field].items():
        PTOP[(_fname, _n2)] = _v["p_top100"]


def strip_tex(s):
    s = re.sub(r"\\citep\{[^}]*\}", "", s)
    s = re.sub(r"\\emph\{([^}]*)\}", r"\1", s)
    rep = {"\\'a": "á", "\\'e": "é", "\\'i": "í", "\\'o": "ó", "\\'u": "ú", "\\'c": "ć",
           '\\"o': "ö", '\\"u': "ü", '\\"a': "ä", "\\AA ": "Å", "\\AA": "Å", "\\c{s}": "ş",
           "\\c{c}": "ç", "{\\i}": "ı", "\\v{c}": "č", "\\~a": "ã", "\\`e": "è",
           "\\'{\\i}": "í", "\\&": "&", "$\\mu$": "μ", "$\\mathcal{H}_\\infty$": "H∞",
           "$\\mathcal{H}_2/\\mathcal{H}_\\infty$": "H2/H∞", "$z$": "z", "$L_2$": "L2",
           "--": "–", "``": "\"", "''": "\""}
    for k, v in rep.items():
        s = s.replace(k, v)
    s = s.replace("\\", "")
    return re.sub(r"\s+", " ", s).strip(" ;")


def status_cell(rec):
    if rec["status"] == "D":
        return "\\textdagger"
    if rec["status"] == "U":
        return "?"
    return "\\ddag" if rec["flag"] else ""


# ---------------------------------------------------------------------------
stats = {}
ranked = {}
for field, pool in (("control", C), ("robotics", R)):
    names = [p["name"] for p in pool]
    assert len(names) == len(set(names)), f"duplicate names in {field}"
    lst = rank_pool(pool)
    for i, rec in enumerate(lst):
        rec["rank"] = i + 1
        rec["score"] = composite(rec)
    ranked[field] = lst
    top = lst[:TOPN]
    bad = [r_["name"] for r_ in top if r_["status"] == "U"]
    assert not bad, f"unverified life status inside top {TOPN}: {bad}"

    st = dict(n_pool=len(pool), cutoff=top[-1]["score"],
              n_dead=sum(r_["status"] == "D" for r_ in top),
              n_flag=sum(r_["status"] == "L" and r_["flag"] == "\u2021" for r_ in top),
              n_women=sum(r_["gender"] == "F" for r_ in top),
              regions={}, eras={}, natures={})
    st["n_living"] = TOPN - st["n_dead"]
    for r_ in top:
        st["regions"][r_["region"]] = st["regions"].get(r_["region"], 0) + 1
        st["eras"][r_["era"]] = st["eras"].get(r_["era"], 0) + 1
        for code in r_["nature"].split("/"):
            st["natures"][code] = st["natures"].get(code, 0) + 1
    st["median_score"] = float(np.median([r_["score"] for r_ in top]))
    st["max_score"] = top[0]["score"]
    stats[field] = st

# cross-listing: same person (by display name) in both top-100 lists
top_c = {r_["name"]: r_ for r_ in ranked["control"][:TOPN]}
top_r = {r_["name"]: r_ for r_ in ranked["robotics"][:TOPN]}
cross = sorted(set(top_c) & set(top_r), key=lambda n: top_c[n]["rank"])
stats["cross"] = [dict(name=n, rank_c=top_c[n]["rank"], rank_r=top_r[n]["rank"],
                       score_c=top_c[n]["score"], score_r=top_r[n]["score"]) for n in cross]
stats["n_cross"] = len(cross)
stats["n_unique"] = 2 * TOPN - len(cross)
# bridge candidates scored in both fields but not cross-listed
both_scored = set(p["name"] for p in C) & set(p["name"] for p in R)
stats["bridge_not_cross"] = sorted(both_scored - set(cross))

# ---------------------------------------------------------------------------
# Sensitivity: alternative weightings
sens = {}
for field, pool in (("control", C), ("robotics", R)):
    base = rank_pool(pool)
    base_rank = {r_["name"]: i + 1 for i, r_ in enumerate(base)}
    base_top = set(r_["name"] for r_ in base[:TOPN])
    base_top10 = set(r_["name"] for r_ in base[:10])
    rows = []
    for sname, w in SCHEMES.items():
        alt = rank_pool(pool, w)
        alt_rank = {r_["name"]: i + 1 for i, r_ in enumerate(alt)}
        x = [base_rank[n] for n in base_rank]
        y = [alt_rank[n] for n in base_rank]
        rho = spearmanr(x, y)[0]
        tau = kendalltau(x, y)[0]
        alt_top = set(r_["name"] for r_ in alt[:TOPN])
        alt_top10 = set(r_["name"] for r_ in alt[:10])
        entering = sorted(alt_top - base_top, key=lambda n: alt_rank[n])
        leaving = sorted(base_top - alt_top, key=lambda n: base_rank[n])
        # max absolute rank shift within the baseline top 100
        shift = max(abs(alt_rank[n] - base_rank[n]) for n in base_top)
        med_shift = float(np.median([abs(alt_rank[n] - base_rank[n]) for n in base_top]))
        rows.append(dict(scheme=sname, w=[round(float(v), 4) for v in w], rho=float(rho),
                         tau=float(tau), top100_overlap=len(alt_top & base_top),
                         top10_overlap=len(alt_top10 & base_top10), entering=entering,
                         leaving=leaving, max_shift=int(shift), median_shift=med_shift))
    sens[field] = rows

    mc = MC[field]
    names = [r_["name"] for r_ in pool]
    stats[field]["mc"] = mc
    stats[field]["mc_n"] = MC[field + "_n"]
    base_top_names = [r_["name"] for r_ in base[:TOPN]]
    stats[field]["mc_secure"] = int(sum(mc[n]["p_top100"] >= 0.95 for n in base_top_names))
    stats[field]["mc_marginal"] = sorted(
        [n for n in names if 0.05 < mc[n]["p_top100"] < 0.95],
        key=lambda n: -mc[n]["p_top100"])
    top10_names = [r_["name"] for r_ in base[:10]]
    stats[field]["mc_top10_stable"] = int(sum(mc[n]["p_top10"] >= 0.5 for n in top10_names))
stats["sens"] = sens

# ---------------------------------------------------------------------------
# Award concordance (convergent validity).  Recipients verified from IEEE award
# rosters (accessed Nov 2026); industry/government recipients excluded as ineligible.
IEEE_CSA = ["Howard H. Rosenbrock", "Arthur E. Bryson Jr.", "George Zames", "Charles A. Desoer",
            "W. Murray Wonham", "Dante C. Youla", "Yu-Chi Ho", "Karl Johan \\AA str\\\"om",
            "Roger W. Brockett", "Harold J. Kushner", "Moshe Zakai", "Elmer G. Gilbert",
            "Petar V. Kokotovi\\'c", "Vladimir A. Yakubovich", "Brian D. O. Anderson",
            "Jan C. Willems", "A. Stephen Morse", "Sanjoy K. Mitter", "Keith Glover",
            "Pravin Varaiya", "Nikolai N. Krasovskii", "John C. Doyle", "Manfred Morari",
            "P. R. Kumar", "Lennart Ljung", "Mathukumalli Vidyasagar", "David Q. Mayne",
            "Graham C. Goodwin", "Eduardo D. Sontag", "Alberto Isidori", "Stephen P. Boyd",
            "Tamer Ba\\c{s}ar", "Bruce A. Francis", "Arthur J. Krener", "Richard M. Murray",
            "John N. Tsitsiklis", "Pramod P. Khargonekar", "Anders Lindquist", "Hidenori Kimura",
            "Dimitri P. Bertsekas", "Naomi Ehrich Leonard", "Alain Bensoussan",
            "Malcolm C. Smith", "Miroslav Krsti\\'c", "Arjan van der Schaft"]
IEEE_RAA = ["George A. Bekey", "Gerd Hirzinger", "Toshio Fukuda", "Hirochika Inoue",
            "Bernard Roth", "Ruzena Bajcsy", "Shigeo Hirose", "Rodney A. Brooks",
            "Raffaello D'Andrea", "Oussama Khatib", "Matthew T. Mason", "Zexiang Li",
            "Vijay Kumar", "Tom\\'as Lozano-P\\'erez", "Jean-Claude Latombe", "Wolfram Burgard",
            "Daniela Rus", "Paolo Dario", "Marc H. Raibert", "Roland Siegwart"]
RAS_PIONEER = ["Shigeo Hirose", "Bernard Roth", "Richard P. Paul", "George A. Bekey",
               "Toshio Fukuda", "Gerd Hirzinger", "Hirochika Inoue", "Suguru Arimoto",
               "Stephen C. Jacobsen", "Takeo Kanade", "Russell H. Taylor", "Matthew T. Mason",
               "Ruzena Bajcsy", "Oussama Khatib", "Tom\\'as Lozano-P\\'erez", "Mark W. Spong",
               "Jean-Claude Latombe", "Raja Chatila", "Daniel E. Whitney",
               "Daniel E. Koditschek", "Paolo Dario", "Vijay Kumar", "Daniela Rus",
               "Bradley J. Nelson", "Roland Siegwart", "Dieter Fox", "Lydia E. Kavraki",
               "Neville Hogan", "Yoshihiko Nakamura", "Marc H. Raibert", "J. Kenneth Salisbury",
               "Tsuneo Yoshikawa", "H. Harry Asada", "Mark R. Cutkosky", "Bruno Siciliano",
               "Antonio Bicchi", "Wolfram Burgard", "John J. Leonard"]
conc = {}
for label, lst, field in (("IEEE Control Systems Award (1982--2027)", IEEE_CSA, "control"),
                          ("IEEE Robotics and Automation Award (2004--2026)", IEEE_RAA, "robotics"),
                          ("IEEE RAS Pioneer Award (1999--2026)", RAS_PIONEER, "robotics")):
    pool_names = {r_["name"]: r_ for r_ in ranked[field]}
    missing = [n for n in lst if n not in pool_names]
    assert not missing, f"award names not in pool: {missing}"
    top = set(r_["name"] for r_ in ranked[field][:TOPN])
    inside = [n for n in lst if n in top]
    outside = sorted([n for n in lst if n not in top], key=lambda n: pool_names[n]["rank"])
    # recall when peer recognition is removed from the score (no circularity)
    alt_nor = rank_pool(C if field == "control" else R, SCHEMES["No peer recognition (R = 0)"])
    top_nor = set(r_["name"] for r_ in alt_nor[:TOPN])
    conc[label] = dict(n=len(lst), inside=len(inside), outside=outside,
                       outside_ranks=[pool_names[n]["rank"] for n in outside],
                       inside_nor=sum(n in top_nor for n in lst))
stats["concordance"] = conc

with open(os.path.join(HERE, "rank_stats.json"), "w", encoding="utf-8") as fh:
    json.dump(stats, fh, indent=1, ensure_ascii=False, default=str)

# ---------------------------------------------------------------------------
# CSV supplements (full scored pools)
for field in ("control", "robotics"):
    with open(os.path.join(HERE, f"scores_{field}.csv"), "w", newline="", encoding="utf-8") as fh:
        wr = csv.writer(fh)
        wr.writerow(["rank", "name", "status", "life", "status_inferred", "institutions",
                     "signature_contribution", "nature", "impact_on_humanity", "region",
                     "gender", "era", *CRIT, "composite", "mc_median_rank", "mc_p05", "mc_p95",
                     "p_top100", "note"])
        for r_ in ranked[field]:
            m = stats[field]["mc"][r_["name"]]
            wr.writerow([r_["rank"], strip_tex(r_["name"]),
                         {"D": "deceased", "L": "living", "U": "not verified"}[r_["status"]],
                         r_["life"], "yes" if r_["flag"] else "", strip_tex(r_["inst"]),
                         strip_tex(r_["contrib"]), r_["nature"], strip_tex(r_["impact"]),
                         r_["region"], r_["gender"], f"{r_['era']}s", *[r_[c] for c in CRIT],
                         f"{r_['score']:.1f}", f"{m['median']:.0f}", f"{m['p05']:.0f}",
                         f"{m['p95']:.0f}", f"{m['p_top100']:.2f}", r_["note"]])

# ---------------------------------------------------------------------------
# Long-list names screened out before full scoring (transparency supplement)
SCREENED = [
    # (field, name, reason)
    ("Control", "James Clerk Maxwell; Edward J. Routh; Adolf Hurwitz; Ivan A. Vyshnegradsky; Aleksandr M. Lyapunov; Nicolas Minorsky", "precursor: principal contribution before 1926"),
    ("Control", "Harry Nyquist; Harold S. Black", "industrial career (Bell Labs): context, not ranked"),
    ("Control", "John G. Ziegler; Nathaniel B. Nichols; Walter R. Evans", "industrial career: context, not ranked"),
    ("Control", "Stanley F. Schmidt", "government laboratory (NASA Ames): context, not ranked"),
    ("Control", "Jacques Richalet; Charles R. Cutler", "industrial originators of MPC: context, not ranked"),
    ("Control", "Bradford W. Parkinson", "principal contribution is satellite-navigation system architecture (adjacent field)"),
    ("Control", "Richard S. Sutton; Andrew G. Barto", "field fit: artificial intelligence (reinforcement learning)"),
    ("Control", "Paul J. Werbos", "government agency career"),
    ("Control", "Ronald A. Howard", "field fit: decision analysis and operations research"),
    ("Control", "Boris T. Polyak; Arkadi Nemirovski; Yurii Nesterov", "field fit: optimisation"),
    ("Control", "Frank P. Kelly; Steven H. Low; Van Jacobson", "field fit: networking (congestion control)"),
    ("Control", "Munther A. Dahleh; Alexandre Megretski; Laurent El Ghaoui; Michel Gevers; Torsten S\u00f6derstr\u00f6m; Petre Stoica; Bart De Moor; Michel Verhaegen; Huibert Kwakernaak; Alessandro Astolfi; Laurent Praly; Riccardo Marino; Panos J. Antsaklis; Dragoslav D. \u0160iljak; Leonid Fridman; Han-Fu Chen; Daizhan Cheng; Christos G. Cassandras; St\u00e9phane Lafortune; Eduardo F. Camacho; Lorenz T. Biegler; Babatunde A. Ogunnaike; W. Harmon Ray; Dale E. Seborg; Thomas F. Edgar; Lino Guzzella; Roman Hovorka; Boris P. Kovatchev; Iven Mareels; Hebertt Sira-Ram\u00edrez; Rogelio Lozano; Katsuhiko Ogata; Benjamin C. Kuo; Richard C. Dorf; John G. Truxal; John Zaborszky; Elijah Polak; Mark A. Aizerman; Anatolii I. Lur'e; Aleksandr M. Letov; Aleksandr A. Feldbaum; Ruslan L. Stratonovich", "not short-listed in the preliminary screen (authors' judgement); candidates for future re-scoring"),
    ("Robotics", "George C. Devol; Joseph F. Engelberger; Seiuemon Inaba; Frank Wang", "industrial career: context, not ranked"),
    ("Robotics", "Victor Scheinman", "no university professorship found (Stanford staff; industry)"),
    ("Robotics", "John J. Craig", "no sustained university professorship found"),
    ("Robotics", "Antal K. Bejczy; Paul G. Backes; Eric T. Baumgartner; Larry H. Matthies", "government laboratory (JPL)"),
    ("Robotics", "Charles A. Rosen; Hiroaki Kitano", "industrial research career"),
    ("Robotics", "Nils J. Nilsson; Marvin Minsky; John McCarthy; Raj Reddy", "field fit: artificial intelligence (Reddy founded the CMU Robotics Institute)"),
    ("Robotics", "Georges Giralt; Jean-Paul Laumond; Shuuji Kajita", "research-institute career without a sustained professorship"),
    ("Robotics", "Henrik I. Christensen; Gaurav S. Sukhatme; Lynne E. Parker; Josh Bongard; Mark Yim; R\u00fcdiger Dillmann; Giorgio Metta; Kazuhiro Kosuge; Minoru Asada; Jessica K. Hodgins; Peter K. Allen; Gregory D. Hager; Kostas Daniilidis; Pierre E. Dupont; Andy Ruina; Robert B. McGhee; J. Y. S. Luh; Tzyh-Jong Tarn; Aristides A. G. Requicha; Yoky Matsuoka; Masayuki Inaba; Kyu-Jin Cho; Oliver Brock; Cyrill Stachniss; Paolo Fiorini; Gregory S. Chirikjian; Anca D. Dragan; Dorsa Sadigh; Marc Toussaint", "not short-listed in the preliminary screen (authors' judgement); candidates for future re-scoring"),
]
with open(os.path.join(HERE, "screened_longlist.csv"), "w", newline="", encoding="utf-8") as fh:
    wr = csv.writer(fh)
    wr.writerow(["field", "name", "reason"])
    for f_, names_, why in SCREENED:
        for nm_ in names_.split("; "):
            wr.writerow([f_, nm_.encode().decode("unicode_escape").encode("latin-1").decode("utf-8") if "\\u" in nm_ else nm_, why])
stats["n_screened"] = {f_: sum(len(n_.split("; ")) for ff, n_, _ in SCREENED if ff == f_)
                       for f_ in ("Control", "Robotics")}

# ---------------------------------------------------------------------------
# LaTeX: ranked top-100 longtables (landscape)
HEAD = r"""\begin{landscape}
\setlength{\LTcapwidth}{\linewidth}
\scriptsize
\setlength{\tabcolsep}{2.6pt}
\renewcommand{\arraystretch}{1.04}
\begin{longtable}{@{}r >{\raggedright\arraybackslash}p{3.15cm} >{\raggedright\arraybackslash}p{3.2cm} >{\raggedright\arraybackslash}p{6.6cm} >{\raggedright\arraybackslash}p{1.4cm} >{\raggedright\arraybackslash}p{4.6cm} cccccc r@{}}
\caption{%CAPTION%}\label{%LABEL%}\\
\toprule
\# & Scholar & Key institution(s) & Signature contribution(s) & Nature & Impact on humanity & I & F & S & T & E & R & Score\\
\midrule
\endfirsthead
\multicolumn{13}{@{}l}{\textit{Table \thetable\ (continued)}}\\
\toprule
\# & Scholar & Key institution(s) & Signature contribution(s) & Nature & Impact on humanity & I & F & S & T & E & R & Score\\
\midrule
\endhead
\midrule
\multicolumn{13}{r@{}}{\textit{continued on next page}}\\
\endfoot
\bottomrule
\multicolumn{13}{@{}p{23.85cm}@{}}{%FOOT%}\\
\endlastfoot
"""
FOOT = (r"\textdagger\ deceased (life span under the name); \ddag\ living status inferred from the "
        r"absence of any death report as of 27~November~2026 (scholar born in or before 1945, or "
        r"birth year unverified); [X] cross-listed in both top-100 lists. Nature: Th theory, Al "
        r"algorithm, Hw hardware/systems, Sw software, Ed education. Criteria (0--10): I impact on "
        r"humanity (weight 35\%), F field creation (20\%), S scholarly influence (15\%), T technology "
        r"transfer (10\%), E education and community (10\%), R peer recognition (10\%). "
        r"Score $=3.5I+2F+1.5S+T+E+R$. Ties are broken by I, then F, then S, then T, then the robustness probability $P_{100}$ (Section~\ref{sec:sensitivity}).")


def name_cell(rec, cross_names):
    nm = rec["name"]
    mark = status_cell(rec)
    s_ = f"\\textbf{{{nm}}}{mark}"
    if rec["name"] in cross_names:
        s_ += " [X]"
    if rec["status"] == "D" and rec["life"]:
        s_ += f"\\newline{{\\tiny {rec['life']}}}"
    return s_


for field, cap, lab in (
        ("control", "The top 100 scholars in control systems (1926--2026), ranked by the impact-first composite score.", "tab:control100"),
        ("robotics", "The top 100 scholars in robotics (1926--2026), ranked by the impact-first composite score.", "tab:robotics100")):
    lines = [HEAD.replace("%CAPTION%", cap).replace("%LABEL%", lab).replace("%FOOT%", FOOT)]
    for r_ in ranked[field][:TOPN]:
        row = [str(r_["rank"]), name_cell(r_, cross), r_["inst"], r_["contrib"], r_["nature"],
               r_["impact"], *[str(r_[c]) for c in CRIT], f"{r_['score']:.1f}"]
        lines.append(" & ".join(row) + r"\\")
    lines.append(r"\end{longtable}")
    lines.append(r"\end{landscape}")
    with open(os.path.join(TAB, f"{field}_top100.tex"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")

# Honourable mentions: ranks 101-120 in each field
hm_lines = [r"""\begin{table*}[!t]
\centering
\caption{Honourable mentions: candidates ranked 101--120 in each field under the baseline weights, with the probability of entering the top 100 under random impact-first re-weighting ($P_{100}$, Section~\ref{sec:sensitivity}).}
\label{tab:hm}
\scriptsize
\setlength{\tabcolsep}{3pt}
\begin{tabular}{@{}r >{\raggedright\arraybackslash}p{2.9cm} >{\raggedright\arraybackslash}p{3.5cm} r r @{\hspace{10pt}} r >{\raggedright\arraybackslash}p{2.9cm} >{\raggedright\arraybackslash}p{3.5cm} r r@{}}
\toprule
\multicolumn{5}{c}{Control systems} & \multicolumn{5}{c}{Robotics}\\
\cmidrule(r){1-5}\cmidrule(l){6-10}
\# & Scholar & Principal contribution & Score & $P_{100}$ & \# & Scholar & Principal contribution & Score & $P_{100}$\\
\midrule"""]
hc = ranked["control"][TOPN:TOPN + 20]
hr = ranked["robotics"][TOPN:TOPN + 20]


def short_contrib(rec):
    s_ = re.sub(r"\s*\\citep\{[^}]*\}", "", rec["contrib"])
    return s_.split(";")[0]


for a, b in zip(hc, hr):
    pa = stats["control"]["mc"][a["name"]]["p_top100"]
    pb = stats["robotics"]["mc"][b["name"]]["p_top100"]
    hm_lines.append(" & ".join([str(a["rank"]), a["name"], short_contrib(a), f"{a['score']:.1f}",
                                f"{pa:.2f}", str(b["rank"]), b["name"], short_contrib(b),
                                f"{b['score']:.1f}", f"{pb:.2f}"]) + r"\\")
hm_lines.append(r"""\bottomrule
\end{tabular}
\end{table*}""")
with open(os.path.join(TAB, "honourable_mentions.tex"), "w", encoding="utf-8") as fh:
    fh.write("\n".join(hm_lines) + "\n")

# Sensitivity table
sl = [r"""\begin{table*}[!t]
\centering
\caption{Rank stability under alternative weighting schemes. $\rho$: Spearman and $\tau$: Kendall rank correlation with the baseline ranking over the full scored pool; overlap: number of baseline top-100 (top-10) scholars retained; $|\Delta r|$: median and maximum rank shift of baseline top-100 scholars.}
\label{tab:sensitivity}
\footnotesize
\setlength{\tabcolsep}{4pt}
\begin{tabular}{@{}l l cccccc cc c c@{}}
\toprule
Field & Scheme & $w_I$ & $w_F$ & $w_S$ & $w_T$ & $w_E$ & $w_R$ & $\rho$ & $\tau$ & Top-100 / Top-10 & $|\Delta r|$ med./max\\
\midrule"""]
for field in ("control", "robotics"):
    for i, row in enumerate(sens[field]):
        fl = field.capitalize() if i == 0 else ""
        w = row["w"]
        sl.append(" & ".join([fl, row["scheme"].replace("%", "\\%"), *[f"{v:.2f}" for v in w],
                              f"{row['rho']:.3f}", f"{row['tau']:.3f}",
                              f"{row['top100_overlap']} / {row['top10_overlap']}",
                              f"{row['median_shift']:.0f} / {row['max_shift']}"]) + r"\\")
    if field == "control":
        sl.append(r"\midrule")
sl.append(r"""\bottomrule
\end{tabular}
\end{table*}""")
with open(os.path.join(TAB, "sensitivity.tex"), "w", encoding="utf-8") as fh:
    fh.write("\n".join(sl) + "\n")

# Bridge-scholar table (cross-listed in both top-100 lists)
BRIDGE_NOTE = {
    "Jean-Jacques E. Slotine": "Sliding and adaptive control proved on manipulators; contraction analysis",
    "Jessy W. Grizzle": "Hybrid zero dynamics: nonlinear control theory realised in bipedal robots",
    "Roger W. Brockett": "Geometric control; necessary condition for smooth stabilisation of nonholonomic robots",
    "Suguru Arimoto": "Passivity-based PD control and iterative learning, born in robot arms",
    "Naomi Ehrich Leonard": "Collective-motion control theory deployed on underwater glider fleets",
    "Aaron D. Ames": "Control barrier functions and hybrid zero dynamics on legged robots and exoskeletons",
    "Mark W. Spong": "Elastic-joint and passivity-based robot control; delay-robust teleoperation",
    "Russ Tedrake": "Optimisation-based control and verification for underactuated robots; Drake",
    "Raffaello D'Andrea": "Distributed control theory turned into warehouse robot fleets",
    "Emilio Frazzoli": "Maneuver automata and asymptotically optimal sampling-based planning",
}
bl = [r"""\begin{table*}[!t]
\centering
\caption{The bridge scholars: individuals who qualify independently for both top-100 lists. Each field's score uses only the work relevant to that field (Section~\ref{sec:scope}).}
\label{tab:bridge}
\footnotesize
\begin{tabular}{@{}l cc cc p{9.2cm}@{}}
\toprule
& \multicolumn{2}{c}{Control} & \multicolumn{2}{c}{Robotics} & \\
\cmidrule(lr){2-3}\cmidrule(lr){4-5}
Scholar & Rank & Score & Rank & Score & Bridging contribution\\
\midrule"""]
for c_ in sorted(stats["cross"], key=lambda d: d["rank_c"] + d["rank_r"]):
    rec = top_c[c_["name"]]
    mark = "\\textdagger" if rec["status"] == "D" else ""
    bl.append(f"{c_['name']}{mark} & {c_['rank_c']} & {c_['score_c']:.1f} & {c_['rank_r']} & {c_['score_r']:.1f} & "
              f"{BRIDGE_NOTE.get(strip_tex(c_['name']), '')}\\\\")
bl.append(r"""\bottomrule
\end{tabular}
\end{table*}""")
with open(os.path.join(TAB, "bridge.tex"), "w", encoding="utf-8") as fh:
    fh.write("\n".join(bl) + "\n")

# Award concordance table
al = [r"""\begin{table*}[!t]
\centering
\caption{Concordance with three peer-selected award rosters (eligible academic recipients only; industrial and government-laboratory recipients excluded). Recall is the share of recipients that the impact-first ranking places in its top 100; the column $w_R=0$ counts the recipients in the top 100 when peer recognition is removed from the score.}
\label{tab:awards}
\footnotesize
\begin{tabular}{@{}>{\raggedright\arraybackslash}p{4.6cm} c c c c >{\raggedright\arraybackslash}p{6.3cm}@{}}
\toprule
Award (years) & Eligible & In top 100 & Recall & $w_R=0$ & Recipients outside the top 100 (baseline rank)\\
\midrule"""]
for label_, d in conc.items():
    pairs = ", ".join(f"{n} ({r_})" for n, r_ in zip(d["outside"], d["outside_ranks"])) or "--"
    al.append(f"{label_} & {d['n']} & {d['inside']} & {100.0 * d['inside'] / d['n']:.0f}\\% & {d['inside_nor']} & {pairs}\\\\")
al.append(r"""\bottomrule
\end{tabular}
\end{table*}""")
with open(os.path.join(TAB, "awards.tex"), "w", encoding="utf-8") as fh:
    fh.write("\n".join(al) + "\n")

# Numbers as LaTeX macros (so the text always matches the data)
def num_word(n):
    return str(n)


mac = []
def m(name, val):
    mac.append(f"\\newcommand{{\\{name}}}{{{val}}}")


for field, pre in (("control", "C"), ("robotics", "R")):
    st = stats[field]
    m(f"N{pre}pool", st["n_pool"])
    m(f"N{pre}dead", st["n_dead"])
    m(f"N{pre}living", st["n_living"])
    m(f"N{pre}flag", st["n_flag"])
    m(f"N{pre}women", st["n_women"])
    m(f"{pre}cutoff", f"{st['cutoff']:.1f}")
    m(f"{pre}median", f"{st['median_score']:.1f}")
    m(f"{pre}max", f"{st['max_score']:.1f}")
    m(f"N{pre}mcsecure", st["mc_secure"])
    m(f"N{pre}mcmarginal", len(st["mc_marginal"]))
    m(f"N{pre}topten", st["mc_top10_stable"])
    m(f"N{pre}mc", f"{st['mc_n']:,}".replace(",", "{,}"))
    for reg in ("NA", "EU", "AS", "OC", "ME", "LA"):
        m(f"N{pre}reg{reg}", st["regions"].get(reg, 0))
    # probability band of the five candidates on either side of the cut-off (ranks 96-105)
    _band = [st["mc"][r_["name"]]["p_top100"] for r_ in ranked[field][TOPN - 5:TOPN + 5]]
    m(f"{pre}bandLo", f"{min(_band):.2f}")
    m(f"{pre}bandHi", f"{max(_band):.2f}")
    for row in sens[field]:
        key = {"Baseline (impact-first)": "Base", "Equal weights": "Eq",
               "Impact-heavy (I = 50%)": "Imp", "Citation-heavy (S = 35%)": "Cit",
               "No peer recognition (R = 0)": "NoR"}[row["scheme"]]
        m(f"{pre}rho{key}", f"{row['rho']:.2f}")
        m(f"{pre}tau{key}", f"{row['tau']:.2f}")
        m(f"{pre}ovl{key}", row["top100_overlap"])
        m(f"{pre}ovlten{key}", row["top10_overlap"])
m("Ncross", stats["n_cross"])
for field_, pre_ in (("control", "C"), ("robotics", "R")):
    for code_ in ("Th", "Al", "Hw", "Sw", "Ed"):
        m(f"N{pre_}nat{code_}", stats[field_]["natures"].get(code_, 0))
    m(f"{pre_}eraPeak", max(stats[field_]["eras"].items(), key=lambda kv: kv[1])[0])
    m(f"N{pre_}eraPeak", max(stats[field_]["eras"].items(), key=lambda kv: kv[1])[1])
_rhos = [row["rho"] for f_ in ("control", "robotics") for row in sens[f_] if row["scheme"] != "Baseline (impact-first)"]
_taus = [row["tau"] for f_ in ("control", "robotics") for row in sens[f_] if row["scheme"] != "Baseline (impact-first)"]
m("rhoMin", f"{min(_rhos):.2f}")
m("rhoMax", f"{max(_rhos):.2f}")
m("tauMin", f"{min(_taus):.2f}")
m("tauMax", f"{max(_taus):.2f}")
m("Nunique", stats["n_unique"])
m("Npooltotal", stats["control"]["n_pool"] + stats["robotics"]["n_pool"])
m("NCscreened", stats["n_screened"]["Control"])
m("NRscreened", stats["n_screened"]["Robotics"])
m("Nscreened", stats["n_screened"]["Control"] + stats["n_screened"]["Robotics"])
for label, d in conc.items():
    key = {"IEEE Control Systems Award (1982--2027)": "CSA",
           "IEEE Robotics and Automation Award (2004--2026)": "RAA",
           "IEEE RAS Pioneer Award (1999--2026)": "PIO"}[label]
    m(f"N{key}", d["n"])
    m(f"N{key}in", d["inside"])
    m(f"N{key}inNoR", d["inside_nor"])
with open(os.path.join(TAB, "numbers.tex"), "w", encoding="utf-8") as fh:
    fh.write("% Auto-generated by supplementary/build_rankings.py -- do not edit by hand\n")
    fh.write("\n".join(mac) + "\n")

# Console summary
for field in ("control", "robotics"):
    st = stats[field]
    print(f"\n=== {field.upper()}: pool {st['n_pool']}, cutoff {st['cutoff']:.1f}, dead {st['n_dead']}, "
          f"flag {st['n_flag']}, women {st['n_women']}, regions {st['regions']}")
    for r_ in ranked[field][:TOPN + 20]:
        mc = st["mc"][r_["name"]]
        print(f"{r_['rank']:>3} {strip_tex(r_['name'])[:34]:<34} {r_['score']:5.1f} "
              f"I{r_['I']}F{r_['F']}S{r_['S']}T{r_['T']}E{r_['E']}R{r_['R']} "
              f"{r_['status']}{r_['flag']} mc[{mc['p05']:.0f},{mc['median']:.0f},{mc['p95']:.0f}] p100={mc['p_top100']:.2f}")
print("\ncross-listed:", [(strip_tex(c['name']), c['rank_c'], c['rank_r']) for c in stats['cross']])
print("bridge scored in both but not cross-listed:", [strip_tex(n) for n in stats['bridge_not_cross']])
for f_ in ("control", "robotics"):
    for row in sens[f_]:
        print(f_, row["scheme"], f"rho={row['rho']:.3f} tau={row['tau']:.3f} ovl={row['top100_overlap']}/{row['top10_overlap']}",
              "enter:", [strip_tex(n) for n in row["entering"]][:8], "leave:", [strip_tex(n) for n in row["leaving"]][:8])
for k, v in conc.items():
    print(k, v["inside"], "/", v["n"], "outside:", [strip_tex(n) for n in v["outside"]], v["outside_ranks"])
