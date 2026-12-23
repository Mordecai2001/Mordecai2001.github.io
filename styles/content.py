"""Site content, shared by every style. Edit facts here, then run build_styles.py."""

ME = "Rares-Mihail Neagu"

PROFILE = {
    "name": ME,
    "role": "PhD Student, Computer Science",
    "org": "University of Iowa",
    "group": ("Computational Epidemiology Group", "https://compepi.cs.uiowa.edu/"),
    "advisor": ("Bijaya Adhikari", "https://homepage.cs.uiowa.edu/~badhikari/"),
    "email": "rneagu@uiowa.edu",
    "photo": "../assets/photo.jpg",
    "statement": "I study when simple greedy algorithms are provably near-optimal, "
                 "and design better ones when they are not.",
    "statement_html": "I study when simple greedy algorithms are <em>provably near-optimal</em>, "
                      "and design better ones when they are not.",
    "links": [
        ("Email", "mailto:rneagu@uiowa.edu"),
        ("Scholar", "https://scholar.google.com/citations?user=WOMPBOYAAAAJ&hl=en"),
        ("GitHub", "https://github.com/Mordecai2001"),
        ("ORCID", "https://orcid.org/0009-0007-7671-405X"),
        ("LinkedIn", "https://www.linkedin.com/in/rares-mihail-neagu/"),
    ],
}

# Paragraphs of the bio, as HTML.
BIO = [
    'I am a PhD student in Computer Science at the University of Iowa, advised by '
    '<a href="https://homepage.cs.uiowa.edu/~badhikari/">Dr. Bijaya Adhikari</a>. '
    'I work on combinatorial optimization and machine learning, with a focus on approximation '
    'guarantees for selection problems on networks.',

    'Many decisions come down to picking a small set out of a very large one: which sensors to place, '
    'which nodes of a graph to merge, which data streams to watch. Greedy algorithms solve these '
    'problems well in practice, but the classical guarantee only covers submodular objectives. '
    'My work extends such guarantees through curvature and weaker forms of submodularity, and '
    'turns them into certificates that bound how far a given solution is from the best one.',

    'My applications so far come from disease surveillance and graph learning. Before Iowa, I earned '
    'a B.S. in Computer Science with a minor in Mathematics from North Central College '
    '(summa cum laude), where I worked on network anomaly detection and financial time series.',
]

INTERESTS = [
    "Submodular and weakly submodular optimization",
    "Curvature and approximation guarantees for greedy",
    "Online optimization and regret",
    "Optimization on graphs and networks",
    "Machine-checked proofs in Lean 4",
]

# (date shown, ISO month for sorting, HTML text)
NEWS = [
    ("Dec 2026", "2026-12", "<em>Fast Information-Theoretic Surveillance in Continuous Network Dynamical Systems</em> accepted to <strong>AAMAS 2027</strong>."),
    ("Dec 2026", "2026-12", 'Our <a href="https://doi.org/10.5194/hess-30-7963-2026">WaterSoftHack cybertraining paper</a> is out in <strong>Hydrology and Earth System Sciences</strong>.'),
    ("Dec 2026", "2026-12", "<em>EpiSig: Path-Signature Controlled Epidemic Forecasting</em> accepted to <strong>AAAI 2027</strong>."),
    ("Dec 2026", "2026-12", 'Preprint <a href="https://arxiv.org/abs/2612.22912">Unified Weakly Modular Function Guarantees</a> is on arXiv.'),
    ("Nov 2026", "2026-11", "Presenting our CIKM 2026 paper on near-optimal greedy site selection in Rome, Italy."),
    ("Aug 2026", "2026-08", "<em>Data-Driven Near-Optimal Regional Epidemic Surveillance</em> accepted to <strong>CIKM 2026</strong>."),
    ("Aug 2026", "2026-08", "Started as a Graduate Research Assistant on a CDC-funded project."),
    ("Jul 2026", "2026-07", 'Instructor at <a href="https://watersofthack.github.io/">WaterSoftHack 2026</a>, an NSF CyberTraining program for water science.'),
    ("May 2026", "2026-05", "<em>Spectral Gap-Driven Coarsening for Dynamic Graph Neural Networks</em> accepted to <strong>KDD 2026</strong>."),
    ("Aug 2025", "2025-08", "Started my PhD at the University of Iowa with Dr. Bijaya Adhikari."),
    ("May 2025", "2025-05", "Graduated summa cum laude from North Central College."),
    ("Jan 2025", "2025-01", "Paper on post-earnings announcement drift published at <strong>IEEE CCWC 2025</strong>."),
    ("Jul 2024", "2024-07", "Our MITA 2024 paper received the <strong>Best Paper Award</strong>."),
    ("Jul 2023", "2023-07", "First paper published at <strong>ACM SNTA 2023</strong>."),
]
NEWS_VISIBLE = 6

