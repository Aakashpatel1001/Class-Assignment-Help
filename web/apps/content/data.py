"""Structured content data for Class Assignment Help public website pages."""

from __future__ import annotations

from pathlib import Path
from typing import Any

_STATIC_DIR = Path(__file__).resolve().parent.parent.parent / "static"


def _get_asset_version() -> str:
    """Return a cache-busting token derived from static asset timestamps."""
    mtimes = [
        int((_STATIC_DIR / name).stat().st_mtime)
        for name in ("styles.css", "main.js")
        if (_STATIC_DIR / name).exists()
    ]
    return str(max(mtimes)) if mtimes else "1"

SITE_INFO: dict[str, Any] = {
    "brand_name": "Class Assignment Help",
    "tagline": "Structured Academic Guidance & Coursework Support",
    "support_email": "support@classassignmenthelp.in",
    "response_sla": "Under 15 minutes",
    "year": 2026,
}

NAVIGATION_ITEMS: list[dict[str, str]] = [
    {"key": "home", "label": "Home", "href": "/#home"},
    {"key": "trust", "label": "Why Us", "href": "/why-us/"},
    {"key": "services", "label": "Services", "href": "/services/"},
    {"key": "subjects", "label": "Subjects", "href": "/subjects/"},
    {"key": "pricing", "label": "Pricing", "href": "/pricing/"},
    {"key": "contact", "label": "Contact Us", "href": "/contact/"},
]

FOOTER_NAVIGATION_ITEMS: list[dict[str, str]] = [
    {"key": "home", "label": "Home", "href": "/#home"},
    {"key": "trust", "label": "Why Us", "href": "/why-us/"},
    {"key": "services", "label": "Services", "href": "/services/"},
    {"key": "subjects", "label": "Subjects", "href": "/subjects/"},
    {"key": "process", "label": "Process", "href": "/#process"},
    {"key": "pricing", "label": "Pricing", "href": "/pricing/"},
    {"key": "faqs", "label": "FAQs", "href": "/#faqs"},
    {"key": "contact", "label": "Contact Us", "href": "/contact/"},
]

PRICING_DATA: dict[str, Any] = {
    "eyebrow": "Transparent Pricing",
    "title": "Fair, Deadline-Based Rates With Everything Included",
    "subtitle": (
        "Know what your assignment support costs before you commit. Every "
        "quote includes formatting, bibliography, and revision coverage."
    ),
    "tiers": [
        {
            "key": "standard",
            "name": "Standard Plan",
            "turnaround": "5–7 Days",
            "rate": "₹399",
            "unit": "per page / module",
            "note": "Best value for semester papers, lab reports, and planned coursework.",
            "featured": False,
        },
        {
            "key": "priority",
            "name": "Priority Plan",
            "turnaround": "48–72 Hours",
            "rate": "₹549",
            "unit": "per page / module",
            "note": "Ideal for weekly assignments, case studies, and STEM problem sets.",
            "featured": True,
        },
        {
            "key": "express",
            "name": "Express Plan",
            "turnaround": "24 Hours",
            "rate": "₹749",
            "unit": "per page / module",
            "note": "Dedicated fast-track specialist support for urgent deadlines.",
            "featured": False,
        },
    ],
    "included": [
        "Title page & formatted bibliography",
        "Originality & citation check",
        "Complimentary rubric-aligned revisions",
        "Direct progress updates",
    ],
    "primary_cta": {"label": "Calculate & Request Quote", "href": "/contact/"},
}

PRICING_FAQS: list[dict[str, str]] = [
    {
        "question": "How is a page or module counted?",
        "answer": (
            "One standard page is approximately 275 words (double-spaced). For STEM, "
            "coding, or data analysis tasks, one module represents a discrete problem "
            "or analytical section scoped upfront before work starts."
        ),
    },
    {
        "question": "Are academic level multipliers applied automatically?",
        "answer": (
            "Yes. Class 11–12 / Diploma requests receive a 0.9x rate, Undergraduate (UG) "
            "uses the standard 1.0x rate, and Postgraduate (PG: MBA / M.Tech / M.Sc) "
            "uses a 1.25x specialist rate."
        ),
    },
    {
        "question": "Are citations, title pages, or revisions charged extra?",
        "answer": (
            "No. Title pages, formatted reference lists, originality checks, and "
            "rubric-aligned revisions are included in every quote with zero hidden fees."
        ),
    },
]

TRUST_DATA: dict[str, Any] = {
    "eyebrow": "Trust & Proof",
    "title": "Verified Proof Across Every Submission",
    "subtitle": "Real student feedback and measurable delivery reliability.",
    "testimonials": [
        {
            "initials": "AP",
            "quote": (
                "The statistical methodology breakdown in R helped me finally "
                "understand regression diagnostics before my semester submission."
            ),
            "author": "Aarav P.",
            "context": "M.Tech Data Science • Quantitative Methods",
        },
        {
            "initials": "NK",
            "quote": (
                "Delivered six hours ahead of deadline with exact APA 7th "
                "citations and clear notes explaining each rubric section."
            ),
            "author": "Neha K.",
            "context": "B.Sc. Nursing • Evidence-Based Practice",
        },
        {
            "initials": "RS",
            "quote": (
                "Their structural edit transformed a scattered draft into a "
                "focused, well-cited financial analysis brief without losing my voice."
            ),
            "author": "Rohan S.",
            "context": "MBA Finance • Capstone Seminar",
        },
    ],
    "metrics": [
        {"value": "98.4%", "label": "On-Time Delivery Rate"},
        {"value": "4.9 / 5", "label": "Verified Student Rating"},
        {"value": "50+", "label": "Academic Disciplines"},
        {"value": "100%", "label": "Confidential & Original"},
    ],
}

