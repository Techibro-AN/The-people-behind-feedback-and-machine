# -*- coding: utf-8 -*-
"""
Scored candidate pool for the ROBOTICS list.  Same record structure and criteria as
data_control.py.  Bridge scholars are scored separately in each field using only the
work relevant to that field (cross-listing rule, Section 3.1 of the manuscript).
Status 'U' = life status not verified (permitted only outside the ranked top 100).
"""

R = []


def r(key, name, status, life, flag, inst, contrib, nature, impact, region, gender,
      era, I, F, S, T, E, Rv, note=""):
    R.append(dict(key=key, name=name, status=status, life=life, flag=flag, inst=inst,
                  contrib=contrib, nature=nature, impact=impact, region=region,
                  gender=gender, era=era, I=I, F=F, S=S, T=T, E=E, R=Rv, note=note,
                  field="Robotics"))


r("kanade", "Takeo Kanade", "L", "", "", "Carnegie Mellon University",
  "Robot vision; Lucas--Kanade registration; direct-drive arms; Navlab \\citep{lucas1981iterative,asada1983design,thorpe1988vision}",
  "Th/Hw/Ed", "Vision and autonomous-driving technologies; growth of the CMU Robotics Institute",
  "NA", "M", 1980, 9, 8, 10, 8, 10, 10)
r("brooks", "Rodney A. Brooks", "L", "", "", "MIT",
  "Subsumption architecture; behaviour-based robotics \\citep{brooks1986robust,brooks1991intelligence}",
  "Th/Hw", "Domestic floor-cleaning robots in tens of millions of homes \\citep{jones2006robots}",
  "NA", "M", 1980, 9, 9, 9, 10, 8, 9)
r("rhtaylor", "Russell H. Taylor", "L", "", "", "IBM Research; Johns Hopkins University",
  "Computer-integrated surgery; ROBODOC; cooperative ``steady-hand'' robots \\citep{taylor1994image,taylor2003medical}",
  "Hw/Sw/Ed", "Image-guided robotic surgery",
  "NA", "M", 1990, 9, 9, 9, 9, 9, 9)
r("thrun", "Sebastian Thrun", "L", "", "", "Carnegie Mellon; Stanford",
  "Probabilistic robotics; Monte Carlo localisation; Stanley \\citep{thrun2005probabilistic,dellaert1999monte,thrun2006stanley}",
  "Al/Ed", "Seeded the autonomous-driving industry; mass online engineering education",
  "NA", "M", 2000, 9, 8, 10, 10, 8, 9)
r("khatib", "Oussama Khatib", "L", "", "", "Stanford University",
  "Artificial potential fields; operational-space formulation; OceanOne \\citep{khatib1986real,khatib1987unified,khatib2016ocean}",
  "Th/Al/Hw", "Whole-body, human-safe manipulation; deep-sea robotic exploration",
  "NA", "M", 1980, 8, 9, 9, 8, 9, 9)
r("raibert", "Marc H. Raibert", "L", "", "", "Carnegie Mellon; MIT",
  "Dynamically balanced legged locomotion \\citep{raibert1986legged,raibert2008bigdog}",
  "Hw/Al", "Commercial legged robots for inspection and logistics",
  "NA", "M", 1980, 8, 9, 8, 10, 7, 9)
r("durrantwhyte", "Hugh Durrant-Whyte", "L", "", "", "Univ. of Oxford; Univ. of Sydney",
  "SLAM; decentralised data fusion; autonomous container handling \\citep{leonard1991mobile,durrantwhyte2006simultaneous,durrantwhyte2007autonomous}",
  "Al/Hw", "Automated container terminals and mining fleets",
  "OC", "M", 1990, 8, 9, 9, 8, 8, 8)
r("kavraki", "Lydia E. Kavraki", "L", "", "", "Rice University",
  "Probabilistic roadmaps; Open Motion Planning Library \\citep{kavraki1996probabilistic,sucan2012open}",
  "Al/Sw", "Motion-planning software in industry, research and drug design",
  "NA", "F", 1990, 7, 9, 9, 8, 8, 9)
r("rus", "Daniela Rus", "L", "", "", "Dartmouth; MIT",
  "Self-reconfiguring, distributed and soft robots \\citep{rus2001crystalline,rus2015design}",
  "Th/Hw/Ed", "Robot autonomy and soft robotics; leadership of MIT CSAIL",
  "NA", "F", 2000, 7, 8, 9, 8, 9, 9)
r("whittaker", "William L. Whittaker", "L", "", "", "Carnegie Mellon University",
  "Field robotics; nuclear-accident and planetary robots; Boss \\citep{urmson2008autonomous}",
  "Hw", "Robots for nuclear clean-up, mining and space",
  "NA", "M", 1980, 8, 8, 7, 9, 8, 8)
r("abbeel", "Pieter Abbeel", "L", "", "", "UC Berkeley",
  "Apprenticeship and deep reinforcement learning for robots \\citep{abbeel2004apprenticeship,abbeel2010autonomous}",
  "Al/Ed", "Robot-learning companies and open education",
  "NA", "M", 2010, 7, 7, 10, 9, 9, 8)
r("bajcsy", "Ruzena Bajcsy", "L", "", "‡", "Univ. of Pennsylvania; UC Berkeley",
  "Active perception; GRASP Laboratory; elastic image matching \\citep{bajcsy1988active,bajcsy1989multiresolution}",
  "Th/Ed", "Machine perception; anatomical atlas registration in medicine",
  "NA", "F", 1980, 7, 9, 9, 5, 9, 9)
r("salisbury", "J. Kenneth Salisbury", "L", "", "", "MIT; Stanford",
  "Articulated hands; PHANToM haptic interface; surgical robotics \\citep{salisbury1982articulated,massie1994phantom}",
  "Hw", "Haptic interfaces and surgical-robot technology",
  "NA", "M", 1980, 8, 7, 8, 9, 8, 8)