# kind: conf, preprint, review. featured: highlighted in styles that support it.
PUBS = [
    {
        "key": "itsnds", "kind": "conf", "featured": True, "year": 2027, "date": "2026-12",
        "title": "Fast Information-Theoretic Surveillance in Continuous Network Dynamical Systems",
        "authors": [ME, "Bijaya Adhikari"],
        "venue": "AAMAS 2027",
        "venue_full": "International Conference on Autonomous Agents and Multiagent Systems (AAMAS 2027), Hanoi, Vietnam",
        "to_appear": True,
        # Accepted 2026-12-21. No public PDF until the camera-ready (due 25 Jan 2027).
        "links": [],
        "thumb": None,
        "tldr": "Chooses a few sensors to estimate a network's aggregate state by greedy mutual "
                "information, with a guarantee set by the correlations between nodes.",
    },
    {
        "key": "episig", "kind": "conf", "featured": True, "year": 2027, "date": "2026-12",
        "title": "EpiSig: Path-Signature Controlled Epidemic Forecasting",
        "authors": [ME, "Philip M. Polgreen", "Bijaya Adhikari"],
        "venue": "AAAI 2027",
        "venue_full": "AAAI Conference on Artificial Intelligence (AAAI 2027)",
        "to_appear": True,
        # Hosted here (see HOSTED below): not public anywhere else yet. The signed AAAI form
        # allows posting on the author's own web page with the AAAI copyright and source shown.
        "links": [("Paper", "/files/papers/episig-aaai2027.pdf"),
                  ("Supplement", "/files/papers/episig-aaai2027-supplement.pdf"),
                  ("Code", "https://github.com/Mordecai2001/episig")],
        "thumb": None,
        "tldr": "Learns the parameters of a mechanistic SIRS model from path-signature features of "
                "incidence data and forecasts influenza across U.S. regions.",
    },
    {
        # A journal article. kind "conf" is the generic "published" kind here, so the live page
        # prints "Published in <journal>, 2026." Open access (CC BY 4.0), so the DOI is enough.
        "key": "hess", "kind": "conf", "featured": False, "year": 2026, "date": "2026-12",
        "title": "WaterSoftHack Cybertraining: Reproducible Data Science, Machine Learning, and Cloud "
                 "and Edge Computing Training for Collaborative Water Science Research",
        "authors": ["Krishna Panthi", "Vidya Samadi", "Nima Zafarmomen", "Mostafa Saberian",
                    "Adarsha Neupane", "Carlos Erazo Ramirez", ME, "Bijaya Adhikari",
                    "Anthony Castronova", "Ibrahim Demir"],
        "venue": "HESS 2026",
        "venue_full": "Hydrology and Earth System Sciences, vol. 30, no. 24",
        "links": [("Paper", "https://doi.org/10.5194/hess-30-7963-2026")],
        "thumb": None,
        "tldr": "Reports the NSF WaterSoftHack cybertraining program in data science, machine learning, "
                "and cloud and edge computing for water scientists.",
    },
    {
        "key": "cikm", "kind": "conf", "featured": True, "year": 2026, "date": "2026-08",
        "title": "Data-Driven Near-Optimal Regional Epidemic Surveillance",
        "authors": [ME, "Jeffrey Keithley", "Xin Zan", "Sriram Pemmaraju", "Bijaya Adhikari"],
        "venue": "CIKM 2026",
        "venue_full": "ACM International Conference on Information and Knowledge Management (CIKM 2026), Rome, Italy",
        "links": [("Paper", "https://doi.org/10.1145/3799682.3841066"),
                  ("Code", "https://github.com/Mordecai2001/near-optimal-surveillance")],
        "thumb": "../assets/thumbs/cikm.jpg",
        "tldr": "Casts site selection on mobility networks as monotone set-function maximization and gives "
                "a curvature-aware greedy algorithm with a constant-factor guarantee.",
    },
    {
        "key": "kdd", "kind": "conf", "featured": True, "year": 2026, "date": "2026-05",
        "title": "Spectral Gap-Driven Coarsening for Dynamic Graph Neural Networks",
        "authors": ["Hieu Vu", ME, "Bijaya Adhikari"],
        "venue": "KDD 2026",
        "venue_full": "ACM SIGKDD Conference on Knowledge Discovery and Data Mining (KDD 2026), Jeju, South Korea",
        "links": [("Paper", "https://doi.org/10.1145/3770855.3818105")],
        "thumb": "../assets/thumbs/kdd.jpg",
        "tldr": "Poses graph coarsening as an optimization problem: choose node merges that keep the "
                "Laplacian spectral gap large, scored with matrix perturbation theory.",
    },
    # ViperQ (arXiv:2609.13825) removed 2026-12-18 to match the CV (user's request).
    {
        "key": "wmf", "kind": "preprint", "featured": False, "year": 2026, "date": "2026-12",
        "title": "Unified Weakly Modular Function Guarantees",
        "authors": [ME, "Sriram Pemmaraju", "Bijaya Adhikari"],
        "venue": "arXiv 2026",
        "venue_full": "arXiv:2612.22912",
        "links": [("arXiv", "https://arxiv.org/abs/2612.22912")],
        "thumb": None,
        "tldr": "Batch greedy attains (1/alpha)(1 - e^{-alpha gamma eta}) of the optimum, which recovers "
                "optimality on modular functions.",
    },
    {
        "key": "ccwc", "kind": "conf", "featured": False, "year": 2025, "date": "2025-01",
        "title": "Multifractal Predictive Modeling of Post-Earnings Announcement Drift",
        "authors": ["Nnamdi Nwanze", ME, "Asser Nasser Moustafa"],
        "venue": "CCWC 2025",
        "venue_full": "IEEE Annual Computing and Communication Workshop and Conference (CCWC 2025), Las Vegas, NV",
        "links": [("Paper", "https://doi.org/10.1109/CCWC62904.2025.10903883")],
        "thumb": "../assets/thumbs/ccwc.jpg",
        "tldr": "Uses the multifractal structure of price series to predict how stocks drift after "
                "earnings announcements.",
    },
    {
        "key": "mita", "kind": "conf", "featured": False, "year": 2024, "date": "2024-07",
        "title": "Unsupervised Learning Model for Network Anomaly Detection Using an Imbalanced Dataset",
        "authors": ["Donghwoon Kwon", ME, "Kiko Onishi", "Aryan Shah", "Jeong-Tak Ryu"],
        "venue": "MITA 2024",
        "venue_full": "International Conference on Multimedia Information Technology and Applications (MITA 2024)",
        # Paper OA-1 in the public MITA 2024 proceedings (Google Drive, linked from
        # sites.google.com/view/kmmsmita2024), checked 2026-12-18.
        "links": [("Paper", "https://drive.google.com/file/d/1J-39QDqGNW9gY-8i87QH77YQgpGkera6/view")],
        "award": "Best Paper Award",
        "thumb": "../assets/thumbs/mita.jpg",
        "tldr": "An autoencoder detects network attacks on the imbalanced HIKARI-2021 dataset with a "
                "93.71% weighted F1 score.",
    },
    {
        "key": "snta", "kind": "conf", "featured": False, "year": 2023, "date": "2023-07",
        "title": "Evaluating Unbalanced Network Data for Attack Detection",
        "authors": ["Donghwoon Kwon", ME, "Prem Rasakonda", "Jeong Tak Ryu", "Jinoh Kim"],
        "venue": "SNTA 2023",
        "venue_full": "ACM Workshop on Systems and Network Telemetry and Analytics (SNTA 2023)",
        "links": [("Paper", "https://doi.org/10.1145/3589012.3594898")],
        "thumb": "../assets/thumbs/snta.jpg",
        "tldr": "Measures how class imbalance in network traffic data changes what attack detectors learn.",
    },
    # Under review: title only, no venue (double-blind). None at the moment: the IAAI paper was
    # rejected 2026-11-20, and EpiSig and the AAMAS paper were accepted.
]

