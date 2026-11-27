# -*- coding: utf-8 -*-
"""
Scored candidate pool for the CONTROL SYSTEMS list.

Each record: key, name, status ('D' deceased / 'L' living), life (display string,
deceased only), flag ('‡' = living status inferred from absence of a death report,
born <= 1945 or birth year unverified), institutions, signature contribution(s)
(LaTeX, with citation keys), nature code, impact-on-humanity line, region of the
institution where the signature work was done, gender, era (decade of signature
contribution), six criterion scores (0-10), and an optional note.

Criteria and weights (composite on 0-100):
  I  Impact on humanity            35 %
  F  Field / paradigm creation     20 %
  S  Scholarly influence (era- and field-normalised) 15 %
  T  Technology transfer           10 %
  E  Education & community         10 %
  R  Peer recognition              10 %
All scores are expert judgements of the authors against the written anchors in
Table 2 of the manuscript.  They are released so that readers can re-weight them.
"""

C = []


def s(key, name, status, life, flag, inst, contrib, nature, impact, region, gender,
      era, I, F, S, T, E, R, note=""):
    C.append(dict(key=key, name=name, status=status, life=life, flag=flag, inst=inst,
                  contrib=contrib, nature=nature, impact=impact, region=region,
                  gender=gender, era=era, I=I, F=F, S=S, T=T, E=E, R=R, note=note,
                  field="Control"))


# ---------------------------------------------------------------------------
# Founders of the discipline and the state-space revolution
# ---------------------------------------------------------------------------
s("kalman", "Rudolf E. K\\'alm\\'an", "D", "1930--2016", "", "Stanford; Univ. of Florida; ETH Z\\\"urich",
  "Kalman filter; state-space realisation; controllability and observability \\citep{kalman1960new,kalman1961new}",
  "Th/Al", "Estimation core of Apollo navigation, aviation and GNSS receivers \\citep{mcgee1985discovery,grewal2010applications}",
  "NA", "M", 1960, 10, 10, 10, 7, 6, 10)
s("bellman", "Richard E. Bellman", "D", "1920--1984", "", "RAND; Univ. of Southern California",
  "Dynamic programming; principle of optimality; Hamilton--Jacobi--Bellman equation \\citep{bellman1957dynamic}",
  "Th/Al", "Basis of sequential decision making, from logistics to reinforcement learning",
  "NA", "M", 1950, 9, 10, 10, 6, 7, 9)
s("astrom", "Karl Johan \\AA str\\\"om", "D", "1934--2026", "", "Lund University",
  "Self-tuning regulators; relay auto-tuning of PID; stochastic control; event-based sampling \\citep{astrom1973selftuning,astrom1984automatic,astrom2002comparison}",
  "Th/Al/Ed", "PID auto-tuners and adaptive controllers in process industry",
  "EU", "M", 1970, 8, 8, 10, 9, 10, 10)
s("draper", "Charles Stark Draper", "D", "1901--1987", "", "MIT (Instrumentation Laboratory)",
  "Inertial guidance and navigation; Apollo guidance, navigation and control \\citep{draper1960inertial,hall1996journey}",
  "Hw/Ed", "Inertial navigation of aircraft, ships and spacecraft; Apollo landings",
  "NA", "M", 1950, 10, 8, 6, 10, 8, 9)
s("zadeh", "Lotfi A. Zadeh", "D", "1921--2017", "", "Columbia; UC Berkeley",
  "Fuzzy sets and fuzzy logic; state-space linear system theory \\citep{zadeh1965fuzzy,zadeh1963linear}",
  "Th", "Fuzzy control in consumer products, transport and industry",
  "NA", "M", 1960, 8, 10, 10, 7, 7, 9)
s("pontryagin", "Lev S. Pontryagin", "D", "1908--1988", "", "Moscow State Univ.; Steklov Institute",
  "Maximum principle of optimal control \\citep{pontryagin1962mathematical}",
  "Th", "Optimal trajectories for launch, orbital transfer and guidance",
  "EU", "M", 1950, 9, 10, 9, 4, 7, 9)
s("ljung", "Lennart Ljung", "L", "", "", "Link\\\"oping University",
  "Prediction-error framework for system identification; System Identification Toolbox \\citep{ljung1999system}",
  "Th/Sw", "Data-driven modelling of engines, aircraft and process plants",
  "EU", "M", 1980, 8, 8, 10, 9, 8, 9)
s("boyd", "Stephen P. Boyd", "L", "", "", "Stanford University",
  "LMIs and convex optimisation in control; CVX/CVXPY; code generation for embedded solvers \\citep{boyd1994linear,mattingley2012cvxgen}",
  "Al/Sw/Ed", "Embedded convex optimisation, including on-board rocket-landing guidance code \\citep{blackmore2016autonomous}",
  "NA", "M", 1990, 8, 7, 10, 10, 9, 8)
s("bode", "Hendrik W. Bode", "D", "1905--1982", "", "Bell Labs; Harvard University",
  "Frequency-domain feedback design; gain--phase relations; sensitivity integral \\citep{bode1945network}",
  "Th", "Feedback amplifiers for long-distance telephony; servo design practice",
  "NA", "M", 1940, 9, 9, 8, 8, 7, 8)
s("wiener", "Norbert Wiener", "D", "1894--1964", "", "MIT",
  "Cybernetics; optimal (Wiener) filtering \\citep{wiener1948cybernetics,wiener1949extrapolation}",
  "Th", "Optimal filtering and a cybernetic view of feedback across disciplines",
  "NA", "M", 1940, 8, 10, 10, 5, 7, 9)
s("doyle", "John C. Doyle", "L", "", "", "Caltech",
  "Structured singular value ($\\mu$); state-space $\\mathcal{H}_2/\\mathcal{H}_\\infty$ synthesis \\citep{doyle1982analysis,doyle1989state}",
  "Th/Al", "Robust flight-control and process-control design",
  "NA", "M", 1980, 8, 9, 10, 6, 8, 9)
