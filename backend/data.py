from models import (
    AboutData,
    CertificationItem,
    ContactData,
    ContactLink,
    EducationItem,
    ExperienceItem,
    FloatingChip,
    HeroData,
    NavItem,
    PortfolioResponse,
    ProjectItem,
    ProjectStat,
    RepoHighlight,
    SkillItem,
)

GITHUB_PROFILE_URL = "https://github.com/HafisHazz"

PORTFOLIO_DATA = PortfolioResponse(
    nav=[
        NavItem(label="About", href="#about"),
        NavItem(label="Skills", href="#sv"),
        NavItem(label="Experience", href="#exp"),
        NavItem(label="Projects", href="#pr"),
        NavItem(label="Contact", href="#ct"),
    ],
    hero=HeroData(
        title="Hafis Mohamed -- Data Analyst",
        greeting="Hi, i'm hafis",
        tagline="data analyst delivering accurate, data-driven business insights",
        cta_label="Contact Me",
        cta_href="#ct",
        github_url=GITHUB_PROFILE_URL,
        photo_src="c pic-clean.png",
        photo_alt="Portrait of Hafis Mohamed",
        chips=[
            FloatingChip(label="Power BI", left="6%", top="38%"),
            FloatingChip(
                label="SQL & Python",
                right="6%",
                top="52%",
                animation_delay="-2s",
            ),
        ],
    ),
    marquee_skills=[
        "Power BI",
        "SQL",
        "Python",
        "FastAPI",
        "Tableau",
        "DAX",
        "Power Query",
        "Pandas",
        "NumPy",
        "SQLite",
        "MySQL",
        "Excel",
        "Star Schema",
        "ETL",
        "RFM Analysis",
        "Hypothesis Testing",
        "Generative AI",
        "RAG & LangChain",
        "Amazon Bedrock",
        "AWS Cloud",
        "Cybersecurity",
        "n8n Automation",
        "Laravel",
        "REST APIs",
    ],
    about=AboutData(
        heading="About me",
        bio=(
            "Dedicated and detail-oriented Data Analyst with 2 years of experience "
            "in software development and relational database management, backed by "
            "13+ open-source repositories on GitHub spanning data analytics, AI/BI "
            "engineering, cybersecurity threat scanning, IT operations, and full-stack "
            "web applications. Experienced in data cleaning, ETL pipelines, star-schema "
            "modeling, KPI development, statistical hypothesis testing, and interactive "
            "dashboard design with Power BI, DAX, Power Query, and Tableau. Proficient "
            "in SQL (CTEs, window functions, joins), Python (Pandas, NumPy, FastAPI), "
            "Generative AI (RAG, LangChain, Amazon Bedrock), and cloud/security "
            "fundamentals. Credentialed across IBM, Google, Microsoft, Meta, and AWS "
            "Professional Certificates in Data Analytics, Power BI, AI Engineering, "
            "Cybersecurity, and Cloud Architecture."
        ),
        cta_label="Contact Me",
        cta_href="#ct",
        bar_heights=[45, 75, 55, 100],
    ),
    skills=[
        SkillItem(
            number="01",
            title="BI & Data Visualization",
            description=(
                "Power BI (PL-300 Prep), Tableau, DAX, Power Query, Power Pivot, "
                "Interactive HTML BI Dashboards, Star Schema Modeling, Data "
                "Storytelling, Drill-Through Reports, Slicers."
            ),
        ),
        SkillItem(
            number="02",
            title="Programming, APIs & Databases",
            description=(
                "Python (Pandas, NumPy, FastAPI, Pydantic v2, Audio DSP), SQL "
                "(CTEs, Window Functions, RANK, LAG, NTILE, Joins, Query "
                "Optimization), SQLite, MySQL, Jupyter Notebooks."
            ),
        ),
        SkillItem(
            number="03",
            title="Data & Statistical Analysis",
            description=(
                "Automated ETL Pipelines, Data Quality Auditing, Exploratory Data "
                "Analysis (EDA), RFM Segmentation, Cohort Retention, Tukey IQR "
                "Outlier Filtering, Welch's t-test, Pearson Correlation, Hypothesis "
                "Testing, KPI Development."
            ),
        ),
        SkillItem(
            number="04",
            title="Generative AI, LLMs & Agents",
            description=(
                "Generative AI Engineering, RAG & LangChain, Amazon Bedrock AI "
                "Agents, Prompt Engineering, LLM Fine-Tuning, NL-to-SQL Copilots, "
                "AI Workflow Automation (n8n, Make.com, DeepSeek)."
            ),
        ),
        SkillItem(
            number="05",
            title="Cloud & DevOps",
            description=(
                "AWS Cloud Solutions Architecture, Data Lakes on AWS, Serverless "
                "Python Automation on AWS, Google Cloud Generative AI, Docker, "
                "Git & GitHub."
            ),
        ),
        SkillItem(
            number="06",
            title="Cybersecurity & Threat Analysis",
            description=(
                "SIEM Log Triage (MITRE ATT&CK), Phishing URL & Email Spoofing "
                "Analysis (SPF, DKIM, DMARC), HTTP Security Header Auditing (HSTS, "
                "CSP), SHA-256 Integrity Verification, Linux & Network Security."
            ),
        ),
        SkillItem(
            number="07",
            title="IT Support & Operations",
            description=(
                "ITIL SLA Auditing (P1-P4), Endpoint Diagnostics (DNS, TCP, TLS "
                "Certificate Checks), Hardware Asset & Warranty Tracking, L1/L2 "
                "Runbooks, Troubleshooting & Incident Triage."
            ),
        ),
        SkillItem(
            number="08",
            title="Excel & Business Analysis",
            description=(
                "PivotTables, Power Query, XLOOKUP, Data Validation, Process "
                "Modeling (Visio), Power Platform, Requirement Gathering, "
                "Stakeholder Reporting, Agile & Project Management (CAPM Prep)."
            ),
        ),
        SkillItem(
            number="09",
            title="Full-Stack Web Development",
            description=(
                "PHP 8.3 (OOP, PDO), Laravel MVC, Eloquent ORM, Blade UI, "
                "Vue.js, React + Vite, Bearer-Token RBAC, RESTful JSON APIs, "
                "PHPUnit & Pytest."
            ),
        ),
        SkillItem(
            number="10",
            title="Tools & Platforms",
            description=(
                "Git, GitHub, VS Code, Postman, Docker, Power BI Service, "
                "Microsoft Office, n8n."
            ),
        ),
        SkillItem(
            number="11",
            title="Soft Skills",
            description=(
                "Analytical Thinking, Business Problem Solving, Data-Driven "
                "Decision-Making, Attention to Detail, Team Collaboration, "
                "Adaptability."
            ),
        ),
    ],
    experience=[
        ExperienceItem(
            role="PHP Laravel Developer (Junior Developer)",
            company="Ucpro",
            period="Mar 2024 - Apr 2026",
            location="Remote, Bengaluru, Karnataka",
            summary="2 years of PHP and Laravel experience",
            highlights=[
                "Reduced login-related errors by 80% by engineering secure authentication, authorization, and user-management workflows in PHP and Laravel using middleware, form request validation, and role-based access control.",
                "Delivered a full-stack e-commerce web application by integrating a Laravel backend with a Vue.js frontend in a collaborative Agile team, covering product catalog, cart, checkout, and order management modules.",
                "Ensured reliable data flow between the database and the application by building and maintaining backend components using Laravel MVC architecture, Eloquent ORM, and RESTful APIs.",
                "Improved data integrity and query performance by designing MySQL schemas, writing migrations and seeders, defining Eloquent relationships, and optimizing SQL queries.",
                "Accelerated frontend-backend integration by developing JSON REST APIs and validating endpoints with Postman and API testing.",
                "Supported application features and reporting needs by querying, validating, and cleaning relational data using Eloquent ORM and SQL.",
                "Improved code quality and release reliability by debugging production issues, performing code reviews, and managing source control with Git and GitHub.",
                "Translated business requirements into working features by collaborating with designers, QA, and product stakeholders in sprint planning and Agile stand-ups.",
            ],
        )
    ],
    projects=[
        ProjectItem(
            number="01",
            category="Python, SQLite Star Schema, SQL CTEs, RFM",
            title="Retail Sales & RFM Customer Analytics",
            repo_url=f"{GITHUB_PROFILE_URL}/retail-sales-rfm-analytics",
            stat=ProjectStat(
                value="1,670+",
                label="retail transactions ETL-audited into a SQLite star schema with RFM & cohort retention",
            ),
            highlights=[
                "Built an automated Python ETL pipeline deduplicating order lines, filtering returns/nulls, normalizing mixed date formats, and loading a SQLite star schema (dim_customers, dim_products, dim_date, fact_sales).",
                "Implemented SQL CTE and window-function analytics (LAG, RANK, NTILE) alongside Pareto category share and quarterly cohort retention.",
                "Rendered an interactive executive HTML BI dashboard and data quality audit report with end-to-end automated unit tests.",
            ],
            tags=["Star Schema", "SQL Window Functions", "RFM & Cohorts"],
            chart_data=[45, 72, 60, 92, 68, 84, 78],
        ),
        ProjectItem(
            number="02",
            category="Python, SQL, Welch t-test, Pearson r",
            title="UAE Real Estate Market & Rental Yield Analytics",
            repo_url=f"{GITHUB_PROFILE_URL}/uae-real-estate-market-analysis",
            stat=ProjectStat(
                value="2,100+",
                label="UAE property listings analyzed across 4 emirates with IQR filtering & hypothesis testing",
            ),
            highlights=[
                "Cleaned and analyzed 2,100+ listings across Abu Dhabi, Dubai, Sharjah, and Ajman using Tukey 1.5*IQR outlier filtering to benchmark rental yields and demand-tier valuation gaps.",
                "Conducted Welch's two-sample t-test and Pearson correlation modeling to quantify statistically significant waterfront AED/sq.ft. premiums.",
                "Built SQL yield percentile queries (PERCENT_RANK, RANK OVER PARTITION BY emirate) and an emirate-filterable HTML BI dashboard.",
            ],
            tags=["Hypothesis Testing", "SQL Percentiles", "UAE Market"],
            chart_data=[48, 60, 72, 68, 84, 90, 96],
        ),
        ProjectItem(
            number="03",
            category="Python, SQLite Joins & CTEs, Credit Risk KPIs",
            title="Banking Loan Default Risk Analytics",
            repo_url=f"{GITHUB_PROFILE_URL}/banking-loan-risk-analytics",
            stat=ProjectStat(
                value="1,500+",
                label="borrower loan applications segmented across Prime, Near-Prime & Subprime credit tiers",
            ),
            highlights=[
                "Evaluated 1,500+ borrower loan applications across credit tiers, income bands, debt-to-income (DTI) ratios, and loan purposes using SQLite joins and CTEs.",
                "Quantified default-rate spreads and exposure-at-default metrics across borrower risk segments to support credit underwriting decisions.",
                "Delivered an interactive HTML BI risk dashboard backed by automated pipeline unit tests.",
            ],
            tags=["SQL Joins & CTEs", "Credit Risk KPIs", "BI Dashboard"],
            chart_data=[34, 46, 58, 76, 84, 91, 65],
        ),
        ProjectItem(
            number="04",
            category="Python, FastAPI, Pydantic v2, SQLite",
            title="Customer Churn & Retention Analytics App",
            repo_url=f"{GITHUB_PROFILE_URL}/fastapi-churn-analytics-app",
            stat=ProjectStat(
                value="4 APIs",
                label="live churn-risk simulator, tenure cohorts & filterable account risk watchlists",
            ),
            highlights=[
                "Developed a full-stack FastAPI + SQLite analytics web app exposing /api/overview, /api/cohorts, /api/customers, and POST /api/predict-risk endpoints.",
                "Built an interactive dashboard visualizing MRR at risk, contract/support-ticket churn drivers, and a real-time churn scoring simulator.",
                "Verified REST API contracts and edge cases with a full FastAPI TestClient pytest suite.",
            ],
            tags=["FastAPI", "Cohort Retention", "Risk Simulator"],
            chart_data=[80, 66, 58, 49, 41, 35, 22],
        ),
        ProjectItem(
            number="05",
            category="Python, FastAPI, CSV Auto-Profiler, NL-to-Chart",
            title="AI BI Dashboard Studio",
            repo_url=f"{GITHUB_PROFILE_URL}/ai-bi-dashboard-studio",
            stat=ProjectStat(
                value="1-Click",
                label="auto-profiled CSV schemas, KPI recommendations & standalone HTML export",
            ),
            highlights=[
                "Engineered self-service BI dashboard software that auto-profiles uploaded CSV schemas (numeric, categorical, date) and flags missing values.",
                "Built a natural-language prompt-to-chart query engine recommending starter KPIs and visualizations.",
                "Added one-click standalone HTML executive dashboard export for offline stakeholder sharing.",
            ],
            tags=["Self-Service BI", "NL-to-Chart", "FastAPI"],
            chart_data=[38, 55, 70, 64, 86, 92, 95],
        ),
        ProjectItem(
            number="06",
            category="Python, FastAPI, SQLite, NL-to-SQL",
            title="AI SQL Insights Copilot",
            repo_url=f"{GITHUB_PROFILE_URL}/ai-sql-insights-copilot",
            stat=ProjectStat(
                value="Read-Only",
                label="SQL validation guard translating plain-English questions into safe SQL & insights",
            ),
            highlights=[
                "Created an AI NL-to-SQL & Insights Copilot translating plain-English business and IT support SLA questions into executable SQLite queries.",
                "Enforced a strict read-only SQL validation guard blocking multi-statement injection and destructive keywords (DROP, DELETE, UPDATE, ALTER).",
                "Generated automated executive narrative summaries directly from query result sets.",
            ],
            tags=["NL-to-SQL", "SQL Guard", "Executive Insights"],
            chart_data=[42, 58, 71, 79, 85, 90, 94],
        ),
        ProjectItem(
            number="07",
            category="Python, FastAPI, Audio DSP (F0), SRT Lip-Sync",
            title="AI Voice Cloning & Dubbing Studio",
            repo_url=f"{GITHUB_PROFILE_URL}/ai-voice-dubbing-studio",
            stat=ProjectStat(
                value="6 Langs",
                label="speaker F0 pitch/timbre fingerprinting, SRT alignment & formant preview synthesis",
            ),
            highlights=[
                "Engineered a FastAPI audio studio extracting speaker pitch (F0 Hz), RMS energy, and timbre fingerprints from 16-bit PCM .wav samples.",
                "Built an SRT lip-sync aligner adapting dialogue across 6 languages with speech-rate fit metrics and phase-continuous formant preview synthesis.",
                "Architected pluggable ElevenLabs and XTTS-v2 synthesis adapters for production voice cloning workflows.",
            ],
            tags=["Audio DSP", "SRT Alignment", "GenAI Adapters"],
            chart_data=[35, 52, 68, 82, 74, 88, 91],
        ),
        ProjectItem(
            number="08",
            category="Python, FastAPI, SIEM Logs, MITRE ATT&CK",
            title="Cyber SOC Threat Scanner",
            repo_url=f"{GITHUB_PROFILE_URL}/cyber-soc-threat-scanner",
            stat=ProjectStat(
                value="MITRE",
                label="SIEM brute-force, SQLi, XSS & path-traversal detection with header grading",
            ),
            highlights=[
                "Built a SOC threat scanner parsing auth and web access logs to flag SSH brute-force bursts (T1110), SQL injection (T1190), XSS (T1059.007), and path traversal (T1083).",
                "Implemented HTTP security header grading (HSTS, CSP, X-Frame-Options) and password entropy auditing.",
                "Added SHA-256 baseline file integrity verification for endpoint tamper detection.",
            ],
            tags=["SIEM Analysis", "MITRE ATT&CK", "Header Audit"],
            chart_data=[40, 62, 75, 88, 70, 84, 92],
        ),
        ProjectItem(
            number="09",
            category="Python, FastAPI, SPF/DKIM/DMARC, Threat Scoring",
            title="Phishing URL & Email Threat Analyzer",
            repo_url=f"{GITHUB_PROFILE_URL}/phishing-url-email-analyzer",
            stat=ProjectStat(
                value="DMARC",
                label="homoglyph URL scoring, header spoofing detection & attachment risk triage",
            ),
            highlights=[
                "Developed a phishing triage app scoring suspicious URLs for raw IP hosts, punycode (xn--) homoglyphs, credential-lure patterns, and risky TLDs.",
                "Automated From vs Reply-To/Return-Path spoofing checks and SPF/DKIM/DMARC authentication failure parsing.",
                "Flagged high-risk email attachments and social-engineering urgency indicators.",
            ],
            tags=["Phishing Triage", "SPF/DKIM/DMARC", "Threat Scoring"],
            chart_data=[36, 54, 67, 81, 76, 89, 93],
        ),
        ProjectItem(
            number="10",
            category="PHP 8.3, Laravel MVC, Eloquent ORM, PHPUnit",
            title="Laravel IT Helpdesk & Asset Portal",
            repo_url=f"{GITHUB_PROFILE_URL}/laravel-it-helpdesk-portal",
            stat=ProjectStat(
                value="ITIL SLA",
                label="relational asset/ticket workflows, Form Request validation & PHPUnit feature tests",
            ),
            highlights=[
                "Engineered a full-stack Laravel MVC IT Helpdesk & Asset Management Portal with relational migrations (users, it_assets, tickets, ticket_comments).",
                "Implemented Form Request validation, automatic SLA due-date tracking, and Blade UI alongside JSON REST APIs.",
                "Verified ticket lifecycle and API behavior using automated PHPUnit feature tests.",
            ],
            tags=["Laravel MVC", "Eloquent ORM", "PHPUnit"],
            chart_data=[44, 59, 68, 77, 83, 89, 95],
        ),
    ],
    more_repos=[
        RepoHighlight(
            name="php-ecommerce-rbac-api",
            category="PHP 8.3 OOP · SQLite PDO",
            summary="E-Commerce REST API with password-hashed auth, Bearer-token RBAC (admin vs customer), and ACID transactional checkout.",
            repo_url=f"{GITHUB_PROFILE_URL}/php-ecommerce-rbac-api",
        ),
        RepoHighlight(
            name="it-support-diagnostics-toolkit",
            category="Python CLI · Networking & TLS",
            summary="Cross-platform IT support CLI for disk/CPU health audits, DNS latency & TCP port probes, TLS expiry checks, and log triage.",
            repo_url=f"{GITHUB_PROFILE_URL}/it-support-diagnostics-toolkit",
        ),
        RepoHighlight(
            name="it-asset-knowledge-base-cli",
            category="Python · SQLite · ITIL",
            summary="IT Operations & Knowledge Base portal tracking hardware warranties, P1-P4 ITIL SLA compliance, and searchable L1/L2 runbooks.",
            repo_url=f"{GITHUB_PROFILE_URL}/it-asset-knowledge-base-cli",
        ),
        RepoHighlight(
            name="EmotionDetection",
            category="Python · Computer Vision",
            summary="Facial emotion recognition project built with Python computer vision pipelines.",
            repo_url=f"{GITHUB_PROFILE_URL}/EmotionDetection",
        ),
    ],
    github_profile_url=GITHUB_PROFILE_URL,
    education=[
        EducationItem(
            degree="Bachelor of Technology (B.Tech), Information Technology",
            institution="MES College of Engineering, Kuttippuram (APJ Abdul Kalam Technological University)",
            year="2023",
        )
    ],
    certifications=[
        CertificationItem(
            title="IBM Data Analyst Professional Certificate",
            issuer="IBM · Coursera",
            year="2026",
            category="Data & BI",
        ),
        CertificationItem(
            title="Google Data Analytics Professional Certificate",
            issuer="Google · Coursera",
            year="2026",
            category="Data & BI",
        ),
        CertificationItem(
            title="Google Advanced Data Analytics Professional Certificate",
            issuer="Google · Coursera",
            year="2026",
            category="Data & BI",
        ),
        CertificationItem(
            title="Microsoft Power BI Data Analyst Professional Certificate (PL-300 Prep)",
            issuer="Microsoft · Coursera",
            year="2026",
            category="Data & BI",
        ),
        CertificationItem(
            title="Meta Data Analyst Professional Certificate",
            issuer="Meta · Coursera",
            year="2026",
            category="Data & BI",
        ),
        CertificationItem(
            title="IBM Business Analyst Professional Certificate",
            issuer="IBM · Coursera",
            year="2026",
            category="Business & BI",
        ),
        CertificationItem(
            title="Microsoft Business Analyst Professional Certificate",
            issuer="Microsoft · Coursera",
            year="2026",
            category="Business & BI",
        ),
        CertificationItem(
            title="IBM Generative AI Engineering Professional Certificate",
            issuer="IBM · Coursera",
            year="2026",
            category="AI & GenAI",
        ),
        CertificationItem(
            title="IBM AI Developer Professional Certificate",
            issuer="IBM · Coursera",
            year="2026",
            category="AI & GenAI",
        ),
        CertificationItem(
            title="AWS Generative AI & AI Agents with Amazon Bedrock",
            issuer="AWS · Coursera",
            year="2026",
            category="AI & GenAI",
        ),
        CertificationItem(
            title="Google Cloud Generative AI Leader Professional Certificate",
            issuer="Google Cloud · Coursera",
            year="2026",
            category="AI & GenAI",
        ),
        CertificationItem(
            title="IBM AI Product Manager Professional Certificate",
            issuer="IBM · Coursera",
            year="2026",
            category="AI & Product",
        ),
        CertificationItem(
            title="Google Cybersecurity Professional Certificate",
            issuer="Google · Coursera",
            year="2026",
            category="Cybersecurity",
        ),
        CertificationItem(
            title="Google IT Automation with Python Professional Certificate",
            issuer="Google · Coursera",
            year="2026",
            category="Automation",
        ),
        CertificationItem(
            title="AWS Cloud Solutions Architect Professional Certificate",
            issuer="AWS · Coursera",
            year="2026",
            category="Cloud",
        ),
        CertificationItem(
            title="Google Project Management Professional Certificate",
            issuer="Google · Coursera",
            year="2026",
            category="Project Mgmt",
        ),
    ],
    achievements=[
        "Published 13+ end-to-end engineering & analytics repositories on GitHub covering Power BI/SQL analytics, FastAPI AI copilots, cybersecurity scanners, and Laravel portals.",
        "Earned 16+ industry Professional Certificates in 2026 across IBM, Google, Microsoft, Meta, and AWS in Data Analytics, Power BI, Generative AI, Cloud, and Cybersecurity.",
        "Reduced login errors by 80% and delivered a full-stack e-commerce application as a PHP Laravel Developer at Ucpro.",
    ],
    contact=ContactData(
        heading="Contact",
        email="hafispmh755@gmail.com",
        links=[
            ContactLink(label="+9710503526165", href="tel:+9710503526165"),
            ContactLink(
                label="LinkedIn",
                href="https://linkedin.com/in/hafis-mohamed-p",
            ),
            ContactLink(
                label="GitHub",
                href=GITHUB_PROFILE_URL,
            ),
        ],
        portfolio_handle="github.com/HafisHazz",
        location_line="Hafis Mohamed \u00b7 Abu Dhabi, UAE",
    ),
)