WHY_US_PILLARS: list[dict[str, str]] = [
    {
        "tag": "Specialist Matching",
        "title": "Vetted Subject-Matter Mentors",
        "description": (
            "Assignments are assigned strictly to specialists holding M.Tech, MBA, "
            "M.Sc, or doctoral qualifications in your exact course discipline."
        ),
    },
    {
        "tag": "Source Integrity",
        "title": "Zero Fabricated Citations",
        "description": (
            "Every reference is cross-checked against peer-reviewed journals, "
            "textbooks, and verified DOIs—never hallucinated links or filler."
        ),
    },
    {
        "tag": "Technical Rigor",
        "title": "Tested Code & Verified Math",
        "description": (
            "Python, R, SQL, and MATLAB deliverables are executed against test cases "
            "and paired with step-by-step derivations and output explanations."
        ),
    },
    {
        "tag": "Student Privacy",
        "title": "Confidential & Plagiarism-Free",
        "description": (
            "Every submission is drafted from scratch against your syllabus rubric, "
            "with your files kept strictly private and never reused or resold."
        ),
    },
]

WHY_US_COMPARISON: list[dict[str, str]] = [
    {
        "criterion": "Rubric & Syllabus Alignment",
        "ours": "Checked line-by-line against your grading rubric and prompt",
        "generic": "Generic template paragraphs loosely matching the title",
    },
    {
        "criterion": "Sources & Citations",
        "ours": "Verified peer-reviewed papers formatted in APA 7, MLA 9, IEEE, or Harvard",
        "generic": "Unverified blog links or mismatched reference lists",
    },
    {
        "criterion": "STEM & Coding Deliverables",
        "ours": "Commented, reproducible scripts + step-by-step explanations",
        "generic": "Uncommented snippets without logic or output checks",
    },
    {
        "criterion": "Pricing Transparency",
        "ours": "Clear upfront ₹ INR quote before work starts (₹399–₹749/unit)",
        "generic": "Hidden surcharges for citations, title pages, or revisions",
    },
    {
        "criterion": "Revisions & Support",
        "ours": "Complimentary rubric-aligned revisions & under 15-min desk reply",
        "generic": "Slow ticket queues or paid revision upsells",
    },
]

STANDARD_INCLUSIONS: list[dict[str, str]] = [
    {
        "title": "Line-by-Line Rubric Alignment",
        "detail": "Every section maps directly to your syllabus prompt and grading criteria.",
    },
    {
        "title": "Verified Scholarly Sources",
        "detail": "Citations draw exclusively from real peer-reviewed journals and authoritative texts.",
    },
    {
        "title": "Style-Guide Formatting",
        "detail": "Title page, headings, in-text citations, and bibliography formatted to APA 7, MLA 9, Chicago, Harvard, or IEEE.",
    },
    {
        "title": "Originality & Plagiarism Check",
        "detail": "100% original academic work written from scratch with originality verification available.",
    },
    {
        "title": "Complimentary Revisions",
        "detail": "Free refinements aligned with your original assignment instructions and rubric.",
    },
    {
        "title": "Strict Confidentiality",
        "detail": "All prompts, rubrics, and files remain private and are never reused or shared.",
    },
]