s("morari", "Manfred Morari", "L", "", "", "Caltech; ETH Z\\\"urich; Univ. of Pennsylvania",
  "Internal model control; robust, hybrid and explicit MPC \\citep{garcia1982internal,morari1989robust,bemporad2002explicit}",
  "Al/Th/Ed", "Model predictive control in refining, chemicals and automotive systems \\citep{qin2003survey}",
  "EU", "M", 1980, 8, 8, 9, 8, 8, 9)
s("bryson", "Arthur E. Bryson Jr.", "L", "", "‡", "Harvard; Stanford",
  "Applied optimal control and estimation; gradient methods for trajectory optimisation \\citep{bryson1969applied}",
  "Al/Ed", "Trajectory optimisation and guidance of aircraft and spacecraft",
  "NA", "M", 1960, 8, 8, 8, 6, 9, 9)
s("kailath", "Thomas Kailath", "L", "", "‡", "Stanford University",
  "Linear systems; fast and structured estimation algorithms \\citep{kailath1980linear}",
  "Th/Al/Ed", "Estimation algorithms in communications and signal processing",
  "NA", "M", 1970, 7, 7, 9, 8, 9, 10)
s("mayne", "David Q. Mayne", "D", "1930--2024", "", "Imperial College London",
  "Stability theory of MPC; differential dynamic programming; Monte Carlo filtering \\citep{mayne2000constrained,jacobson1970differential,handschin1969monte}",
  "Th/Al", "Theoretical guarantees behind deployed predictive control",
  "EU", "M", 1990, 8, 8, 9, 5, 7, 9)
s("utkin", "Vadim I. Utkin", "D", "1937--2022", "", "Inst. of Control Sciences (Moscow); Ohio State Univ.",
  "Sliding-mode control, with Emelyanov; equivalent control \\citep{utkin1977variable,utkin1992sliding}",
  "Th/Al", "Robust control of electric drives, converters and vehicles",
  "EU", "M", 1970, 8, 9, 8, 6, 7, 7)
s("kokotovic", "Petar V. Kokotovi\\'c", "L", "", "‡", "UIUC; UC Santa Barbara",
  "Singular perturbations; backstepping; adaptive nonlinear control \\citep{kokotovic1986singular,krstic1995nonlinear}",
  "Th/Al/Ed", "Multi-time-scale and nonlinear control of engines, power systems and aircraft",
  "NA", "M", 1980, 7, 8, 9, 5, 9, 9)
s("bertsekas", "Dimitri P. Bertsekas", "L", "", "‡", "MIT; Arizona State Univ.",
  "Dynamic programming and optimal control; neuro-dynamic programming \\citep{bertsekas1996neuro,bertsekas2019reinforcement}",
  "Th/Al/Ed", "Algorithms for networks, logistics and reinforcement learning",
  "NA", "M", 1990, 7, 7, 10, 5, 9, 9)
s("rawlings", "James B. Rawlings", "L", "", "", "Univ. of Wisconsin--Madison; UC Santa Barbara",
  "MPC theory and moving-horizon estimation \\citep{rawlings2017model}",
  "Th/Ed", "Industrial predictive control and estimation",
  "NA", "M", 1990, 8, 6, 8, 8, 8, 8)
s("goodwin", "Graham C. Goodwin", "L", "", "‡", "Univ. of Newcastle (Australia)",
  "Adaptive and sampled-data control; fundamental limitations \\citep{goodwin1980discrete,goodwin1984adaptive}",
  "Th/Ed", "Industrial control in mining, metals and telecommunications",
  "OC", "M", 1980, 6, 7, 9, 7, 9, 9)
s("ho", "Yu-Chi Ho", "L", "", "‡", "Harvard University",
  "Applied optimal control; differential games; perturbation analysis of discrete-event systems \\citep{bryson1969applied,ho1991perturbation}",
  "Th/Al", "Optimisation of manufacturing and communication networks",
  "NA", "M", 1960, 6, 8, 9, 5, 9, 9)
s("murray", "Richard M. Murray", "L", "", "", "Caltech",
  "Nonlinear and flight control; differential flatness; consensus; biomolecular feedback \\citep{murray1994mathematical,olfati2004consensus,astrom2008feedback}",
  "Th/Hw/Ed", "Autonomous vehicles and engineered biological circuits",
  "NA", "M", 1990, 6, 7, 9, 6, 10, 9)
s("sastry", "S. Shankar Sastry", "L", "", "", "UC Berkeley",
  "Nonlinear, adaptive and hybrid control; geometric robotics; cyber-physical security \\citep{sastry1989adaptive,sastry1999nonlinear,murray1994mathematical}",
  "Th/Ed", "Theory and training behind autonomous and cyber-physical systems",
  "NA", "M", 1990, 6, 7, 9, 5, 10, 9)
s("varaiya", "Pravin Varaiya", "L", "", "‡", "UC Berkeley",
  "Stochastic and hybrid systems; traffic and power-system control \\citep{kumar1986stochastic,chen2001freeway}",
  "Th/Sw", "Freeway performance monitoring and traffic sensing",
  "NA", "M", 1970, 6, 7, 9, 7, 9, 9)
s("slotine_c", "Jean-Jacques E. Slotine", "L", "", "", "MIT",
  "Sliding and adaptive control of manipulators; contraction analysis \\citep{slotine1987adaptive,lohmiller1998contraction,slotine1991applied}",
  "Th/Al/Ed", "Robust control of robots and vehicles",
  "NA", "M", 1980, 6, 8, 10, 5, 9, 7, "cross-listed")
s("luenberger", "David G. Luenberger", "D", "1937--2026", "", "Stanford University",
  "State observers; optimisation theory \\citep{luenberger1964observing,luenberger1971introduction}",
  "Th/Ed", "State estimation with fewer sensors in machines and vehicles",
  "NA", "M", 1960, 7, 7, 9, 5, 9, 7)