r("vkumar", "Vijay Kumar", "L", "", "", "University of Pennsylvania",
  "Agile aerial robots and swarms; cooperative manipulation \\citep{mellinger2011minimum,kushleyev2013towards}",
  "Al/Hw/Ed", "Autonomous UAVs for inspection and mapping",
  "NA", "M", 2010, 7, 7, 9, 9, 9, 9)
r("fox", "Dieter Fox", "L", "", "", "University of Washington",
  "Probabilistic localisation; dynamic-window navigation; RGB-D mapping \\citep{fox1997dynamic,henry2012rgbd}",
  "Al", "Navigation and perception for mobile manipulators",
  "NA", "M", 2000, 7, 7, 10, 8, 8, 9)
r("hogan", "Neville Hogan", "L", "", "", "MIT",
  "Impedance control; MIT-Manus rehabilitation robot \\citep{hogan1985impedance,krebs1998robot}",
  "Th/Hw", "Robot-aided rehabilitation after stroke \\citep{lo2010robot}",
  "NA", "M", 1980, 7, 9, 8, 7, 8, 8)
r("burgard", "Wolfram Burgard", "L", "", "", "Univ. of Freiburg; UTN",
  "Probabilistic mapping and localisation; museum tour-guide robots \\citep{burgard1999experiences,grisetti2007improved}",
  "Al/Ed", "Mapping and navigation methods used in service robots",
  "EU", "M", 2000, 7, 7, 10, 7, 8, 9)
r("dario", "Paolo Dario", "L", "", "", "Scuola Superiore Sant'Anna",
  "Biorobotics; medical and micro-robotics \\citep{dario1996robotics}",
  "Hw/Ed", "Medical, assistive and endoscopic devices",
  "EU", "M", 1990, 7, 8, 8, 7, 9, 9)
r("dandrea_r", "Raffaello D'Andrea", "L", "", "", "Cornell; ETH Z\\\"urich",
  "Mobile-robot order fulfilment (Kiva); aerial robotics \\citep{wurman2008coordinating}",
  "Hw", "Warehouse robot fleets in e-commerce fulfilment",
  "EU", "M", 2000, 8, 7, 7, 10, 6, 9, "cross-listed")
r("siegwart", "Roland Siegwart", "L", "", "", "EPFL; ETH Z\\\"urich",
  "Autonomous mobile and aerial robots; robot spin-offs \\citep{siegwart2011introduction}",
  "Hw/Ed", "Field, inspection and aerial robots; many start-ups",
  "EU", "M", 2000, 7, 6, 9, 9, 9, 9)
r("herr", "Hugh M. Herr", "L", "", "", "MIT",
  "Powered ankle--foot prostheses; biomechatronics \\citep{au2009powered,herr2012bionic}",
  "Hw", "Powered prostheses that restore natural gait",
  "NA", "M", 2000, 8, 7, 7, 10, 6, 8)
r("levine", "Sergey Levine", "L", "", "", "UC Berkeley",
  "End-to-end visuomotor learning; large-scale robot learning \\citep{levine2016end,levine2018learning}",
  "Al", "Generalist robot policies",
  "NA", "M", 2010, 7, 7, 10, 7, 8, 8)
r("lozanoperez", "Tom\\'as Lozano-P\\'erez", "L", "", "", "MIT",
  "Configuration space; fine-motion planning; task-and-motion planning \\citep{lozanoperez1983spatial,lozanoperez1984automatic}",
  "Th/Al", "Conceptual foundation of all modern motion planners",
  "NA", "M", 1980, 6, 10, 9, 4, 9, 9)
r("hirose", "Shigeo Hirose", "L", "", "", "Tokyo Institute of Technology",
  "Snake robots; quadruped walkers; demining robots \\citep{hirose1993biologically}",
  "Hw", "Inspection, rescue and demining robots",
  "AS", "M", 1980, 7, 8, 8, 7, 8, 9)
r("goldberg", "Ken Goldberg", "L", "", "", "UC Berkeley",
  "Sensorless manipulation; cloud robotics; Dex-Net grasping \\citep{goldberg1993orienting,kehoe2015survey,mahler2017dexnet}",
  "Al/Sw", "Robot picking in logistics",
  "NA", "M", 2010, 7, 7, 9, 8, 8, 8)
r("vukobratovic", "Miomir Vukobratovi\\'c", "D", "1931--2012", "", "University of Belgrade",
  "Zero-moment point; biped and exoskeleton dynamics \\citep{vukobratovic1972stability,vukobratovic1974development,vukobratovic2004zero}",
  "Th/Hw", "Basis of humanoid walking; early powered exoskeletons",
  "EU", "M", 1970, 7, 10, 9, 4, 7, 7)
r("sankai", "Yoshiyuki Sankai", "L", "", "", "University of Tsukuba",
  "HAL wearable exoskeleton driven by bioelectrical signals \\citep{suzuki2007intention}",
  "Hw", "Clinical exoskeleton therapy",
  "AS", "M", 2000, 8, 7, 7, 10, 6, 7)
r("latombe", "Jean-Claude Latombe", "L", "", "", "Stanford University",
  "Robot motion planning; probabilistic roadmaps \\citep{latombe1991robot,kavraki1996probabilistic}",
  "Al/Ed", "Planning in robotics, animation and biology",
  "NA", "M", 1990, 6, 9, 9, 5, 9, 9)
r("hirzinger", "Gerd Hirzinger", "L", "", "‡", "DLR (hon. prof. TU Munich)",
  "Lightweight torque-controlled arms; ROTEX space telerobotics \\citep{hirzinger1993sensor,albuschaffer2007dlr}",
  "Hw", "Collaborative lightweight arms; space robotics",
  "EU", "M", 1990, 7, 7, 8, 9, 7, 9, "eligibility: honorary professorship")