# ---------------------------------------------------------------------------
# Academic style (after Jeff Keithley's AcademicPages site), added 2026-12-18.
# ---------------------------------------------------------------------------
AFFILIATION = ("PhD Student, University of Iowa, Computer Science Department, "
               "Computational Epidemiology Research Group")
LOCATION = "Iowa City, Iowa"

# The Bio is the CV's Summary of Qualifications (cv/full_cv/cv.tex), as on Jeff's site.
BIO_ACADEMIC = (
    'I am a PhD student in Computer Science at the University of Iowa, advised by '
    '<a href="https://homepage.cs.uiowa.edu/~badhikari/">Dr. Bijaya Adhikari</a> in the '
    '<a href="https://compepi.cs.uiowa.edu/">Computational Epidemiology research group</a>. '
    'I also work closely with '
    '<a href="https://cs.uiowa.edu/people/sriram-pemmaraju">Dr. Sriram Pemmaraju</a>. '
    'My research builds optimization and machine learning methods with provable guarantees and '
    'applies them to scientific data. My core question is when simple greedy algorithms are '
    'provably near-optimal, and I answer it through curvature and weak submodularity. On the '
    'application side, I built an epidemic forecaster that learns the parameters of a mechanistic '
    'SIRS model from path-signature features of incidence data (AAAI 2027). I also designed '
    'surveillance site selection on human mobility networks with a near-optimality guarantee '
    '(CIKM 2026), and sensor placement for networked dynamical systems by conditional mutual '
    'information (AAMAS 2027). Since August 2026 I have been a Graduate Research Assistant on a '
    'CDC-funded project. Before graduate school I worked on network anomaly detection and financial '
    'time series. I want to learn how machine learning can calibrate large simulation models and '
    'quantify their uncertainty, so that scientific and public health decisions rest on models we '
    'can trust.'
)