s("anderson", "Brian D. O. Anderson", "L", "", "‡", "Australian National University",
  "Optimal filtering and linear-quadratic control; network synthesis \\citep{anderson1979optimal,anderson1990optimal}",
  "Th/Ed", "Estimation and control practice; national ICT research leadership",
  "OC", "M", 1970, 6, 7, 9, 6, 9, 10)
s("isidori", "Alberto Isidori", "L", "", "‡", "Sapienza Univ. of Rome",
  "Geometric nonlinear control; feedback linearisation; output regulation \\citep{isidori1981nonlinear,isidori1990output,isidori1995nonlinear}",
  "Th", "Nonlinear design for aircraft, robots and power electronics",
  "EU", "M", 1980, 6, 8, 10, 3, 8, 9)
s("krstic", "Miroslav Krsti\\'c", "L", "", "", "UC San Diego",
  "Backstepping for PDEs; extremum seeking; adaptive nonlinear control \\citep{krstic2000stability,krstic2008boundary}",
  "Th/Al", "Extremum seeking and boundary control in engines, energy and drilling",
  "NA", "M", 1990, 6, 8, 9, 5, 8, 9)
s("narendra", "Kumpati S. Narendra", "L", "", "‡", "Harvard; Yale",
  "Stable adaptive control; neural identification and control \\citep{narendra1989stable,narendra1990identification}",
  "Th/Ed", "Adaptive and learning control in practice",
  "NA", "M", 1980, 6, 8, 9, 4, 9, 8)
s("brockett_c", "Roger W. Brockett", "D", "1938--2023", "", "MIT; Harvard",
  "Geometric control; bilinear systems; Brockett's necessary condition \\citep{brockett1970finite,brockett1983asymptotic}",
  "Th/Ed", "Theory behind nonholonomic vehicles and attitude control",
  "NA", "M", 1970, 5, 9, 8, 3, 10, 9, "cross-listed")
s("sontag", "Eduardo D. Sontag", "L", "", "", "Rutgers; Northeastern",
  "Input-to-state stability; control Lyapunov functions; systems biology \\citep{sontag1989smooth,sontag1989universal,sontag1998mathematical}",
  "Th", "Robustness and safety certificates; models of cell signalling",
  "NA", "M", 1980, 6, 8, 10, 3, 8, 9)
s("glover", "Keith Glover", "L", "", "", "University of Cambridge",
  "Hankel-norm reduction; $\\mathcal{H}_\\infty$ synthesis; loop-shaping \\citep{glover1984all,mcfarlane1992loop}",
  "Th/Al", "Robust flight-control design by loop shaping",
  "EU", "M", 1980, 6, 8, 9, 5, 7, 9)
s("clarke", "David W. Clarke", "L", "", "‡", "University of Oxford",
  "Generalised predictive control; self-tuning control \\citep{clarke1987generalized}",
  "Al", "Predictive control in process industries",
  "EU", "M", 1980, 7, 7, 8, 5, 6, 7)
s("stein", "Gunter Stein", "D", "1941--2026", "", "Honeywell; MIT (adjunct)",
  "LQG/LTR; multivariable robust flight control \\citep{doyle1981multivariable,stein2003respect}",
  "Th/Al", "Flight-control systems of advanced aircraft",
  "NA", "M", 1980, 7, 6, 8, 7, 6, 8, "eligibility: adjunct professorship")
s("zames", "George Zames", "D", "1934--1997", "", "McGill University",
  "Small-gain theorem; $\\mathcal{H}_\\infty$ formulation of robust control \\citep{zames1966input,zames1981feedback}",
  "Th", "Conceptual foundation of robust control",
  "NA", "M", 1980, 6, 9, 9, 3, 6, 8)
s("athans", "Michael Athans", "D", "1937--2020", "", "MIT",
  "LQG and multivariable design; optimal control textbook \\citep{athans1966optimal,athans1971role}",
  "Th/Ed", "Multivariable flight and engine control",
  "NA", "M", 1970, 6, 7, 8, 5, 9, 8)
s("willems", "Jan C. Willems", "D", "1939--2013", "", "MIT; Univ. of Groningen; KU Leuven",
  "Dissipativity; behavioural approach; fundamental lemma \\citep{willems1972dissipative,willems2005note}",
  "Th", "Passivity-based design; foundation of data-driven control",
  "EU", "M", 1970, 5, 9, 9, 3, 8, 9)
s("wonham", "W. Murray Wonham", "D", "1934--2023", "", "University of Toronto",
  "Pole assignment; geometric linear control; internal model principle; supervisory control \\citep{wonham1967pole,francis1976internal,ramadge1987supervisory}",
  "Th", "Supervisory control of manufacturing and protocols",
  "NA", "M", 1970, 5, 9, 9, 4, 8, 9)
s("rosenbrock", "Howard H. Rosenbrock", "D", "1920--2010", "", "UMIST",
  "Multivariable frequency-domain design; computer-aided control design \\citep{rosenbrock1970state,rosenbrock1974computer}",
  "Th/Al", "Multivariable control of process plants",
  "EU", "M", 1970, 6, 8, 8, 5, 7, 9)
s("khalil", "Hassan K. Khalil", "L", "", "", "Michigan State University",
  "Nonlinear systems; high-gain observers; singular perturbations \\citep{khalil2002nonlinear,khalil2014high}",
  "Th/Ed", "Observer-based nonlinear design; textbook used worldwide",
  "NA", "M", 1980, 5, 7, 10, 3, 10, 8)
s("francis", "Bruce A. Francis", "L", "", "", "University of Toronto",
  "Internal model principle; $\\mathcal{H}_\\infty$ control theory \\citep{francis1976internal,francis1987course}",
  "Th/Ed", "Robust tracking and disturbance rejection",
  "NA", "M", 1980, 5, 8, 9, 3, 8, 9)
s("kushner", "Harold J. Kushner", "L", "", "‡", "Brown University",
  "Stochastic stability; stochastic approximation; numerical stochastic control \\citep{kushner1967stochastic,kushner2003stochastic}",
  "Th", "Convergence theory behind stochastic learning algorithms",
  "NA", "M", 1960, 5, 8, 9, 3, 8, 9)