r("paul", "Richard P. Paul", "D", "1936/37--2024", "", "Stanford; Purdue; Univ. of Pennsylvania",
  "Homogeneous-transform kinematics; robot programming and control \\citep{paul1972modelling,paul1981robot}",
  "Th/Sw", "Kinematic and programming conventions of industrial robots",
  "NA", "M", 1970, 7, 8, 8, 6, 8, 8)
r("mason", "Matthew T. Mason", "L", "", "", "Carnegie Mellon University",
  "Mechanics of manipulation; pushing; compliance \\citep{mason1981compliance,mason1986mechanics,mason2001mechanics}",
  "Th", "Manipulation principles used in automation",
  "NA", "M", 1980, 6, 9, 9, 4, 9, 9)
r("zli", "Zexiang Li", "L", "", "", "Hong Kong Univ. of Science and Technology",
  "Nonholonomic manipulation planning; robotics textbook; robotics entrepreneurship \\citep{murray1994mathematical,li1990motion}",
  "Th/Ed", "Consumer and agricultural drones through the DJI ecosystem",
  "AS", "M", 2010, 7, 5, 8, 10, 9, 9)
r("haddadin", "Sami Haddadin", "L", "", "", "TU Munich; MBZUAI",
  "Safe physical human--robot interaction; collision analysis \\citep{haddadin2009requirements,haddadin2017robot}",
  "Hw/Th", "Collaborative-robot safety and tactile arms",
  "EU", "M", 2010, 7, 6, 9, 9, 7, 8)
r("dickmanns", "Ernst D. Dickmanns", "L", "", "‡", "Bundeswehr University Munich",
  "Dynamic-vision autonomous driving \\citep{dickmanns1987autonomous,dickmanns2007dynamic}",
  "Al/Hw", "Origins of vision-based autonomous road vehicles",
  "EU", "M", 1980, 7, 9, 8, 5, 7, 7)
r("lavalle", "Steven M. LaValle", "L", "", "", "UIUC; Univ. of Oulu",
  "Rapidly-exploring random trees; planning algorithms \\citep{lavalle2001randomized,lavalle2006planning}",
  "Al/Ed", "Sampling-based planning across robotics and vehicles",
  "NA", "M", 1990, 6, 8, 9, 7, 9, 7)
r("tedrake_r", "Russ Tedrake", "L", "", "", "MIT",
  "Underactuated robotics; Drake; robot learning \\citep{collins2005efficient,tedrake2010lqr,tedrake2019drake}",
  "Al/Sw", "Open-source simulation and control software for robots",
  "NA", "M", 2010, 6, 7, 9, 8, 9, 8, "cross-listed")
r("kato", "Ichiro Kato", "D", "1925--1994", "", "Waseda University",
  "WABOT-1 full-scale humanoid; WL biped series \\citep{kato1974information,takanishi1985realization}",
  "Hw", "Founded humanoid robotics",
  "AS", "M", 1970, 7, 9, 7, 4, 9, 7)
r("hutter", "Marco Hutter", "L", "", "", "ETH Z\\\"urich",
  "ANYmal quadruped; learned legged locomotion \\citep{hutter2016anymal,hwangbo2019learning,miki2022learning}",
  "Hw/Al", "Legged inspection robots in industry",
  "EU", "M", 2010, 7, 6, 9, 9, 7, 7)
r("davison", "Andrew J. Davison", "L", "", "", "Imperial College London",
  "Real-time monocular SLAM \\citep{davison2007monoslam}",
  "Al", "Visual SLAM in consumer robots and augmented reality",
  "EU", "M", 2000, 7, 7, 9, 6, 7, 8)
r("makino", "Hiroshi Makino", "L", "", "‡", "University of Yamanashi",
  "SCARA arm \\citep{makino2014development}",
  "Hw", "SCARA arms in electronics assembly worldwide",
  "AS", "M", 1970, 8, 8, 6, 9, 5, 6)
r("jacobsen", "Stephen C. Jacobsen", "D", "1940--2016", "", "University of Utah",
  "Utah Arm prosthesis; Utah/MIT dextrous hand; exoskeletons \\citep{jacobsen1982development,jacobsen1986design}",
  "Hw", "Myoelectric prostheses and teleoperated robots",
  "NA", "M", 1980, 7, 7, 7, 9, 7, 8)
r("breazeal", "Cynthia Breazeal", "L", "", "", "MIT",
  "Social robots \\citep{breazeal2002designing}",
  "Hw/Ed", "Social robotics and AI education",
  "NA", "F", 2000, 6, 8, 9, 6, 8, 8)
r("kazerooni", "Homayoon Kazerooni", "L", "", "", "UC Berkeley",
  "Lower-extremity exoskeletons \\citep{kazerooni2005control,zoss2006biomechanical}",
  "Hw", "Medical and industrial exoskeletons",
  "NA", "M", 2000, 7, 7, 8, 9, 6, 7)
r("roth", "Bernard Roth", "L", "", "‡", "Stanford University",
  "Manipulator kinematics and inverse kinematics \\citep{pieper1969kinematics}",
  "Th/Ed", "Kinematics underlying industrial arms",
  "NA", "M", 1970, 6, 8, 8, 5, 9, 9)
r("mataric", "Maja J. Matari\\'c", "L", "", "", "Univ. of Southern California",
  "Behaviour-based multi-robot systems; socially assistive robotics \\citep{mataric1992integration,feilseifer2005defining}",
  "Th/Hw", "Robots supporting therapy for autism, stroke and dementia",
  "NA", "F", 2000, 6, 8, 9, 4, 9, 8)