SUBJECT_CATEGORIES: list[dict[str, Any]] = [
    {
        "slug": "humanities-social-sciences",
        "badge": "Liberal Arts",
        "title": "Humanities & Social Sciences",
        "summary": (
            "Thesis-driven essays, critical literature syntheses, and empirical "
            "social analysis anchored in primary texts and peer-reviewed theory."
        ),
        "approach": (
            "Specialists pair close textual interpretation with structured academic "
            "argumentation, ensuring clear thesis statements and balanced scholarly evidence."
        ),
        "coursework_topics": [
            "English & Comparative Literature",
            "World & Modern History",
            "Cognitive & Developmental Psychology",
            "Sociology & Cultural Studies",
            "Political Theory & International Relations",
            "Ethics & Applied Philosophy",
        ],
        "citation_formats": ["APA 7th", "MLA 9th", "Chicago / Turabian"],
        "tools_methods": ["Thematic Synthesis", "Primary Source Analysis", "Annotated Bibliographies"],
        "applicable_services": [
            "essays-literature-reviews",
            "research-papers-case-studies",
            "editing-proofreading-formatting",
        ],
        "sample_briefs": [
            "Comparative literary critique using 8 peer-reviewed journal articles (MLA 9th)",
            "Empirical literature review on cognitive load in undergraduate learning (APA 7th)",
        ],
    },
    {
        "slug": "business-economics-finance",
        "badge": "Commerce & Management",
        "title": "Business, Economics & Finance",
        "summary": (
            "Applied case studies, financial valuation models, market-strategy memos, "
            "and econometric analyses built for undergraduate and MBA coursework."
        ),
        "approach": (
            "Deliverables combine quantitative financial tables and economic reasoning "
            "with concise executive recommendations aligned to grading rubrics."
        ),
        "coursework_topics": [
            "Microeconomics & Macroeconomics",
            "Corporate Finance & Valuation",
            "Financial & Managerial Accounting",
            "Marketing Strategy & Consumer Behavior",
            "Operations & Supply Chain Management",
            "Econometrics & Business Statistics",
        ],
        "citation_formats": ["APA 7th", "Harvard", "Chicago"],
        "tools_methods": ["Excel Financial Modeling", "DCF & Ratio Analysis", "SWOT / Porter Frameworks"],
        "applicable_services": [
            "research-papers-case-studies",
            "problem-sets-code-data-analysis",
            "capstones-presentation-decks",
        ],
        "sample_briefs": [
            "5-year discounted cash flow & sensitivity workbook with executive memo",
            "Industry competitiveness case study with structured Porter Five Forces appendix",
        ],
    },
    {
        "slug": "computer-science-data-analytics",
        "badge": "Computing & Data",
        "title": "Computer Science & Data Analytics",
        "summary": (
            "Documented code walkthroughs, database design, statistical inference, "
            "and machine learning evaluations with reproducible outputs."
        ),
        "approach": (
            "Every technical solution pairs clean, modular code with step-by-step "
            "comments and plain-English interpretation of results and complexity."
        ),
        "coursework_topics": [
            "Python & Java Programming",
            "Data Structures & Algorithms",
            "SQL & Relational Database Modeling",
            "R & Statistical Regression Diagnostics",
            "Applied Machine Learning & Visualization",
            "Web Systems & Software Engineering",
        ],
        "citation_formats": ["IEEE", "ACM", "APA 7th"],
        "tools_methods": ["Python / Jupyter", "RStudio", "PostgreSQL / SQLite", "scikit-learn & pandas"],
        "applicable_services": [
            "problem-sets-code-data-analysis",
            "lab-reports-technical-writing",
            "capstones-presentation-decks",
        ],
        "sample_briefs": [
            "Multiple linear regression diagnostics and residual plots in R Markdown",
            "Normalized relational schema, ER diagram, and analytical SQL query suite",
        ],
    },
    {
        "slug": "engineering-physical-sciences",
        "badge": "STEM & Labs",
        "title": "Engineering & Physical Sciences",
        "summary": (
            "Rigorous mathematical derivations, numerical simulations, and IMRaD "
            "experimental lab reports with complete error propagation analysis."
        ),
        "approach": (
            "Specialists show every intermediate equation, unit conversion, and plot "
            "interpretation so you can follow the technical logic end to end."
        ),
        "coursework_topics": [
            "Calculus, Differential Equations & Linear Algebra",
            "Classical Mechanics & Electromagnetism",
            "General & Organic Chemistry",
            "Thermodynamics & Fluid Mechanics",
            "Electrical Circuits & Signal Processing",
            "MATLAB Numerical Modeling",
        ],
        "citation_formats": ["IEEE", "ACS", "CSE"],
        "tools_methods": ["MATLAB / Simulink", "LaTeX Derivations", "Error & Uncertainty Analysis"],
        "applicable_services": [
            "problem-sets-code-data-analysis",
            "lab-reports-technical-writing",
            "editing-proofreading-formatting",
        ],
        "sample_briefs": [
            "Pendulum & damping lab report with uncertainty propagation and MATLAB plots",
            "Step-by-step partial differential equation boundary-value walkthrough",
        ],
    },
    {
        "slug": "nursing-health-sciences",
        "badge": "Clinical & Bio",
        "title": "Nursing, Health & Life Sciences",
        "summary": (
            "Evidence-based practice papers, PICOT syntheses, clinical case "
            "reflections, and biology lab reports anchored in recent peer-reviewed research."
        ),
        "approach": (
            "Sources are vetted from PubMed, CINAHL, and recent clinical guidelines "
            "within the past five years, formatted cleanly in strict APA 7th."
        ),
        "coursework_topics": [
            "Evidence-Based Practice (PICOT)",
            "Pathophysiology & Pharmacology",
            "Community & Public Health",
            "Health Informatics & Policy",
            "Cell Biology & Genetics",
            "Clinical Care Plan Analysis",
        ],
        "citation_formats": ["APA 7th", "AMA", "CSE"],
        "tools_methods": ["PICOT Literature Matrix", "Clinical Guideline Synthesis", "Peer-Reviewed Evidence"],
        "applicable_services": [
            "essays-literature-reviews",
            "research-papers-case-studies",
            "lab-reports-technical-writing",
        ],
        "sample_briefs": [
            "PICOT clinical intervention synthesis using 10 recent peer-reviewed trials",
            "Patient care plan analysis with pharmacological safety checkpoints",
        ],
    },
    {
        "slug": "law-policy-education",
        "badge": "Policy & Pedagogy",
        "title": "Public Policy, Law & Education",
        "summary": (
            "Structured policy briefs, IRAC legal case analyses, curriculum units, "
            "and mixed-methods educational evaluations."
        ),
        "approach": (
            "Arguments integrate statutory or institutional frameworks with clear "
            "stakeholder analysis, rubric alignment, and precise legal or APA citations."
        ),
        "coursework_topics": [
            "Public Policy Analysis & Program Evaluation",
            "Constitutional & Business Law (IRAC)",
            "Curriculum & Instructional Design",
            "Educational Assessment & Pedagogy",
            "Public Administration & Governance",
            "Qualitative Research Methods",
        ],
        "citation_formats": ["APA 7th", "Bluebook", "OSCOLA", "Chicago"],
        "tools_methods": ["IRAC Case Briefing", "Stakeholder Policy Matrix", "Rubric-Mapped Lesson Plans"],
        "applicable_services": [
            "essays-literature-reviews",
            "research-papers-case-studies",
            "editing-proofreading-formatting",
        ],
        "sample_briefs": [
            "Municipal transit policy brief comparing 3 fiscal funding options",
            "IRAC appellate brief summary with statutory authority table",
        ],
    },
]