s("macfarlane", "Alistair G. J. MacFarlane", "D", "1931--2021", "", "Univ. of Cambridge; UMIST",
  "Characteristic-locus multivariable design \\citep{macfarlane1977generalized}",
  "Th/Ed", "Computer-aided multivariable design",
  "EU", "M", 1970, 5, 7, 7, 5, 8, 8)
s("tsypkin", "Yakov Z. Tsypkin", "D", "1919--1997", "", "Inst. of Control Sciences; MIPT",
  "Sampled-data and relay systems; adaptation and learning \\citep{tsypkin1971adaptation}",
  "Th", "Foundations of digital and learning control",
  "EU", "M", 1960, 5, 8, 8, 4, 8, 8)
s("yakubovich", "Vladimir A. Yakubovich", "D", "1926--2012", "", "Leningrad State University",
  "Kalman--Yakubovich--Popov lemma; absolute stability \\citep{yakubovich1962solution}",
  "Th", "Frequency-domain robustness certificates",
  "EU", "M", 1960, 5, 8, 8, 3, 7, 9)
s("popov", "Vasile M. Popov", "L", "", "‡", "Bucharest Polytechnic; Univ. of Maryland; Univ. of Florida",
  "Popov criterion; hyperstability \\citep{popov1962absolute,popov1973hyperstability}",
  "Th", "Stability analysis of nonlinear feedback loops",
  "EU", "M", 1960, 5, 8, 8, 3, 5, 7)
s("krasovskii", "Nikolai N. Krasovskii", "D", "1924--2012", "", "Ural State University",
  "Lyapunov--Krasovskii functionals; positional differential games \\citep{krasovskii1963stability,krasovskii1988game}",
  "Th", "Stability of time-delay systems; pursuit--evasion",
  "EU", "M", 1960, 4, 8, 8, 2, 8, 9)
s("fleming", "Wendell H. Fleming", "D", "1928--2023", "", "Brown University",
  "Stochastic optimal control; viscosity solutions \\citep{fleming1975deterministic,fleming2006controlled}",
  "Th", "Mathematics of stochastic control and finance",
  "NA", "M", 1970, 4, 8, 9, 2, 8, 8)
s("mitter", "Sanjoy K. Mitter", "D", "1933--2023", "", "MIT",
  "Nonlinear filtering; infinite-dimensional systems; LIDS leadership \\citep{bensoussan2007representation}",
  "Th/Ed", "Estimation and information-theoretic control",
  "NA", "M", 1970, 4, 7, 8, 3, 9, 9)
s("desoer", "Charles A. Desoer", "D", "1926--2010", "", "UC Berkeley",
  "Input--output theory of feedback systems \\citep{desoer1975feedback,zadeh1963linear}",
  "Th/Ed", "Rigorous feedback-system analysis; Berkeley school",
  "NA", "M", 1970, 4, 7, 9, 3, 9, 9)
s("ragazzini", "John R. Ragazzini", "D", "1912--1988", "", "Columbia University; New York University",
  "Sampled-data control; $z$-transform; operational-amplifier analysis \\citep{ragazzini1947analysis,ragazzini1952analysis}",
  "Th/Ed", "Digital control; mentor of K\\'alm\\'an, Zadeh, Jury and Franklin",
  "NA", "M", 1950, 6, 8, 7, 4, 10, 7)
s("franklin", "Gene F. Franklin", "D", "1927--2012", "", "Stanford University",
  "Digital and feedback control textbooks \\citep{franklin1986feedback,franklin1990digital}",
  "Ed/Th", "Textbooks that trained generations of control engineers",
  "NA", "M", 1980, 5, 6, 8, 4, 10, 7)
s("jury", "Eliahu I. Jury", "D", "1923--2020", "", "UC Berkeley",
  "Sampled-data stability (Jury test); $z$-transform methods \\citep{jury1964theory}",
  "Th", "Digital control and filter design",
  "NA", "M", 1960, 5, 7, 8, 3, 8, 8)
s("skogestad", "Sigurd Skogestad", "L", "", "", "NTNU",
  "Plantwide and multivariable process control; SIMC tuning rules \\citep{skogestad2005multivariable,skogestad2003simple}",
  "Th/Ed", "PID tuning and control-structure design in process plants",
  "EU", "M", 1990, 6, 6, 9, 6, 9, 7)
s("tomizuka", "Masayoshi Tomizuka", "L", "", "", "UC Berkeley",
  "Zero-phase-error tracking; repetitive and preview control; mechatronics \\citep{tomizuka1987zero,tomizuka1989analysis}",
  "Th/Al/Ed", "Precision servo control in disk drives and motion systems",
  "NA", "M", 1980, 7, 6, 8, 6, 9, 8)
s("arimoto_c", "Suguru Arimoto", "L", "", "‡", "Osaka Univ.; Ritsumeikan Univ.",
  "Iterative learning control; passivity-based robot control \\citep{arimoto1984bettering,takegaki1981new}",
  "Th/Al", "Learning control of repetitive manufacturing operations",
  "AS", "M", 1980, 6, 8, 8, 4, 7, 7, "cross-listed")
s("sugeno", "Michio Sugeno", "L", "", "‡", "Tokyo Institute of Technology",
  "Takagi--Sugeno fuzzy models and fuzzy control \\citep{takagi1985fuzzy}",
  "Th/Al", "Fuzzy control in industry and transport",
  "AS", "M", 1980, 6, 8, 9, 4, 6, 7)
s("mamdani", "Ebrahim H. Mamdani", "D", "1942--2010", "", "Queen Mary, Univ. of London",
  "First fuzzy-logic controller \\citep{mamdani1974application,mamdani1975experiment}",
  "Al", "Fuzzy control of kilns and consumer devices",
  "EU", "M", 1970, 6, 8, 8, 4, 5, 6)