r("wood", "Robert J. Wood", "L", "", "", "Harvard University",
  "Insect-scale flying robots; pop-up fabrication; soft robots \\citep{wood2008first,ma2013controlled}",
  "Hw", "Micro-fabrication and soft robotics",
  "NA", "M", 2010, 6, 8, 9, 6, 7, 8)
r("bicchi", "Antonio Bicchi", "L", "", "", "Univ. of Pisa; IIT",
  "Variable-impedance actuation; soft synergy hands \\citep{bicchi2004fast,catalano2014adaptive}",
  "Th/Hw", "Soft prosthetic and robotic hands",
  "EU", "M", 2000, 6, 7, 9, 6, 8, 9)
r("floreano", "Dario Floreano", "L", "", "", "EPFL",
  "Evolutionary and aerial robotics \\citep{nolfi2000evolutionary,floreano2015science}",
  "Hw/Al", "Fixed-wing mapping drones",
  "EU", "M", 2000, 6, 7, 9, 8, 8, 7)
r("sheridan", "Thomas B. Sheridan", "L", "", "‡", "MIT",
  "Supervisory control of telerobots; human--automation interaction \\citep{sheridan1978human,sheridan1992telerobotics}",
  "Th", "Levels-of-automation thinking behind teleoperation and autonomy",
  "NA", "M", 1970, 6, 8, 9, 4, 9, 8)
r("clavel", "Reymond Clavel", "L", "", "", "EPFL",
  "Delta parallel robot \\citep{clavel1988delta}",
  "Hw", "High-speed pick-and-place in food, pharma and electronics",
  "EU", "M", 1980, 7, 8, 7, 9, 5, 6)
r("finn", "Chelsea Finn", "L", "", "", "Stanford University",
  "Meta-learning; generalist robot policies \\citep{finn2017model,brohan2023rt2}",
  "Al", "Foundation models for robot manipulation",
  "NA", "F", 2010, 6, 7, 10, 6, 7, 8)
r("gzyang", "Guang-Zhong Yang", "L", "", "", "Imperial College London; Shanghai Jiao Tong Univ.",
  "Medical robotics; founding editor of \\emph{Science Robotics} \\citep{yang2017medical,yang2018grand}",
  "Hw/Ed", "Surgical robotics and community building",
  "EU", "M", 2010, 6, 6, 9, 6, 9, 9)
r("okamura", "Allison M. Okamura", "L", "", "", "Johns Hopkins; Stanford",
  "Haptics; needle steering; growing vine robots \\citep{webster2006nonholonomic,okamura2009haptic,hawkes2017soft}",
  "Hw/Th", "Haptic feedback in surgery; soft growing robots",
  "NA", "F", 2000, 6, 7, 9, 5, 8, 9)
r("slotine_r", "Jean-Jacques E. Slotine", "L", "", "", "MIT",
  "Adaptive and sliding control of manipulators; wave-variable teleoperation \\citep{slotine1987adaptive,niemeyer1991stable}",
  "Th", "Robust robot and teleoperator control",
  "NA", "M", 1980, 6, 8, 9, 5, 8, 7, "cross-listed")
r("jleonard", "John J. Leonard", "L", "", "", "MIT",
  "Simultaneous localisation and mapping; marine robotics \\citep{leonard1991mobile,cadena2016past}",
  "Al/Hw", "Autonomous navigation of marine and road vehicles",
  "NA", "M", 1990, 6, 7, 9, 5, 8, 9)
r("frazzoli_r", "Emilio Frazzoli", "L", "", "", "MIT; ETH Z\\\"urich",
  "Asymptotically optimal sampling-based planning (RRT*); mobility on demand \\citep{karaman2011sampling,pavone2012robotic}",
  "Al", "Autonomous mobility-on-demand services",
  "NA", "M", 2010, 6, 7, 9, 8, 7, 7, "cross-listed")
r("inoue", "Hirochika Inoue", "L", "", "‡", "University of Tokyo",
  "Hand--eye systems; remote-brained and humanoid robots \\citep{inaba2000platform}",
  "Hw/Ed", "Japan's humanoid-robot programme",
  "AS", "M", 1990, 6, 7, 7, 6, 9, 9)
r("nelson", "Bradley J. Nelson", "L", "", "", "ETH Z\\\"urich",
  "Micro- and nano-robotics for medicine \\citep{nelson2010microrobots}",
  "Hw", "Magnetically guided medical microrobots",
  "EU", "M", 2000, 6, 7, 9, 6, 7, 8)
r("riener", "Robert Riener", "L", "", "", "ETH Z\\\"urich",
  "Patient-cooperative gait rehabilitation; Cybathlon \\citep{riener2005patient,riener2016cybathlon}",
  "Hw/Ed", "Robot-assisted gait therapy",
  "EU", "M", 2000, 7, 6, 8, 7, 7, 7)
r("dellaert", "Frank Dellaert", "L", "", "", "Georgia Tech",
  "Factor graphs and smoothing; Monte Carlo localisation \\citep{dellaert1999monte,dellaert2006square,dellaert2017factor}",
  "Al/Sw", "Factor-graph estimation in robots and AR devices",
  "NA", "M", 2000, 6, 7, 9, 7, 7, 7)
r("moravec", "Hans P. Moravec", "L", "", "", "Stanford; Carnegie Mellon",
  "Stanford Cart; occupancy grids \\citep{moravec1983stanford,moravec1985high}",
  "Th/Hw", "Occupancy-grid mapping; vision-guided industrial vehicles",
  "NA", "M", 1980, 6, 8, 8, 7, 6, 7)
r("fukuda", "Toshio Fukuda", "L", "", "", "Nagoya University",
  "Cellular (reconfigurable) and micro/nano robotics \\citep{fukuda1988dynamically}",
  "Th/Hw", "Micro- and nano-manipulation",
  "AS", "M", 1980, 5, 8, 9, 5, 8, 9)
