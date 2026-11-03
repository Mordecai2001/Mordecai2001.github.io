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
        ("Scholar", "https://scholar.google.com/citations?user=WOMPBOYAAAAJ"),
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
    ("Nov 2026", "2026-11", "Presenting our CIKM 2026 paper on near-optimal greedy site selection in Rome, Italy."),
    ("Sep 2026", "2026-09", 'Preprint <a href="https://arxiv.org/abs/2609.13825">ViperQ</a>, on order-flow patterns for reinforcement learning trading, is on arXiv.'),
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
    {
        "key": "viperq", "kind": "preprint", "featured": False, "year": 2026, "date": "2026-09",
        "title": "ViperQ: Order Flow Pattern Recognition via Auction Market Theory for Reinforcement Learning Trading",
        "authors": ["Asser Moustafa", ME, "Jugal Kalita"],
        "venue": "arXiv 2026",
        "venue_full": "arXiv:2609.13825, 2026",
        "links": [("arXiv", "https://arxiv.org/abs/2609.13825")],
        "thumb": "../assets/thumbs/viperq.jpg",
        "tldr": "Turns auction market theory into a state representation for reinforcement learning "
                "agents that trade on order flow.",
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
        "links": [],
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
    {"key": "itsnds", "kind": "review", "year": 2026, "date": "2026-10",
     "title": "Fast Information-Theoretic Surveillance in Continuous Network Dynamical Systems"},
    {"key": "ras", "kind": "review", "year": 2026, "date": "2026-09",
     "title": "When Can a Reporting Change Be Told Apart from an Epidemic? A Feasibility Test for Surveillance Data"},
    {"key": "episig", "kind": "review", "year": 2026, "date": "2026-07",
     "title": "EpiSig: Path-Signature Controlled Epidemic Forecasting"},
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