s("bemporad", "Alberto Bemporad", "L", "", "", "IMT School for Advanced Studies Lucca",
  "Hybrid and explicit MPC; embedded QP solvers \\citep{bemporad1999control,bemporad2002explicit}",
  "Al/Sw", "Embedded predictive control in vehicles",
  "EU", "M", 2000, 6, 7, 9, 8, 7, 7)
s("allgower", "Frank Allg\\\"ower", "L", "", "", "University of Stuttgart",
  "Nonlinear and data-driven MPC; systems biology \\citep{chen1998quasi,berberich2021data}",
  "Th/Al", "Predictive and data-driven control methods",
  "EU", "M", 2000, 5, 7, 9, 5, 8, 9)
s("khargonekar", "Pramod P. Khargonekar", "L", "", "", "Univ. of Florida; Univ. of Michigan; UC Irvine",
  "State-space $\\mathcal{H}_\\infty$ control (DGKF) \\citep{doyle1989state}",
  "Th", "Robust control design tools",
  "NA", "M", 1980, 5, 7, 9, 3, 7, 9)
s("safonov", "Michael G. Safonov", "L", "", "", "Univ. of Southern California",
  "Multivariable stability margins; unfalsified control; robust-control software \\citep{safonov1981feedback,safonov1997unfalsified}",
  "Th/Sw", "Robust-control computer-aided design",
  "NA", "M", 1980, 5, 7, 8, 6, 7, 7)
s("morse", "A. Stephen Morse", "L", "", "‡", "Yale University",
  "Adaptive and supervisory control; coordination of agents \\citep{morse1980global,jadbabaie2003coordination}",
  "Th", "Adaptive and multi-agent control theory",
  "NA", "M", 1980, 4, 7, 9, 3, 8, 9)
s("ioannou", "Petros A. Ioannou", "L", "", "", "Univ. of Southern California",
  "Robust adaptive control; intelligent cruise control \\citep{ioannou1996robust,ioannou1993autonomous}",
  "Th/Al", "Adaptive cruise control and traffic management",
  "NA", "M", 1990, 6, 6, 9, 6, 8, 7)
s("landau", "Ioan D. Landau", "L", "", "‡", "Grenoble (CNRS/INP)",
  "Model-reference adaptive control; hyperstability design \\citep{landau1979adaptive}",
  "Th/Al", "Adaptive control in industry",
  "EU", "M", 1970, 5, 7, 8, 6, 7, 7, "eligibility: CNRS with university teaching")
s("tsitsiklis", "John N. Tsitsiklis", "L", "", "", "MIT",
  "Neuro-dynamic programming; distributed computation \\citep{bertsekas1996neuro,tsitsiklis1986distributed}",
  "Th", "Foundations of reinforcement learning and distributed algorithms",
  "NA", "M", 1990, 5, 7, 9, 3, 8, 9)
s("moore", "John B. Moore", "L", "", "‡", "Australian National University",
  "Optimal filtering and control \\citep{anderson1979optimal}",
  "Th/Ed", "Estimation and control textbooks",
  "OC", "M", 1970, 5, 6, 9, 4, 8, 7)
s("barshalom", "Yaakov Bar-Shalom", "L", "", "‡", "University of Connecticut",
  "Multitarget tracking; data association; interacting multiple model estimator \\citep{barshalom1988tracking,blom1988interacting}",
  "Th/Al", "Tracking in radar, air-traffic control and automotive sensing",
  "NA", "M", 1980, 7, 7, 9, 6, 7, 7)
s("tomlin", "Claire J. Tomlin", "L", "", "", "Stanford; UC Berkeley",
  "Hamilton--Jacobi reachability; hybrid systems; air-traffic conflict resolution \\citep{tomlin1998conflict,mitchell2005time}",
  "Th/Al", "Safety analysis of aircraft and drone operations",
  "NA", "F", 2000, 5, 7, 9, 5, 8, 8)
s("pappas", "George J. Pappas", "L", "", "", "University of Pennsylvania",
  "Hybrid-system abstraction; formal methods for control \\citep{alur2000discrete}",
  "Th", "Verification of autonomous and cyber-physical systems",
  "NA", "M", 2000, 5, 7, 9, 4, 8, 8)
s("nleonard", "Naomi Ehrich Leonard", "L", "", "", "Princeton University",
  "Collective motion; coordinated control of underwater glider fleets \\citep{leonard2001virtual,leonard2007collective}",
  "Th/Hw", "Adaptive ocean sampling with autonomous gliders",
  "NA", "F", 2000, 5, 7, 9, 5, 8, 9)
s("khjohansson", "Karl Henrik Johansson", "L", "", "", "KTH Royal Institute of Technology",
  "Networked and event-triggered control; heavy-vehicle platooning \\citep{heemels2012introduction,alam2015heavy}",
  "Th/Hw", "Fuel-saving truck platooning; wireless control",
  "EU", "M", 2010, 5, 6, 9, 6, 7, 8)
s("teel", "Andrew R. Teel", "L", "", "", "UC Santa Barbara",
  "Hybrid dynamical systems; anti-windup; saturated control \\citep{teel1992global,goebel2012hybrid}",
  "Th", "Tools for hybrid and cyber-physical systems",
  "NA", "M", 2000, 4, 7, 9, 3, 8, 8)
s("mcsmith", "Malcolm C. Smith", "L", "", "", "University of Cambridge",
  "The inerter; passive mechanical network synthesis \\citep{smith2002synthesis}",
  "Hw/Th", "Inerters in racing-car and railway suspensions",
  "EU", "M", 2000, 6, 8, 8, 7, 6, 9)
s("dorfler", "Florian D\\\"orfler", "L", "", "", "ETH Z\\\"urich",
  "Synchronisation of power grids; data-enabled predictive control \\citep{dorfler2013synchronization,coulson2019data}",
  "Th/Al", "Stability of inverter-based, low-inertia grids",
  "EU", "M", 2010, 5, 6, 9, 5, 7, 8)