r("mann", "Robert W. Mann", "D", "1924--2006", "", "MIT",
  "Boston Arm myoelectric prosthesis; sensory aids for the blind \\citep{mit2006mann}",
  "Hw/Ed", "Early myoelectric arm; Braille translation technology",
  "NA", "M", 1960, 7, 7, 6, 6, 8, 7)
r("gosselin", "Cl\\'ement Gosselin", "L", "", "", "Universit\\'e Laval",
  "Parallel mechanisms; underactuated hands \\citep{gosselin1990singularity,birglen2008underactuated}",
  "Th/Hw", "Adaptive grippers used in industry",
  "NA", "M", 1990, 6, 6, 9, 8, 7, 7)
r("dh", "Jacques Denavit \\& Richard S. Hartenberg (joint)", "D", "Denavit 1930--2013; Hartenberg deceased", "", "Northwestern University",
  "Denavit--Hartenberg kinematic notation \\citep{denavit1955kinematic,hartenberg1964kinematic}",
  "Th/Ed", "Kinematic convention used in robot controllers and courses",
  "NA", "M", 1950, 6, 8, 9, 5, 8, 5, "joint entry")
r("hebert", "Martial Hebert", "L", "", "", "Carnegie Mellon University",
  "3-D perception for autonomous vehicles \\citep{thorpe1988vision}",
  "Al/Ed", "Perception for field and road robots",
  "NA", "M", 1990, 6, 6, 9, 5, 9, 8)
r("kaelbling", "Leslie Pack Kaelbling", "L", "", "", "MIT",
  "Planning under partial observability; integrated task and motion planning \\citep{kaelbling1998planning,kaelbling2011hierarchical}",
  "Th/Al", "Planning methods for autonomous robots",
  "NA", "F", 1990, 5, 8, 10, 4, 8, 8)
r("arimoto_r", "Suguru Arimoto", "L", "", "‡", "Osaka Univ.; Ritsumeikan Univ.",
  "PD-plus-gravity stability; iterative learning of robot motion \\citep{takegaki1981new,arimoto1984bettering}",
  "Th", "Simple, provably stable control of industrial robots",
  "AS", "M", 1980, 6, 8, 8, 4, 7, 8, "cross-listed")
r("whitney", "Daniel E. Whitney", "L", "", "‡", "MIT; Draper Laboratory",
  "Resolved-motion-rate control; remote-centre compliance \\citep{whitney1969resolved,whitney1982quasi}",
  "Th/Hw", "Compliant assembly devices in manufacturing",
  "NA", "M", 1970, 6, 7, 8, 6, 7, 8, "eligibility: MIT faculty and research staff")
r("grizzle_r", "Jessy W. Grizzle", "L", "", "", "University of Michigan",
  "Hybrid-zero-dynamics walking (MABEL, Cassie) \\citep{westervelt2003hybrid,westervelt2007feedback}",
  "Th/Hw", "Agile bipedal robots",
  "NA", "M", 2000, 5, 8, 9, 5, 8, 8, "cross-listed")
r("koditschek", "Daniel E. Koditschek", "L", "", "", "Univ. of Michigan; Univ. of Pennsylvania",
  "Navigation functions; RHex; templates and anchors \\citep{rimon1992exact,saranli2001rhex,full1999templates}",
  "Th/Hw", "Design principles of legged robots",
  "NA", "M", 1990, 5, 8, 9, 5, 8, 8)
r("siciliano", "Bruno Siciliano", "L", "", "", "University of Naples Federico II",
  "Robot modelling and control; \\emph{Springer Handbook of Robotics} \\citep{siciliano2009robotics,siciliano2016springer}",
  "Th/Ed", "Reference works that structure robotics education",
  "EU", "M", 2000, 5, 6, 10, 4, 10, 9)
r("krebs", "Hermano Igo Krebs", "L", "", "", "MIT",
  "Rehabilitation robots (MIT-Manus/InMotion) \\citep{krebs1998robot,lo2010robot}",
  "Hw", "Robot-assisted stroke therapy",
  "NA", "M", 1990, 7, 6, 8, 7, 6, 6)
r("choset", "Howie Choset", "L", "", "", "Carnegie Mellon University",
  "Snake robots; coverage planning \\citep{choset2001coverage,choset2005principles}",
  "Hw/Al", "Surgical and inspection snake robots",
  "NA", "M", 2000, 6, 6, 8, 7, 8, 7)
r("cutkosky", "Mark R. Cutkosky", "L", "", "", "Stanford University",
  "Grasp taxonomy; bio-inspired adhesion and climbing \\citep{cutkosky1989grasp,kim2008smooth}",
  "Hw", "Grasp design; gecko-inspired adhesives",
  "NA", "M", 1990, 5, 7, 9, 5, 8, 9)
r("thorpe", "Charles E. Thorpe", "L", "", "", "Carnegie Mellon University",
  "Navlab autonomous vehicles \\citep{thorpe1988vision}",
  "Hw/Al", "Early autonomous road vehicles",
  "NA", "M", 1980, 6, 7, 8, 5, 8, 7)
r("veloso", "Manuela M. Veloso", "L", "", "", "Carnegie Mellon University",
  "Multi-robot soccer (RoboCup); symbiotic service robots \\citep{kitano1997robocup,veloso2015cobots}",
  "Al", "Autonomous service robots; robot competitions",
  "NA", "F", 2000, 5, 7, 9, 5, 8, 9)
r("gpratt", "Gill A. Pratt", "L", "", "", "MIT; Olin College",
  "Series elastic actuators \\citep{pratt1995series}",
  "Hw", "Compliant actuators in collaborative and legged robots",
  "NA", "M", 1990, 6, 7, 8, 6, 7, 7)
