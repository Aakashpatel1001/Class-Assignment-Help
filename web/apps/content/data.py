"""Structured content data for the Class Assignment Help homepage."""

from __future__ import annotations

from typing import Any


def get_homepage_context() -> dict[str, Any]:
    """Return structured content for all Homepage Redesign (Part 1) sections."""
    return {
        "site": {
            "brand_name": "Class Assignment Help",
            "tagline": "Structured Academic Guidance & Coursework Support",
            "support_email": "support@classassignmenthelp.example",
            "response_sla": "Under 15 minutes",
            "year": 2026,
        },
        "navigation": [
            {"label": "Home", "href": "#home"},
            {"label": "Services", "href": "#services"},
            {"label": "Why Us", "href": "#trust"},
            {"label": "Process", "href": "#process"},
            {"label": "Pricing", "href": "#pricing-cta"},
            {"label": "FAQs", "href": "#faqs"},
        ],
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
            "secondary_cta": {"label": "Explore Services", "href": "#services"},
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
                        "rate": "From $14 / page",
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
            "items": [
                {
                    "tag": "Humanities & Writing",
                    "title": "Essays & Literature Reviews",
                    "description": (
                        "Clear thesis development, structured argumentation, and "
                        "critical synthesis backed by scholarly journal sources."
                    ),
                    "deliverables": "Annotated outlines, drafts & full citations",
                },
                {
                    "tag": "Graduate & Undergraduate",
                    "title": "Research Papers & Case Studies",
                    "description": (
                        "Methodical research design, empirical evidence analysis, "
                        "and disciplined academic prose tailored to your prompt."
                    ),
                    "deliverables": "Primary literature mapping & APA/MLA formatting",
                },
                {
                    "tag": "STEM & Quantitative",
                    "title": "Problem Sets, Code & Data Analysis",
                    "description": (
                        "Step-by-step derivations and documented code in Python, R, "
                        "MATLAB, SQL, and statistical modeling tools."
                    ),
                    "deliverables": "Clean, commented walkthroughs & output interpretation",
                },
                {
                    "tag": "Sciences & Engineering",
                    "title": "Lab Reports & Technical Writing",
                    "description": (
                        "Accurate experimental methodology, structured data tables, "
                        "error analysis, and IEEE or CSE formatting."
                    ),
                    "deliverables": "Structured IMRaD reports & figure captions",
                },
                {
                    "tag": "Quality Polish",
                    "title": "Editing, Proofreading & Formatting",
                    "description": (
                        "Line-level clarity improvements, academic tone refinement, "
                        "and strict verification of in-text citations and reference lists."
                    ),
                    "deliverables": "Tracked changes & style-guide compliance check",
                },
                {
                    "tag": "Final Milestones",
                    "title": "Capstones & Presentation Decks",
                    "description": (
                        "Executive slide narratives, speaker notes, and visual "
                        "data summaries built for seminars and thesis defenses."
                    ),
                    "deliverables": "Structured deck flow & concise presenter notes",
                },
            ],
        },
        "trust": {
            "eyebrow": "Trust & Proof",
            "title": "Verified Proof Across Every Submission",
            "subtitle": "Real student feedback and measurable delivery reliability.",
            "testimonials": [
                {
                    "initials": "MR",
                    "quote": (
                        "The statistical methodology breakdown in R helped me finally "
                        "understand regression diagnostics before my final submission."
                    ),
                    "author": "Maya R.",
                    "context": "M.S. Data Analytics • Quantitative Methods",
                },
                {
                    "initials": "DK",
                    "quote": (
                        "Delivered six hours ahead of deadline with exact APA 7th "
                        "citations and clear notes explaining each rubric section."
                    ),
                    "author": "Daniel K.",
                    "context": "B.S. Nursing • Evidence-Based Practice",
                },
                {
                    "initials": "PS",
                    "quote": (
                        "Their structural edit transformed a scattered draft into a "
                        "focused, well-cited policy brief without losing my voice."
                    ),
                    "author": "Priya S.",
                    "context": "B.A. Public Policy • Capstone Seminar",
                },
            ],
            "metrics": [
                {"value": "98.4%", "label": "On-Time Delivery Rate"},
                {"value": "4.9 / 5", "label": "Verified Student Rating"},
                {"value": "50+", "label": "Academic Disciplines"},
                {"value": "100%", "label": "Confidential & Original"},
            ],
        },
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
        "pricing_cta": {
            "eyebrow": "Transparent Pricing",
            "title": "Fair, Deadline-Based Rates With Everything Included",
            "subtitle": (
                "Know what your assignment support costs before you commit. Every "
                "quote includes formatting, bibliography, and revision coverage."
            ),
            "tiers": [
                {
                    "name": "Standard Plan",
                    "turnaround": "5–7 Days",
                    "rate": "$14",
                    "unit": "per page / module",
                    "note": "Best value for semester papers, lab reports, and planned coursework.",
                    "featured": False,
                },
                {
                    "name": "Priority Plan",
                    "turnaround": "48–72 Hours",
                    "rate": "$19",
                    "unit": "per page / module",
                    "note": "Ideal for weekly assignments, case studies, and STEM problem sets.",
                    "featured": True,
                },
                {
                    "name": "Express Plan",
                    "turnaround": "24 Hours",
                    "rate": "$26",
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
            "primary_cta": {"label": "Calculate & Request Quote", "href": "#contact-cta"},
        },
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
                "href": "mailto:support@classassignmenthelp.example",
            },
            "guarantees": [
                "No obligation quote in under 15 minutes",
                "Clear scope & pricing before work starts",
                "Direct specialist matching by subject",
            ],
        },
    }