SERVICES_CATALOG: list[dict[str, Any]] = [
    {
        "slug": "essays-literature-reviews",
        "tag": "Humanities & Writing",
        "title": "Essays & Literature Reviews",
        "description": (
            "Clear thesis development, structured argumentation, and "
            "critical synthesis backed by scholarly journal sources."
        ),
        "deliverables": "Annotated outlines, drafts & full citations",
        "summary": (
            "Designed for analytical essays, argumentative papers, and thematic "
            "literature reviews where clarity of thesis and depth of scholarly "
            "synthesis determine your grade."
        ),
        "starting_rate": "₹399 / page",
        "turnaround_options": "24 Hours, 48–72 Hours, or 5–7 Days",
        "academic_levels": "Class 11–12, Undergraduate & Postgraduate",
        "citation_styles": ["APA 7th", "MLA 9th", "Chicago", "Harvard"],
        "includes": [
            {
                "title": "Thesis & Structural Outline",
                "detail": "Logical section flow mapping claims, counterarguments, and topic sentences.",
            },
            {
                "title": "Peer-Reviewed Source Synthesis",
                "detail": "Integration of credible journal articles rather than generic web summaries.",
            },
            {
                "title": "Full Citation & Reference Formatting",
                "detail": "Accurate in-text citations and bibliography matching your chosen style guide.",
            },
            {
                "title": "Originality & Rubric Check",
                "detail": "Line-by-line verification against your assignment prompt and grading rubric.",
            },
        ],
        "workflow": [
            "Review prompt, word count, required source count, and grading rubric.",
            "Map core thesis and primary/secondary scholarly literature.",
            "Draft structured body sections with smooth transitions and critical analysis.",
            "Proofread tone, verify every citation, and run originality review.",
        ],
        "sample_topics": [
            "Thematic Literature Review",
            "Critical Comparison Essay",
            "Annotated Bibliography",
            "Reflective & Synthesis Paper",
        ],
        "related_subjects": [
            "humanities-social-sciences",
            "nursing-health-sciences",
            "law-policy-education",
        ],
        "faqs": [
            {
                "question": "Can I request specific course readings to be included?",
                "answer": "Yes. Share your required syllabus PDFs or reading list and we will integrate them alongside peer-reviewed sources.",
            },
            {
                "question": "Are annotated bibliographies included if my rubric asks for them?",
                "answer": "Yes. We provide structured summary-and-evaluation annotations formatted to your required citation style.",
            },
        ],
    },
    {
        "slug": "research-papers-case-studies",
        "tag": "Graduate & Undergraduate",
        "title": "Research Papers & Case Studies",
        "description": (
            "Methodical research design, empirical evidence analysis, "
            "and disciplined academic prose tailored to your prompt."
        ),
        "deliverables": "Primary literature mapping & APA/MLA formatting",
        "summary": (
            "Built for longer empirical papers, industry case analyses, and policy "
            "studies requiring rigorous methodology, evidence tables, and structured conclusions."
        ),
        "starting_rate": "₹399 / page",
        "turnaround_options": "48–72 Hours or 5–7 Days (24h for concise briefs)",
        "academic_levels": "B.Com, BBA, BA, MBA & Master’s",
        "citation_styles": ["APA 7th", "Harvard", "Chicago", "Bluebook"],
        "includes": [
            {
                "title": "Research Design & Evidence Matrix",
                "detail": "Clear methodology framing, inclusion criteria, or structured case diagnostics.",
            },
            {
                "title": "Empirical & Financial Evidence",
                "detail": "Data-backed findings, comparative tables, and actionable academic recommendations.",
            },
            {
                "title": "Executive Abstract & Discussion",
                "detail": "Cohesive abstract, limitations section, and balanced scholarly synthesis.",
            },
            {
                "title": "Milestone Progress Check-Ins",
                "detail": "Optional outline or mid-draft check on longer multi-page research projects.",
            },
        ],
        "workflow": [
            "Confirm research question, methodology scope, and dataset or case prompt.",
            "Compile verifiable scholarly journals, statutory references, or market metrics.",
            "Draft full analytical sections with structured tables and clear subheadings.",
            "Validate citation accuracy, formatting, and complimentary revision alignment.",
        ],
        "sample_topics": [
            "Business & Strategic Case Study",
            "PICOT Clinical Research Paper",
            "Public Policy Impact Brief",
            "Empirical Literature Synthesis",
        ],
        "related_subjects": [
            "business-economics-finance",
            "nursing-health-sciences",
            "law-policy-education",
        ],
        "faqs": [
            {
                "question": "Do you support multi-part semester research papers?",
                "answer": "Yes. We can scope proposals, literature matrices, methodology drafts, and final papers sequentially.",
            },
            {
                "question": "How do you ensure sources are real and verifiable?",
                "answer": "Every reference is cross-checked against real journal publications and includes accurate DOI or publication details.",
            },
        ],
    },
    {
        "slug": "problem-sets-code-data-analysis",
        "tag": "STEM & Quantitative",
        "title": "Problem Sets, Code & Data Analysis",
        "description": (
            "Step-by-step derivations and documented code in Python, R, "
            "MATLAB, SQL, and statistical modeling tools."
        ),
        "deliverables": "Clean, commented walkthroughs & output interpretation",
        "summary": (
            "Tailored for quantitative assignments, programming labs, and data "
            "analytics projects where both working code and clear explanation matter."
        ),
        "starting_rate": "₹549 / module",
        "turnaround_options": "24 Hours, 48–72 Hours, or 5–7 Days",
        "academic_levels": "B.Tech, BCA, MCA, M.Sc & Engineering",
        "citation_styles": ["IEEE", "ACM", "APA 7th"],
        "includes": [
            {
                "title": "Commented Source Code / Scripts",
                "detail": "Clean, readable code in Python, R, SQL, Java, or MATLAB following good structure.",
            },
            {
                "title": "Step-by-Step Derivations",
                "detail": "Every mathematical step, formula substitution, and unit check written clearly.",
            },
            {
                "title": "Output Charts & Interpretation",
                "detail": "Plain-language explanation of regression tables, test statistics, or runtime behavior.",
            },
            {
                "title": "Reproducibility Verification",
                "detail": "Tested against sample inputs or provided datasets before delivery.",
            },
        ],
        "workflow": [
            "Inspect problem prompt, starter code, dataset schema, and language constraints.",
            "Solve equations or implement clean algorithms with modular helper functions.",
            "Run verification checks and generate plots, tables, or complexity notes.",
            "Package source files alongside a clear written walkthrough.",
        ],
        "sample_topics": [
            "Python & R Statistical Modeling",
            "SQL Schema & Analytical Queries",
            "Calculus & Linear Algebra Sets",
            "MATLAB Engineering Simulations",
        ],
        "related_subjects": [
            "computer-science-data-analytics",
            "engineering-physical-sciences",
            "business-economics-finance",
        ],
        "faqs": [
            {
                "question": "Will I get explanations alongside the code or math solution?",
                "answer": "Yes. Every coding and quantitative deliverable includes inline comments and written step-by-step notes.",
            },
            {
                "question": "Can you work with my starter notebook or dataset?",
                "answer": "Yes. Share your `.ipynb`, `.Rmd`, `.csv`, or starter repo instructions and we match your environment.",
            },
        ],
    },
    {
        "slug": "lab-reports-technical-writing",
        "tag": "Sciences & Engineering",
        "title": "Lab Reports & Technical Writing",
        "description": (
            "Accurate experimental methodology, structured data tables, "
            "error analysis, and IEEE or CSE formatting."
        ),
        "deliverables": "Structured IMRaD reports & figure captions",
        "summary": (
            "Created for physics, chemistry, biology, and engineering lab courses "
            "requiring strict IMRaD structure, uncertainty calculations, and clean visual figures."
        ),
        "starting_rate": "₹399 / page",
        "turnaround_options": "48–72 Hours or 5–7 Days",
        "academic_levels": "B.Tech, B.Sc & Postgraduate Labs",
        "citation_styles": ["IEEE", "CSE", "ACS", "APA 7th"],
        "includes": [
            {
                "title": "Complete IMRaD Structure",
                "detail": "Introduction, Methods, Results, and Discussion aligned with lab manual expectations.",
            },
            {
                "title": "Error & Uncertainty Analysis",
                "detail": "Percent error, standard deviation, and physical sources of experimental discrepancy.",
            },
            {
                "title": "Labeled Tables & Figures",
                "detail": "Properly numbered charts, axes units, and concise academic figure captions.",
            },
            {
                "title": "Technical Style Compliance",
                "detail": "Passive/objective scientific tone and IEEE, ACS, or CSE citation accuracy.",
            },
        ],
        "workflow": [
            "Review lab manual protocol, raw measurements, and grading checklist.",
            "Perform data reduction, regression fits, and uncertainty calculations.",
            "Draft structured Results and Discussion linking data back to theory.",
            "Format tables, captions, equations, and technical references.",
        ],
        "sample_topics": [
            "Physics & Mechanics Lab Report",
            "Analytical Chemistry Titration Study",
            "Engineering Design Specification",
            "Biology Experimental Report",
        ],
        "related_subjects": [
            "engineering-physical-sciences",
            "nursing-health-sciences",
            "computer-science-data-analytics",
        ],
        "faqs": [
            {
                "question": "What should I upload for a lab report request?",
                "answer": "Share your raw experimental data/observations, lab manual instructions, and any sample rubric or template.",
            },
            {
                "question": "Do you include sample calculations in the appendix?",
                "answer": "Yes. We format clean step-by-step sample calculations and error propagation equations.",
            },
        ],
    },
    {
        "slug": "editing-proofreading-formatting",
        "tag": "Quality Polish",
        "title": "Editing, Proofreading & Formatting",
        "description": (
            "Line-level clarity improvements, academic tone refinement, "
            "and strict verification of in-text citations and reference lists."
        ),
        "deliverables": "Tracked changes & style-guide compliance check",
        "summary": (
            "Ideal when you already have a draft and want an academic editor to "
            "strengthen structure, fix grammar and flow, and audit every citation."
        ),
        "starting_rate": "₹299 / page",
        "turnaround_options": "24 Hours, 48 Hours, or Standard",
        "academic_levels": "All University & College Levels",
        "citation_styles": ["APA 7th", "MLA 9th", "Chicago", "Harvard", "IEEE"],
        "includes": [
            {
                "title": "Tracked Changes & Margin Notes",
                "detail": "Transparent edits showing every structural, clarity, and grammar refinement.",
            },
            {
                "title": "Academic Tone & Flow Polish",
                "detail": "Eliminates repetition, passive clutter, and awkward transitions while keeping your voice.",
            },
            {
                "title": "Citation & Bibliography Audit",
                "detail": "Cross-checks every in-text citation against the final reference list.",
            },
            {
                "title": "Layout & Rubric Check",
                "detail": "Verifies margins, headings, page numbers, abstract, and prompt coverage.",
            },
        ],
        "workflow": [
            "Inspect your existing draft, target citation style, and grading rubric.",
            "Perform structural and paragraph-flow review for logical coherence.",
            "Execute line-by-line grammar, conciseness, and citation-matching edits.",
            "Deliver both a Tracked Changes copy and a clean submission-ready file.",
        ],
        "sample_topics": [
            "Thesis Chapter Polish",
            "APA 7th Formatting Audit",
            "ESL Academic Clarity Edit",
            "Pre-Submission Rubric Check",
        ],
        "related_subjects": [
            "humanities-social-sciences",
            "law-policy-education",
            "engineering-physical-sciences",
        ],
        "faqs": [
            {
                "question": "Will my own writing voice be preserved?",
                "answer": "Yes. Editing strengthens clarity, academic register, and transitions without rewriting away your ideas.",
            },
            {
                "question": "Do I receive both tracked and clean copies?",
                "answer": "Yes. You get a clean formatted document plus a marked-up version with editorial notes.",
            },
        ],
    },
    {
        "slug": "capstones-presentation-decks",
        "tag": "Final Milestones",
        "title": "Capstones & Presentation Decks",
        "description": (
            "Executive slide narratives, speaker notes, and visual "
            "data summaries built for seminars and thesis defenses."
        ),
        "deliverables": "Structured deck flow & concise presenter notes",
        "summary": (
            "Structured support for final-year capstones, seminar defenses, and "
            "executive project decks requiring crisp visual hierarchy and speaker scripts."
        ),
        "starting_rate": "₹449 / slide-module",
        "turnaround_options": "48–72 Hours or 5–7 Days",
        "academic_levels": "Final-Year B.Tech, MBA & M.Tech",
        "citation_styles": ["APA 7th", "Harvard", "IEEE"],
        "includes": [
            {
                "title": "Executive Storyboard & Slide Flow",
                "detail": "Clear progression from problem framing and methodology to findings and impact.",
            },
            {
                "title": "Concise Slide Copy & Visuals",
                "detail": "Scannable bullet synthesis, summary tables, and chart takeaways—never walls of text.",
            },
            {
                "title": "Speaker Notes per Slide",
                "detail": "Timed presenter talking points aligned directly with each slide’s visual focus.",
            },
            {
                "title": "Reference & Q&A Prep Slide",
                "detail": "Formatted citation slide and anticipated defense questions with brief answers.",
            },
        ],
        "workflow": [
            "Review capstone report, presentation time limit, and slide rubric.",
            "Outline slide-by-slide narrative arc and key visual data points.",
            "Build clean slide copy, data summaries, and tailored presenter notes.",
            "Verify visual consistency, citations, and Q&A readiness.",
        ],
        "sample_topics": [
            "MBA Strategy Capstone Deck",
            "Thesis Defense Presentation",
            "Data Analytics Executive Briefing",
            "Senior Engineering Poster / Deck",
        ],
        "related_subjects": [
            "business-economics-finance",
            "computer-science-data-analytics",
            "humanities-social-sciences",
        ],
        "faqs": [
            {
                "question": "Can you build a deck directly from my completed paper?",
                "answer": "Yes. Upload your paper or report and we will distill it into structured slides with matching speaker notes.",
            },
            {
                "question": "Are speaker notes included for every slide?",
                "answer": "Yes. Each content slide includes clear presenter notes calibrated to your presentation length.",
            },
        ],
    },
]