r("schaal", "Stefan Schaal", "L", "", "", "Univ. of Southern California; MPI",
  "Movement primitives; learning control \\citep{schaal1999imitation,ijspeert2013dynamical}",
  "Al", "Robot learning and industrial robot software",
  "NA", "M", 2000, 5, 7, 10, 6, 7, 7)
r("scaramuzza", "Davide Scaramuzza", "L", "", "", "University of Zurich",
  "Event-based vision; agile vision-based drones \\citep{gallego2022event,kaufmann2023champion}",
  "Al", "Vision-based drone navigation",
  "EU", "M", 2010, 6, 6, 9, 6, 7, 7)
r("spong_r", "Mark W. Spong", "L", "", "", "UIUC; UT Dallas",
  "Elastic-joint and passivity-based robot control; robot-control textbook \\citep{spong1987modeling,spong2006robot}",
  "Th/Ed", "Robot-control practice and education",
  "NA", "M", 1980, 5, 7, 9, 4, 9, 8, "cross-listed")
r("nakamura", "Yoshihiko Nakamura", "L", "", "", "University of Tokyo",
  "Redundancy resolution; humanoid dynamics \\citep{nakamura1987task,nakamura1991advanced}",
  "Th", "Control of redundant manipulators and humanoids",
  "AS", "M", 1980, 5, 7, 9, 4, 8, 9)
r("hutchinson", "Seth Hutchinson", "L", "", "", "UIUC; Georgia Tech",
  "Visual servo control \\citep{hutchinson1996tutorial,chaumette2006visual}",
  "Th/Ed", "Vision-guided robot control",
  "NA", "M", 1990, 5, 7, 9, 4, 9, 8)
r("laschi", "Cecilia Laschi", "L", "", "", "Scuola Superiore Sant'Anna; National Univ. of Singapore",
  "Octopus-inspired soft robotics \\citep{laschi2012soft,laschi2016soft}",
  "Hw", "Founding soft robotics as a field",
  "EU", "F", 2010, 5, 8, 9, 4, 8, 7)
r("billard", "Aude Billard", "L", "", "", "EPFL",
  "Learning from demonstration; dynamical-system motion control \\citep{billard2008robot,khansarizadeh2011learning}",
  "Al", "Teaching robots by demonstration",
  "EU", "F", 2000, 5, 7, 9, 5, 8, 8)
r("dorigo", "Marco Dorigo", "L", "", "", "Universit\\'e Libre de Bruxelles",
  "Swarm intelligence and swarm robotics \\citep{dorigo1996ant,brambilla2013swarm}",
  "Al", "Swarm-engineering methods",
  "EU", "M", 2000, 5, 8, 9, 4, 7, 8)
r("hasada", "H. Harry Asada", "L", "", "", "MIT",
  "Direct-drive arms; robot analysis and design \\citep{asada1983design,asada1986robot}",
  "Hw/Th", "Direct-drive and assistive robot designs",
  "NA", "M", 1980, 5, 7, 8, 6, 8, 8)
r("freudenstein", "Ferdinand Freudenstein", "D", "1926--2006", "", "Columbia University",
  "Kinematic synthesis of mechanisms \\citep{freudenstein1955approximate}",
  "Th/Ed", "Mechanism design underlying robot kinematics",
  "NA", "M", 1950, 5, 8, 8, 3, 9, 8)
r("tardos", "Juan D. Tard\\'os", "L", "", "", "Universidad de Zaragoza",
  "ORB-SLAM \\citep{murartal2015orb}",
  "Al/Sw", "Open-source visual SLAM",
  "EU", "M", 2010, 6, 6, 9, 6, 7, 6)
r("corke", "Peter Corke", "L", "", "", "Queensland Univ. of Technology",
  "Robotics Toolbox; robotics and vision textbook \\citep{corke1996robotics,corke2017robotics}",
  "Sw/Ed", "Global robotics education",
  "OC", "M", 1990, 5, 5, 9, 7, 10, 7)
r("tachi", "Susumu Tachi", "L", "", "", "University of Tokyo",
  "Telexistence; guide-dog robot \\citep{tachi2010telexistence}",
  "Th/Hw", "Telepresence and assistive robotics",
  "AS", "M", 1980, 5, 8, 7, 6, 7, 8)
r("brockett_r", "Roger W. Brockett", "D", "1938--2023", "", "Harvard University",
  "Nonholonomic stabilisation; robot-control theory \\citep{brockett1983asymptotic}",
  "Th", "Theory of wheeled-robot and manipulation control",
  "NA", "M", 1980, 5, 8, 8, 3, 8, 8, "cross-listed")
r("mori", "Masahiro Mori", "D", "1927--2025", "", "Tokyo Institute of Technology",
  "Uncanny valley; robot contests \\citep{mori1970bukimi,mori2012uncanny}",
  "Th/Ed", "Design of humanoid and social robots",
  "AS", "M", 1970, 5, 8, 8, 4, 8, 7)
r("davies", "Brian L. Davies", "L", "", "‡", "Imperial College London",
  "Early active surgical robots (Probot, Acrobot) \\citep{davies1991development}",
  "Hw", "Robot-assisted prostate and orthopaedic surgery",
  "EU", "M", 1990, 6, 7, 7, 7, 6, 6)
r("bekey", "George A. Bekey", "D", "1928--2024", "", "Univ. of Southern California",
  "Biologically inspired autonomous robots; robot ethics \\citep{bekey2005autonomous,lin2012robot}",
  "Th/Ed", "Autonomous-robotics education and ethics",
  "NA", "M", 2000, 5, 7, 8, 4, 9, 9)