s("acikmese", "Beh\\c{c}et A\\c{c}{\\i}kme\\c{s}e", "L", "", "", "University of Washington",
  "Lossless convexification for powered-descent guidance \\citep{acikmese2007convex,scharf2017implementation}",
  "Al", "Flight-tested real-time landing guidance (G-FOLD)",
  "NA", "M", 2010, 5, 7, 8, 5, 6, 7)
s("grizzle_c", "Jessy W. Grizzle", "L", "", "", "University of Michigan",
  "Hybrid zero dynamics; automotive powertrain control \\citep{grizzle2001asymptotically,westervelt2003hybrid}",
  "Th/Hw", "Bipedal walking; engine and emissions control",
  "NA", "M", 2000, 6, 7, 9, 5, 8, 8, "cross-listed")
s("spong_c", "Mark W. Spong", "L", "", "", "UIUC; UT Dallas",
  "Elastic-joint robots; passivity-based teleoperation \\citep{spong1987modeling,anderson1989bilateral}",
  "Th/Ed", "Robot-control practice and education",
  "NA", "M", 1980, 5, 7, 9, 4, 9, 8, "cross-listed")
s("borrelli", "Francesco Borrelli", "L", "", "", "UC Berkeley",
  "MPC for vehicles and energy systems \\citep{falcone2007predictive,borrelli2017predictive}",
  "Al", "Predictive control in automotive and building systems",
  "NA", "M", 2000, 6, 5, 9, 7, 7, 6)
s("lewis", "Frank L. Lewis", "L", "", "", "Univ. of Texas at Arlington",
  "Neural-network and reinforcement-learning-based feedback control \\citep{lewis1999neural,lewis2009reinforcement}",
  "Th/Ed", "Learning-based adaptive control",
  "NA", "M", 1990, 4, 6, 10, 3, 8, 8)
s("bullo_c", "Francesco Bullo", "L", "", "", "UC Santa Barbara",
  "Geometric control of mechanical systems; network systems \\citep{bullo2005geometric,bullo2009distributed}",
  "Th/Ed", "Coordination of robotic and social networks",
  "NA", "M", 2000, 4, 6, 9, 3, 8, 8)
s("jadbabaie", "Ali Jadbabaie", "L", "", "", "MIT",
  "Consensus and coordination of mobile agents \\citep{jadbabaie2003coordination}",
  "Th", "Theory of distributed coordination",
  "NA", "M", 2000, 4, 7, 9, 3, 7, 8)
s("hespanha", "Jo\\~ao P. Hespanha", "L", "", "", "UC Santa Barbara",
  "Switched, hybrid and networked control \\citep{hespanha2007survey}",
  "Th", "Networked control tools",
  "NA", "M", 2000, 4, 6, 9, 3, 7, 8)
s("khammash", "Mustafa Khammash", "L", "", "", "ETH Z\\\"urich",
  "Cybergenetics; antithetic integral feedback in living cells \\citep{briat2016antithetic,aoki2019universal}",
  "Th/Hw", "Feedback control of biological cells",
  "EU", "M", 2010, 4, 8, 8, 4, 7, 8)
s("krener", "Arthur J. Krener", "L", "", "‡", "UC Davis; Naval Postgraduate School",
  "Nonlinear controllability and observers \\citep{hermann1977nonlinear,krener1983linearization}",
  "Th", "Nonlinear estimation and design",
  "NA", "M", 1980, 4, 8, 9, 3, 7, 9)
s("fliess", "Michel Fliess", "L", "", "‡", "CNRS; \\'Ecole Polytechnique",
  "Differential flatness; algebraic methods \\citep{fliess1995flatness}",
  "Th", "Trajectory generation for vehicles and drones",
  "EU", "M", 1990, 5, 8, 8, 4, 6, 6, "eligibility: CNRS with Polytechnique teaching")
s("sussmann", "H\\'ector J. Sussmann", "L", "", "", "Rutgers University",
  "Nonlinear controllability; geometric maximum principle \\citep{sussmann1972controllability}",
  "Th", "Theory of nonlinear controllability",
  "NA", "M", 1970, 3, 8, 9, 2, 7, 8)
s("coron", "Jean-Michel Coron", "L", "", "", "Sorbonne University",
  "Controllability and stabilisation of PDEs; return method \\citep{coron2007control}",
  "Th", "Control theory for distributed systems",
  "EU", "M", 1990, 3, 8, 9, 2, 7, 8)
s("leiguo", "Lei Guo", "L", "", "", "AMSS, Chinese Academy of Sciences (UCAS)",
  "Convergence of adaptive estimation and control; limits of feedback \\citep{guo1991astrom,guo1997critical}",
  "Th", "Theory of adaptive control",
  "AS", "M", 1990, 4, 7, 8, 3, 8, 8)
s("chai", "Tianyou Chai", "L", "", "", "Northeastern University (China)",
  "Integrated automation and optimal operational control of industrial processes \\citep{chai2014optimal}",
  "Al/Hw", "Automation of mineral-processing and metallurgy plants",
  "AS", "M", 2000, 6, 6, 7, 7, 8, 8)
s("parrilo", "Pablo A. Parrilo", "L", "", "", "MIT",
  "Sum-of-squares programming \\citep{parrilo2003semidefinite}",
  "Th/Al/Sw", "Polynomial certificates for nonlinear systems",
  "NA", "M", 2000, 4, 8, 9, 5, 7, 8)
s("egerstedt_c", "Magnus Egerstedt", "L", "", "", "Georgia Tech; UC Irvine",
  "Graph-theoretic multi-agent control; barrier certificates \\citep{mesbahi2010graph,ames2019control}",
  "Th/Hw", "Safe multi-robot coordination",
  "NA", "M", 2010, 4, 6, 9, 5, 8, 8, "cross-listed")
s("ames_c", "Aaron D. Ames", "L", "", "", "Caltech",
  "Control barrier functions; hybrid-zero-dynamics walking \\citep{ames2017control,ames2019control}",
  "Th/Hw", "Safety filters for autonomous systems; exoskeleton walking",
  "NA", "M", 2010, 5, 8, 9, 5, 7, 7, "cross-listed")