SERVICES_BY_SLUG: dict[str, dict[str, Any]] = {
    service["slug"]: service for service in SERVICES_CATALOG
}

SUBJECTS_BY_SLUG: dict[str, dict[str, Any]] = {
    subject["slug"]: subject for subject in SUBJECT_CATEGORIES
}


def get_base_context(active_nav: str = "home") -> dict[str, Any]:
    """Return shared site metadata and primary navigation context."""
    return {
        "site": SITE_INFO,
        "navigation": NAVIGATION_ITEMS,
        "footer_navigation": FOOTER_NAVIGATION_ITEMS,
        "active_nav": active_nav,
        "asset_version": _get_asset_version(),
    }


def get_homepage_context() -> dict[str, Any]:
    """Return structured content for all Homepage Redesign (Part 1) sections."""
    base = get_base_context("home")
    return {
        **base,
        "hero": {
            "eyebrow": "Trusted Academic Support • 50+ Disciplines",
            "headline": "Clarity, Rigor, and Confidence",
            "headline_accent": "for Every Class Assignment.",
            "subheadline": (
                "Work with vetted subject-matter specialists for rubric-aligned "
                "research guidance, STEM problem walkthroughs, structured drafts, "
                "and meticulous academic editing—delivered on your schedule."
            ),
            "primary_cta": {"label": "Request Assignment Help", "href": "#contact-cta"},
            "secondary_cta": {"label": "Explore Services", "href": "/services/"},
            "highlights": [
                "100% Original, Plagiarism-Checked Work",
                "APA, MLA, Chicago, Harvard & IEEE Formatting",
                "On-Time Delivery & Complimentary Revisions",
            ],
            "summary_card": {
                "status": "Live Desk • Reply < 15 Min",
                "title": "Coursework Quality Preview",
                "tracks": [
                    {
                        "id": "essays",
                        "label": "Essays & Research",
                        "sample_title": "Analytical Essay & Literature Review",
                        "sample_meta": "APA 7th / MLA 9th / Chicago • Peer-Reviewed",
                        "rate": "From ₹399 / page",
                        "checks": [
                            {"label": "Rubric Alignment", "value": "Verified line-by-line"},
                            {"label": "Citation Integrity", "value": "Real scholarly sources"},
                            {"label": "Originality Report", "value": "Plagiarism check ready"},
                        ],
                        "tags": ["Annotated Outline", "Bibliography", "Complimentary Revisions"],
                    },
                    {
                        "id": "stem",
                        "label": "STEM & Coding",
                        "sample_title": "Quantitative Modeling & Code Lab",
                        "sample_meta": "Python, R, MATLAB, SQL • Step-by-Step Notes",
                        "rate": "24h / 48h / Standard",
                        "checks": [
                            {"label": "Code Quality", "value": "Clean & well-commented"},
                            {"label": "Derivations", "value": "Full mathematical steps"},
                            {"label": "Reproducibility", "value": "Verified test outputs"},
                        ],
                        "tags": ["Source Scripts", "Output Summary", "Concept Walkthrough"],
                    },
                    {
                        "id": "labs",
                        "label": "Labs & Cases",
                        "sample_title": "Experimental IMRaD & Case Brief",
                        "sample_meta": "IEEE / CSE / Harvard • Data & Error Analysis",
                        "rate": "Complimentary Revisions",
                        "checks": [
                            {"label": "Methodology", "value": "Structured IMRaD flow"},
                            {"label": "Data & Figures", "value": "Charts & error tables"},
                            {"label": "Confidentiality", "value": "100% private handling"},
                        ],
                        "tags": ["Data Tables", "Discussion Analysis", "Formatted References"],
                    },
                ],
            },
        },
        "services": {
            "eyebrow": "Service Highlights",
            "title": "Comprehensive Support Tailored to Your Syllabus",
            "subtitle": (
                "From analytical essays to quantitative modeling, choose focused "
                "guidance matched to your course level and grading rubric."
            ),
            "items": SERVICES_CATALOG,
        },
        "trust": TRUST_DATA,
        "process": {
            "eyebrow": "How It Works",
            "title": "A Clear, Four-Step Academic Process",
            "subtitle": (
                "No guesswork or hidden handoffs—follow a predictable path from "
                "assignment brief to polished final delivery."
            ),
            "steps": [
                {
                    "number": "01",
                    "title": "Share Your Brief & Rubric",
                    "description": (
                        "Send your assignment prompt, grading rubric, word count or "
                        "problem scope, preferred citation style, and deadline."
                    ),
                },
                {
                    "number": "02",
                    "title": "Match With a Subject Specialist",
                    "description": (
                        "We review your requirements, confirm transparent pricing, and "
                        "assign a specialist qualified in your course topic."
                    ),
                },
                {
                    "number": "03",
                    "title": "Review Draft & Request Refinements",
                    "description": (
                        "Inspect progress milestones, verify rubric coverage, and "
                        "request complimentary adjustments aligned with your brief."
                    ),
                },
                {
                    "number": "04",
                    "title": "Receive Final Package",
                    "description": (
                        "Download your formatted deliverable, reference list, and "
                        "explanatory notes well ahead of your submission window."
                    ),
                },
            ],
        },
        "pricing_cta": PRICING_DATA,
        "faqs": {
            "eyebrow": "Frequently Asked Questions",
            "title": "Straight Answers Before You Start",
            "subtitle": (
                "Everything students commonly ask about turnaround, originality, "
                "revisions, and how our academic support works."
            ),
            "items": [
                {
                    "question": "How fast can you deliver an assignment?",
                    "answer": (
                        "Standard assignments are completed within 5–7 days, Priority "
                        "orders within 48–72 hours, and Express requests in as little "
                        "as 24 hours depending on technical complexity."
                    ),
                },
                {
                    "question": "Are references and citations properly formatted?",
                    "answer": (
                        "Yes. Our specialists format in-text citations and reference "
                        "lists in APA 7th, MLA 9th, Chicago, Harvard, or IEEE using "
                        "verifiable academic and peer-reviewed sources."
                    ),
                },
                {
                    "question": "What if I need revisions after reviewing the draft?",
                    "answer": (
                        "Complimentary revisions are included for any adjustments that "
                        "align with your original assignment brief and grading rubric."
                    ),
                },
                {
                    "question": "Can you help with coding, statistics, or STEM coursework?",
                    "answer": (
                        "Yes. We cover mathematics, physics, chemistry, Python, R, SQL, "
                        "Java, MATLAB, Excel modeling, and engineering lab reports with "
                        "clear step-by-step explanations."
                    ),
                },
                {
                    "question": "How is pricing calculated for non-essay assignments?",
                    "answer": (
                        "For coding tasks, lab analyses, or problem sets, pricing is "
                        "scoped transparently by problem count, technical depth, and "
                        "deadline before any work begins."
                    ),
                },
                {
                    "question": "Is my coursework information kept confidential?",
                    "answer": (
                        "All uploaded syllabi, rubrics, and inquiries are handled "
                        "privately and never published, resold, or shared with third parties."
                    ),
                },
            ],
        },
        "contact_cta": {
            "eyebrow": "Get Started Today",
            "title": "Have an Upcoming Deadline? Let’s Scope Your Assignment.",
            "subtitle": (
                "Share your topic, deadline, and academic level to receive a fast, "
                "transparent quote from our academic coordination desk."
            ),
            "primary_cta_label": "Send Assignment Inquiry",
            "secondary_cta": {
                "label": "Email Academic Desk",
                "href": "mailto:support@classassignmenthelp.in",
            },
            "guarantees": [
                "No obligation quote in under 15 minutes",
                "Clear scope & pricing before work starts",
                "Direct specialist matching by subject",
            ],
        },
    }