r("arkin", "Ronald C. Arkin", "L", "", "", "Georgia Tech",
  "Behaviour-based architectures; ethics of lethal autonomy \\citep{arkin1998behavior,arkin2009governing}",
  "Th", "Ethics of autonomous systems",
  "NA", "M", 1990, 5, 7, 9, 4, 8, 7)
r("canny", "John F. Canny", "L", "", "", "UC Berkeley",
  "Complexity of robot motion planning \\citep{canny1988complexity}",
  "Th/Al", "Theory of motion planning",
  "NA", "M", 1980, 5, 7, 9, 4, 7, 8)
r("sitti", "Metin Sitti", "L", "", "", "Carnegie Mellon; MPI-IS; Ko\\c{c} University",
  "Small-scale medical robots \\citep{sitti2015biomedical}",
  "Hw", "Untethered milli/micro-robots",
  "EU", "M", 2010, 5, 7, 9, 5, 7, 7)
r("ishiguro", "Hiroshi Ishiguro", "L", "", "", "Osaka University",
  "Android robots; human--robot interaction \\citep{kanda2004interactive}",
  "Hw", "Social and teleoperated androids",
  "AS", "M", 2000, 5, 7, 9, 5, 7, 7)
r("ames_r", "Aaron D. Ames", "L", "", "", "Caltech",
  "Bipedal and exoskeleton walking; safety-critical robot control \\citep{ames2017control}",
  "Th/Hw", "Exoskeleton gait and safety filters",
  "NA", "M", 2010, 5, 7, 9, 5, 7, 7, "cross-listed")
r("atkeson", "Christopher G. Atkeson", "L", "", "", "Carnegie Mellon University",
  "Locally weighted learning for robot control \\citep{atkeson1997locally}",
  "Al", "Robot learning",
  "NA", "M", 1990, 5, 7, 9, 4, 8, 7)
r("burdick", "Joel W. Burdick", "L", "", "", "Caltech",
  "Hyper-redundant robots; spinal-cord neuroprostheses \\citep{chirikjian1994modal,harkema2011effect}",
  "Th/Hw", "Epidural stimulation research for paralysis",
  "NA", "M", 2010, 6, 6, 8, 4, 8, 7)
r("howe", "Robert D. Howe", "L", "", "", "Harvard University",
  "Tactile sensing; surgical robotics \\citep{howe1999robotics}",
  "Hw", "Robot hands and surgical robot technology",
  "NA", "M", 1990, 5, 6, 9, 7, 7, 7)
r("nroy", "Nicholas Roy", "L", "", "", "MIT",
  "Planning under uncertainty; drone delivery \\citep{roy2005finding}",
  "Al", "Autonomous aerial delivery",
  "NA", "M", 2000, 5, 6, 9, 7, 7, 7)
r("full", "Robert J. Full", "L", "", "", "UC Berkeley",
  "Biomechanics-inspired robot design \\citep{full1999templates,autumn2000adhesive}",
  "Th", "Bio-inspired legged and climbing robots",
  "NA", "M", 1990, 4, 8, 9, 5, 8, 7)
r("hurst", "Jonathan W. Hurst", "L", "", "", "Oregon State University",
  "Spring-mass bipedal robots (ATRIAS, Cassie) \\citep{hubicki2016atrias}",
  "Hw", "Commercial bipedal robots",
  "NA", "M", 2010, 6, 6, 7, 9, 6, 5)
r("deluca", "Alessandro De Luca", "L", "", "", "Sapienza Univ. of Rome",
  "Flexible robots; collision detection and safe reaction \\citep{deluca2006collision}",
  "Th", "Safety functions of collaborative robots",
  "EU", "M", 2000, 5, 6, 9, 4, 8, 8)
r("ijspeert", "Auke J. Ijspeert", "L", "", "", "EPFL",
  "Central pattern generators; dynamical movement primitives \\citep{ijspeert2007swimming,ijspeert2008central}",
  "Th/Al", "Locomotion control and neuroscience",
  "EU", "M", 2000, 5, 7, 9, 4, 7, 7)
r("pavone", "Marco Pavone", "L", "", "", "Stanford University",
  "Risk-aware autonomy; autonomous mobility on demand \\citep{pavone2012robotic}",
  "Al", "Autonomous vehicles and space robotics",
  "NA", "M", 2010, 5, 6, 9, 6, 7, 7)
r("skim", "Sangbae Kim", "L", "", "", "MIT",
  "Proprioceptive actuation; MIT Cheetah \\citep{seok2015design,katz2019mini}",
  "Hw", "Low-cost dynamic quadrupeds",
  "NA", "M", 2010, 6, 6, 8, 6, 6, 6)
r("dautenhahn", "Kerstin Dautenhahn", "L", "", "", "Univ. of Hertfordshire; Univ. of Waterloo",
  "Social robotics for autism therapy \\citep{dautenhahn2007socially}",
  "Th/Hw", "Robot-assisted therapy for children with autism",
  "EU", "F", 2000, 5, 7, 9, 4, 7, 7)
r("nagpal", "Radhika Nagpal", "L", "", "", "Harvard; Princeton",
  "Programmable self-assembly in robot swarms \\citep{rubenstein2014programmable,werfel2014designing}",
  "Hw/Al", "Swarm-robotics testbeds",
  "NA", "F", 2010, 4, 8, 9, 5, 7, 7)
r("srinivasa", "Siddhartha S. Srinivasa", "L", "", "", "Carnegie Mellon; Univ. of Washington",
  "Manipulation planning; assistive feeding \\citep{srinivasa2010herb}",
  "Al/Hw", "Assistive manipulation",
  "NA", "M", 2010, 5, 6, 9, 5, 7, 7)
r("takanishi", "Atsuo Takanishi", "L", "", "", "Waseda University",
  "WABIAN humanoids \\citep{takanishi1985realization}",
  "Hw", "Humanoid research platforms",
  "AS", "M", 1990, 5, 6, 8, 5, 8, 7)