s("tedrake_c", "Russ Tedrake", "L", "", "", "MIT",
  "Underactuated control; sum-of-squares verification; Drake \\citep{tedrake2010lqr,tedrake2019drake}",
  "Al/Sw", "Open-source model-based design tools for robots",
  "NA", "M", 2010, 5, 6, 9, 7, 8, 7, "cross-listed")
s("dandrea_c", "Raffaello D'Andrea", "L", "", "", "Cornell; ETH Z\\\"urich",
  "Distributed control of spatially interconnected systems; Kiva multi-robot control \\citep{dandrea2003distributed,wurman2008coordinating}",
  "Hw/Th", "Coordinated warehouse robots in e-commerce logistics",
  "EU", "M", 2000, 6, 5, 7, 9, 6, 8, "cross-listed")
s("rantzer", "Anders Rantzer", "L", "", "", "Lund University",
  "Integral quadratic constraints; dual Lyapunov theorem \\citep{megretski1997system,rantzer2001dual}",
  "Th", "Robustness analysis tools",
  "EU", "M", 1990, 3, 7, 9, 3, 7, 8)
s("vidyasagar", "Mathukumalli Vidyasagar", "L", "", "", "Waterloo; UT Dallas; IIT Hyderabad",
  "Factorisation approach to feedback; statistical learning \\citep{vidyasagar1985control,vidyasagar1997theory}",
  "Th/Ed", "Robust stabilisation and learning theory",
  "NA", "M", 1980, 4, 7, 9, 3, 8, 9)
s("basar", "Tamer Ba\\c{s}ar", "L", "", "", "UIUC",
  "Dynamic games; game-theoretic $\\mathcal{H}_\\infty$ control \\citep{basar1999dynamic,basar1995hinf}",
  "Th/Ed", "Game-theoretic design of networks and secure systems",
  "NA", "M", 1980, 5, 8, 10, 3, 9, 9)
s("prkumar", "P. R. Kumar", "L", "", "", "UIUC; Texas A\\&M",
  "Stochastic adaptive control; wireless networks; cyber-physical systems \\citep{kumar1986stochastic,gupta2000capacity}",
  "Th", "Theory of networked and cyber-physical systems",
  "NA", "M", 1980, 5, 7, 9, 3, 8, 9)
s("gilbert", "Elmer G. Gilbert", "D", "1930--2019", "", "University of Michigan",
  "Kalman--Gilbert decomposition; GJK distance algorithm; maximal output admissible sets \\citep{gilbert1963controllability,gilbert1988fast,gilbert1991linear}",
  "Th/Al", "Collision checking in robotics and simulation; constraint management",
  "NA", "M", 1980, 6, 7, 8, 6, 7, 9)
s("youla", "Dante C. Youla", "D", "1925--2021", "", "Polytechnic Institute of Brooklyn",
  "Youla--Ku\\v{c}era parametrisation of stabilising controllers \\citep{youla1976modern}",
  "Th", "Basis of modern optimal and robust synthesis",
  "NA", "M", 1970, 4, 8, 8, 2, 6, 9)
s("zakai", "Moshe Zakai", "D", "1926--2015", "", "Technion",
  "Zakai equation of nonlinear filtering \\citep{zakai1969optimal}",
  "Th", "Theory of nonlinear filtering",
  "ME", "M", 1960, 3, 8, 8, 2, 6, 9)
s("vanderschaft", "Arjan van der Schaft", "L", "", "", "University of Groningen",
  "Port-Hamiltonian systems; $L_2$-gain and passivity \\citep{vanderschaft2017l2,vanderschaft2014port}",
  "Th", "Energy-based design of robots and power networks",
  "EU", "M", 2000, 5, 8, 9, 3, 8, 9)
s("ortega", "Romeo Ortega", "L", "", "", "CNRS--Sup\\'elec; ITAM",
  "Passivity-based control; IDA-PBC \\citep{ortega1998passivity,ortega2002interconnection}",
  "Th", "Control of electromechanical and power-electronic systems",
  "EU", "M", 1990, 5, 8, 9, 3, 7, 7)
s("isermann", "Rolf Isermann", "L", "", "‡", "TU Darmstadt",
  "Model-based fault detection and diagnosis; mechatronic and automotive control \\citep{isermann2005model,isermann2006fault}",
  "Th/Al", "Fault diagnosis in vehicles and industrial processes",
  "EU", "M", 1990, 6, 7, 9, 7, 8, 7)
s("emelyanov", "Stanislav V. Emelyanov", "D", "1929--2018", "", "Moscow State University",
  "Variable-structure control systems; co-founder of sliding-mode control \\citep{emelyanov1967variable}",
  "Th", "Robust control of uncertain plants",
  "EU", "M", 1960, 7, 9, 6, 5, 7, 7)
s("andronov", "Aleksandr A. Andronov", "D", "1901--1952", "", "Gorky State University",
  "Theory of oscillations; structural stability; nonlinear control \\citep{andronov1937systemes,andronov1966theory}",
  "Th/Ed", "Nonlinear dynamics of regulators and oscillators",
  "EU", "M", 1930, 5, 9, 8, 3, 9, 7)
s("gsbrown", "Gordon S. Brown", "D", "1907--1996", "", "MIT (Servomechanisms Laboratory)",
  "Servomechanism theory; numerically controlled machine tools \\citep{brown1948principles}",
  "Hw/Ed", "Origins of numerically controlled manufacturing",
  "NA", "M", 1940, 7, 7, 6, 8, 9, 7)
s("lions", "Jacques-Louis Lions", "D", "1928--2001", "", "Coll\\`ege de France; Paris",
  "Optimal control of PDEs; Hilbert uniqueness method \\citep{lions1971optimal,lions1988exact}",
  "Th", "Control of distributed-parameter systems; space-agency leadership",
  "EU", "M", 1970, 3, 9, 10, 4, 9, 10)