def get_services_overview_context() -> dict[str, Any]:
    """Return context for the Academic Support Services overview page."""
    return {
        **get_base_context("services"),
        "page": {
            "eyebrow": "Academic Support Services",
            "title": "Client-Approved Services Built for Academic Clarity",
            "subtitle": (
                "Explore each structured support track, inspect exact deliverables, "
                "and see how every submission is aligned to your course rubric."
            ),
        },
        "services": SERVICES_CATALOG,
        "standard_inclusions": STANDARD_INCLUSIONS,
        "subjects": SUBJECT_CATEGORIES,
    }


def get_service_detail_context(slug: str) -> dict[str, Any] | None:
    """Return context for a single service detail page, or None if not found."""
    service = SERVICES_BY_SLUG.get(slug)
    if service is None:
        return None

    related_subjects = [
        SUBJECTS_BY_SLUG[sub_slug]
        for sub_slug in service.get("related_subjects", [])
        if sub_slug in SUBJECTS_BY_SLUG
    ]
    other_services = [item for item in SERVICES_CATALOG if item["slug"] != slug]

    return {
        **get_base_context("services"),
        "service": service,
        "standard_inclusions": STANDARD_INCLUSIONS,
        "related_subjects": related_subjects,
        "other_services": other_services,
    }


def get_subjects_overview_context() -> dict[str, Any]:
    """Return context for the Subject & Discipline Categories directory page."""
    return {
        **get_base_context("subjects"),
        "page": {
            "eyebrow": "Subject & Category Directory",
            "title": "50+ Academic Disciplines Supported by Specialists",
            "subtitle": (
                "Browse covered course areas, citation formats, and analytical tools "
                "to find specialist guidance matched to your department."
            ),
        },
        "subjects": SUBJECT_CATEGORIES,
        "services": SERVICES_CATALOG,
    }