r("hannaford", "Blake Hannaford", "L", "", "", "University of Washington",
  "Teleoperation and haptics; Raven surgical platform \\citep{hannaford1989design,hannaford2013raven}",
  "Hw", "Open surgical-robotics research platform",
  "NA", "M", 1990, 5, 6, 8, 6, 7, 7)
r("egerstedt_r", "Magnus Egerstedt", "L", "", "", "Georgia Tech; UC Irvine",
  "Remote-access swarm testbed (Robotarium) \\citep{pickem2017robotarium}",
  "Th/Hw", "Open access to multi-robot experiments",
  "NA", "M", 2010, 4, 6, 9, 5, 8, 8, "cross-listed")
r("pfeifer", "Rolf Pfeifer", "L", "", "", "University of Zurich",
  "Embodied intelligence \\citep{pfeifer2006body,pfeifer2007self}",
  "Th/Ed", "Embodiment paradigm in robot design",
  "EU", "M", 1990, 4, 8, 8, 3, 8, 7)
r("sandini", "Giulio Sandini", "L", "", "", "Univ. of Genoa; IIT",
  "iCub open humanoid \\citep{metta2010icub}",
  "Hw/Ed", "Open humanoid platform for cognition research",
  "EU", "M", 2000, 4, 7, 8, 5, 8, 7)
r("murray_r", "Richard M. Murray", "L", "", "", "Caltech",
  "Mathematical robotic manipulation; nonholonomic motion planning \\citep{murray1993nonholonomic,murray1994mathematical}",
  "Th/Ed", "Geometric robotics education",
  "NA", "M", 1990, 5, 6, 9, 4, 9, 7, "cross-listed")
r("sastry_r", "S. Shankar Sastry", "L", "", "", "UC Berkeley",
  "Nonholonomic planning; mathematical robotics; aerial robots \\citep{murray1993nonholonomic,murray1994mathematical}",
  "Th/Ed", "Robotics education and research leadership",
  "NA", "M", 1990, 4, 6, 9, 4, 9, 7, "cross-listed")
r("nleonard_r", "Naomi Ehrich Leonard", "L", "", "", "Princeton University",
  "Coordinated autonomous underwater gliders \\citep{leonard2007collective}",
  "Th/Hw", "Autonomous ocean sampling",
  "NA", "F", 2000, 5, 7, 9, 5, 8, 8, "cross-listed")
r("yoshikawa", "Tsuneo Yoshikawa", "L", "", "‡", "Kyoto University",
  "Manipulability \\citep{yoshikawa1985manipulability}",
  "Th", "Design and control of manipulators",
  "AS", "M", 1980, 4, 7, 9, 3, 7, 8)
r("chatila", "Raja Chatila", "L", "", "", "LAAS-CNRS; Sorbonne University",
  "Robot architectures; consistent world modelling \\citep{chatila1985position}",
  "Th", "Autonomy architectures; robot ethics standards",
  "EU", "M", 1980, 4, 7, 8, 3, 8, 8)
r("asfour", "Tamim Asfour", "L", "", "", "Karlsruhe Institute of Technology",
  "ARMAR humanoid robots \\citep{asfour2006armar}",
  "Hw", "Humanoid household assistants",
  "EU", "M", 2000, 4, 6, 8, 5, 7, 7)
r("lipson", "Hod Lipson", "L", "", "", "Columbia University",
  "Self-modelling and evolutionary robots \\citep{bongard2006resilient}",
  "Hw/Al", "Self-aware machines",
  "NA", "M", 2000, 4, 7, 9, 4, 7, 6)
r("stone", "Peter Stone", "L", "", "", "Univ. of Texas at Austin",
  "Multi-agent learning; robot soccer \\citep{kitano1997robocup}",
  "Al", "Learning in multi-robot teams",
  "NA", "M", 2000, 4, 6, 9, 5, 8, 8)
r("jpeters", "Jan Peters", "L", "", "", "TU Darmstadt",
  "Policy-search reinforcement learning for robots \\citep{kober2013reinforcement}",
  "Al", "Robot reinforcement learning",
  "EU", "M", 2010, 4, 6, 10, 4, 8, 7)
r("waldron", "Kenneth J. Waldron", "U", "", "", "Ohio State; Stanford",
  "Walking machines; mechanism kinematics \\citep{song1989machines}",
  "Th/Hw", "Legged vehicles",
  "NA", "M", 1980, 4, 6, 8, 4, 8, 7)
r("fpark", "Frank C. Park", "L", "", "", "Seoul National University",
  "Lie-group methods in robotics; modern robotics textbook \\citep{lynch2017modern}",
  "Th/Ed", "Geometric robotics education",
  "AS", "M", 1990, 4, 6, 9, 3, 9, 7)
r("junhooh", "Jun-Ho Oh", "L", "", "", "KAIST",
  "HUBO humanoid (DARPA Robotics Challenge winner) \\citep{krotkov2017darpa}",
  "Hw", "Disaster-response humanoids",
  "AS", "M", 2010, 5, 5, 7, 7, 7, 7)
r("bullo_r", "Francesco Bullo", "L", "", "", "UC Santa Barbara",
  "Distributed control of robotic networks \\citep{bullo2009distributed}",
  "Th", "Coordination of robot teams",
  "NA", "M", 2000, 4, 6, 9, 3, 8, 7, "cross-listed")
r("tomlin_r", "Claire J. Tomlin", "L", "", "", "UC Berkeley",
  "Reachability-based safe learning for robots \\citep{fisac2019general}",
  "Th/Al", "Safety of drones and autonomous robots",
  "NA", "F", 2010, 4, 6, 9, 4, 8, 7, "cross-listed")