s("bensoussan", "Alain Bensoussan", "L", "", "‡", "Paris-Dauphine; UT Dallas",
  "Stochastic and infinite-dimensional control \\citep{bensoussan1992stochastic}",
  "Th", "Stochastic control theory",
  "EU", "M", 1970, 3, 7, 9, 3, 8, 9)
s("kimura", "Hidenori Kimura", "L", "", "‡", "Osaka Univ.; Univ. of Tokyo",
  "Chain-scattering approach to $\\mathcal{H}_\\infty$ control \\citep{kimura1997chain}",
  "Th", "Robust control theory",
  "AS", "M", 1990, 3, 7, 8, 2, 7, 9)
s("lindquist", "Anders Lindquist", "L", "", "‡", "KTH; Shanghai Jiao Tong Univ.",
  "Stochastic realisation theory \\citep{lindquist2015linear}",
  "Th", "Stochastic modelling and estimation",
  "EU", "M", 1980, 3, 7, 8, 2, 7, 9)
s("byrnes", "Christopher I. Byrnes", "U", "", "", "Washington University in St. Louis",
  "Zero dynamics; nonlinear output regulation \\citep{byrnes1991asymptotic,isidori1990output}",
  "Th", "Nonlinear regulation theory",
  "NA", "M", 1990, 3, 7, 8, 2, 7, 7)
s("doyle3", "Francis J. Doyle III", "L", "", "", "UC Santa Barbara; Harvard",
  "Zone MPC for automated insulin delivery; systems biology \\citep{grosman2010zone,doyle2014closed}",
  "Al/Hw", "Closed-loop insulin delivery for type 1 diabetes",
  "NA", "M", 2010, 6, 6, 9, 6, 8, 8)
s("cobelli", "Claudio Cobelli", "L", "", "", "University of Padova",
  "Glucose--insulin modelling; UVA/Padova simulator for in-silico trials \\citep{dallaman2007meal,kovatchev2009insilico}",
  "Th/Sw", "Simulator accepted in place of animal trials for insulin-control algorithms",
  "EU", "M", 2000, 6, 6, 9, 5, 8, 7)
s("annaswamy", "Anuradha M. Annaswamy", "L", "", "", "MIT",
  "Stable adaptive systems; adaptive control of energy and transport systems \\citep{narendra1989stable}",
  "Th/Ed", "Adaptive flight and grid control; community road-mapping",
  "NA", "F", 1980, 5, 6, 8, 4, 8, 8)
s("zpjiang", "Zhong-Ping Jiang", "L", "", "", "New York University",
  "Nonlinear small-gain theorems; adaptive dynamic programming \\citep{jiang1994small}",
  "Th", "Robust and learning-based nonlinear control",
  "NA", "M", 1990, 3, 7, 9, 3, 7, 8)
s("liberzon", "Daniel Liberzon", "L", "", "", "UIUC",
  "Switching and quantised control \\citep{liberzon2003switching}",
  "Th/Ed", "Switched-systems theory",
  "NA", "M", 2000, 3, 6, 9, 2, 8, 7)
s("cortes", "Jorge Cort\\'es", "L", "", "", "UC San Diego",
  "Distributed coordination and coverage control \\citep{cortes2004coverage}",
  "Th", "Coordination of sensor and robot networks",
  "NA", "M", 2000, 3, 6, 9, 3, 7, 7)
s("lasiecka", "Irena Lasiecka", "L", "", "", "Univ. of Virginia; Univ. of Memphis",
  "Boundary control of PDEs \\citep{lasiecka2000control}",
  "Th", "Control of flexible and distributed systems",
  "NA", "F", 1980, 3, 7, 9, 1, 7, 8)
s("curtain", "Ruth F. Curtain", "D", "1941--2018", "", "University of Groningen",
  "Infinite-dimensional linear systems theory \\citep{curtain1995introduction}",
  "Th", "Control of distributed-parameter systems",
  "EU", "F", 1990, 3, 7, 8, 1, 7, 7)
s("bucy", "Richard S. Bucy", "U", "", "", "Univ. of Southern California",
  "Kalman--Bucy continuous-time filter \\citep{kalman1961new}",
  "Th", "Continuous-time optimal filtering",
  "NA", "M", 1960, 4, 7, 8, 3, 6, 6)
s("levant", "Arie Levant", "L", "", "", "Tel Aviv University",
  "Higher-order sliding modes; robust exact differentiation \\citep{levant2003higher}",
  "Th/Al", "Robust differentiators and controllers",
  "ME", "M", 2000, 4, 7, 9, 3, 5, 6)
s("lxie", "Lihua Xie", "L", "", "", "Nanyang Technological University",
  "Robust and networked estimation and control \\citep{xie1996output}",
  "Th", "Robust filtering and networked control",
  "AS", "M", 1990, 4, 5, 9, 4, 7, 8)
s("hgao", "Huijun Gao", "L", "", "", "Harbin Institute of Technology",
  "Robust and networked control with industrial applications \\citep{gao2008new}",
  "Th/Al", "Control of mechatronic and aerospace systems",
  "AS", "M", 2010, 4, 5, 9, 5, 7, 8)
s("shamma", "Jeff S. Shamma", "L", "", "", "Georgia Tech; KAUST; UIUC",
  "Gain scheduling; game-theoretic learning \\citep{shamma1991guaranteed}",
  "Th", "Distributed decision making",
  "NA", "M", 1990, 4, 6, 9, 3, 7, 8)
s("kucera", "Vladim\\'{\\i}r Ku\\v{c}era", "L", "", "", "Czech Technical University",
  "Polynomial approach; Youla--Ku\\v{c}era parametrisation \\citep{kucera1979discrete}",
  "Th", "Algebraic controller design",
  "EU", "M", 1970, 3, 7, 8, 2, 7, 8)
s("frazzoli_c", "Emilio Frazzoli", "L", "", "", "MIT; ETH Z\\\"urich",
  "Maneuver-based motion planning for agile vehicles \\citep{frazzoli2002real}",
  "Al", "Autonomous mobility services",
  "NA", "M", 2000, 5, 6, 9, 7, 7, 7, "cross-listed")