# (title, link, date shown, kind and venue line, optional one-line description)
TALKS = [
    ("Data-Driven Near-Optimal Regional Epidemic Surveillance",
     "https://doi.org/10.1145/3799682.3841066",
     "November 10, 2026",
     "Poster, ACM CIKM 2026, Rome, Italy",
     "Greedy selection of surveillance sites on human mobility networks with a near-optimality guarantee."),
    ("Cloud, Edge, and Hybrid Computing for Water Science",
     "https://watersofthack.github.io/",
     "July 21 to 23, 2026",
     "Workshops, WaterSoftHack 2026 (NSF CyberTraining Program), online",
     "Three hands-on sessions on a shared JupyterHub on NSF Jetstream2, built around a flood early-warning system."),
]

# Public copy of the CV (no in-preparation titles, no venue for double-blind work).
CV_FILE = "files/Rares-Mihail_Neagu_CV.pdf"

# Papers hosted on this site because no public copy exists elsewhere (2026-12-18).
# (source, relative to D:/work/phd; served path). build_styles.py copies them.
# CCWC 2025 is NOT here: IEEE allows only the accepted manuscript, and the local Overleaf
# source (MMPEAD) is an Oct 2024 draft that differs from the published paper.
HOSTED = [
    ("projects/first-author/ACCEPTED/episig/aaai/camera_ready/paper.pdf",
     "files/papers/episig-aaai2027.pdf"),
    ("projects/first-author/ACCEPTED/episig/aaai/camera_ready/supplement.pdf",
     "files/papers/episig-aaai2027-supplement.pdf"),
]

TEACHING = [
    {"title": "Instructor", "org": "WaterSoftHack 2026 (NSF CyberTraining)", "url": "https://watersofthack.github.io/",
     "when": "Summer 2026", "start": "2026-07",
     "text": "Taught hands-on sessions on cloud, edge, and hybrid computing for water science on NSF Jetstream2 and JupyterHub."},
    {"title": "Graduate Teaching Assistant", "org": "Department of Computer Science, University of Iowa", "url": None,
     "when": "Aug 2025 to May 2026", "start": "2025-08",
     "text": "Led weekly seminars on algorithmic problem solving for more than 75 undergraduates."},
]

EXPERIENCE = [
    {"title": "Graduate Research Assistant", "org": "University of Iowa", "when": "Aug 2026 to present", "start": "2026-08",
     "text": "Optimization and learning methods for data-driven surveillance (CDC-funded)."},
    {"title": "Software and Financial Engineering Researcher", "org": "North Central College", "when": "May 2024 to Jan 2025", "start": "2024-05",
     "text": "Studied post-earnings announcement drift across more than 10,000 S&amp;P 500 earnings events."},
    {"title": "AI and Cybersecurity Research Assistant", "org": "North Central College", "when": "Jan 2023 to Jan 2024", "start": "2023-01",
     "text": "Led an undergraduate team on network anomaly detection with the HIKARI-2021 dataset."},
]

EDUCATION = [
    {"title": "Ph.D. in Computer Science", "org": "University of Iowa", "when": "2025 to present",
     "text": "Advisor: Dr. Bijaya Adhikari"},
    {"title": "B.S. in Computer Science, Mathematics minor", "org": "North Central College", "when": "2021 to 2025",
     "text": "Summa cum laude"},
]

SERVICE = [
    "Subreviewer, The ACM Web Conference (WWW 2026)",
    "Best Paper Award, MITA 2024",
    "Summa cum laude, North Central College, 2025",
]

UPDATED = "November 2026"