def get_subject_detail_context(slug: str) -> dict[str, Any] | None:
    """Return context for a single subject category page, or None if not found."""
    subject = SUBJECTS_BY_SLUG.get(slug)
    if subject is None:
        return None

    applicable_services = [
        SERVICES_BY_SLUG[svc_slug]
        for svc_slug in subject.get("applicable_services", [])
        if svc_slug in SERVICES_BY_SLUG
    ]
    other_subjects = [item for item in SUBJECT_CATEGORIES if item["slug"] != slug]

    return {
        **get_base_context("subjects"),
        "subject": subject,
        "applicable_services": applicable_services,
        "other_subjects": other_subjects,
        "standard_inclusions": STANDARD_INCLUSIONS,
    }


def get_why_us_context() -> dict[str, Any]:
    """Return context for the dedicated Why Us / Academic Standards page."""
    return {
        **get_base_context("trust"),
        "page": {
            "eyebrow": "Why Choose Us",
            "title": "Built on Academic Rigor, Originality, and Accountability",
            "subtitle": (
                "See why undergraduate and postgraduate students across India trust "
                "our subject specialists for structured, rubric-aligned coursework support."
            ),
        },
        "trust": TRUST_DATA,
        "pillars": WHY_US_PILLARS,
        "comparison": WHY_US_COMPARISON,
        "standard_inclusions": STANDARD_INCLUSIONS,
    }


def get_contact_context() -> dict[str, Any]:
    """Return context for the dedicated Contact Us & Scope Request page."""
    return {
        **get_base_context("contact"),
        "page": {
            "eyebrow": "Contact Academic Desk",
            "title": "Share Your Assignment Brief & Get an Instant INR Scope",
            "subtitle": (
                "No account required. Tell us your subject, page or module scope, "
                "and deadline—our coordination desk responds in under 15 minutes."
            ),
        },
        "checklist": [
            "Assignment prompt, topic, or syllabus instructions",
            "Target word count, page count, or problem/code scope",
            "Preferred citation style (APA 7, MLA 9, IEEE, Harvard, Chicago)",
            "Submission deadline & academic level (Class 11–12, UG, or PG)",
        ],
        "channels": [
            {"label": "Desk Email", "value": SITE_INFO["support_email"], "href": f"mailto:{SITE_INFO['support_email']}"},
            {"label": "Response SLA", "value": "Under 15 minutes (Daily)", "href": ""},
            {"label": "Coverage", "value": "50+ Disciplines • India & Global Curricula", "href": ""},
        ],
    }


def get_pricing_context() -> dict[str, Any]:
    """Return context for the dedicated Pricing & Quote Estimator page."""
    return {
        **get_base_context("pricing"),
        "page": {
            "eyebrow": "Transparent Pricing",
            "title": "Clear, Deadline-Based ₹ INR Rates With Zero Hidden Fees",
            "subtitle": (
                "Compare turnaround tiers, calculate an instant starting estimate, "
                "and review starting rates across every client-approved academic service."
            ),
        },
        "pricing": PRICING_DATA,
        "services": SERVICES_CATALOG,
        "pricing_faqs": PRICING_FAQS,
        "standard_inclusions": STANDARD_INCLUSIONS,
    }
