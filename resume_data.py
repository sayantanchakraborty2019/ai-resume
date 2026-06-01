"""
resume_data.py
==============
Your ONLY source of truth. The AI knows nothing except what's here.

NOTE FROM SETUP: Some fields below were DRAFTED/ESTIMATED by AI because they
weren't in your PDF. Every one of those is tagged with  # REVIEW  -- go through
them and replace with your real values BEFORE you share the live link, so the
bot never tells a recruiter something untrue. Fields left as ""  (empty) make
the bot politely redirect the recruiter to your email instead of guessing.
"""

RESUME = {
    "name": "Sayantan Chakraborty",
    "title": "Senior Data Analyst",
    "location": "Bengaluru, India",
    "total_experience": "2 years 6 months",

    "contact": {
        "email": "sayantan.chakraborty2019@gmail.com",
        "phone": "+91 9123785851",
    },

    # Public profile links. Leave "" if you don't want to share one; the bot
    # will then point recruiters to your email instead of inventing a URL.
    "links": {
        "linkedin": "",     # REVIEW: paste your LinkedIn URL
        "github": "",       # REVIEW: paste your GitHub URL
        "portfolio": "",    # REVIEW: paste a portfolio/website URL if you have one
    },

    "summary": (
        "Data Analyst & Analytics Consultant with 1.5+ years of experience in "
        "Data Science, Business Analytics, and Machine Learning solutions. "
        "Skilled in conducting in-depth sales data analysis for reputed industrial "
        "companies, providing data-driven insights to guide strategic decision-making. "
        "Collaborates with teams to perform complex analyses, helping clients understand "
        "their real-time market position and optimize future marketing plans. Passionate "
        "about leveraging data science and ML algorithms to create impactful business "
        "strategies and drive growth."
    ),

    "skills": [
        "Consulting", "Data Analysis", "Python", "Data Validation", "Excel",
        "Power BI", "SQL DBA", "SQL", "Tableau", "Machine Learning",
        "Predictive Modeling", "Marketing Campaign Analytics", "PySpark",
    ],

    # Rough years of hands-on use per key skill.
    # REVIEW: these are estimates inferred from your 2.5 yrs experience -- adjust.
    "skill_experience": {
        "Python": "~2.5 years",
        "SQL": "~2.5 years",
        "Tableau": "~2 years",
        "Power BI": "~1.5 years",
        "Machine Learning": "~1.5 years",
        "PySpark": "~1 year",
        "Excel": "~2.5 years",
    },

    "experience": [
        {
            "role": "Senior Data Analyst",
            "company": "Tiger Analytics",
            "period": "Nov 2023 - Present",
            "details": (
                "Analyze sales data for reputed industrial companies, working with the "
                "team to conduct complex analyses that provide clients with strategic "
                "insights. Build data-driven narratives that help clients understand their "
                "real-time market position and make informed decisions for future marketing "
                "and business growth."
            ),
        },
        {
            "role": "Data Analyst",
            "company": "ET & IT",
            "period": "Jan 2023 - Nov 2023",
            "details": (
                "Data Extraction & Transformation: used SQL to extract data from various "
                "databases, ensuring data integrity and accuracy, and cleaned datasets for "
                "analysis. Data Analysis: used SQL to find patterns, trends and correlations, "
                "generating actionable insights. Reporting & Visualization: built reports, "
                "dashboards and visualizations to present findings to management."
            ),
        },
    ],

    "education": [
        {
            "qualification": "B.Tech / B.E.",
            "institution": "KIIT University, Bhubaneswar",
            "year": "2023",
            "branch": "",   # REVIEW: e.g. "Computer Science" / "Electronics"
            "score": "",    # REVIEW: e.g. "8.2 CGPA" or "82%"
        },
        {"qualification": "Class XII (12th)", "institution": "", "year": "2019"},
        {"qualification": "Class X (10th)", "institution": "", "year": "2017"},
    ],

    "languages": ["Bengali / Bangla", "English", "Hindi"],  # REVIEW: Hindi added as a guess

    "projects": [
        {
            "name": "HighRadius - B2B AI Invoice Management Application",
            "description": (
                "Built an AI-enabled FinTech B2B Invoice Management Application that predicts "
                "invoice payment dates using Machine Learning algorithms (SVR, Naive Bayes, KNN), "
                "along with data visualization and data pre-processing techniques."
            ),
        },
        {
            "name": "Loyalty Customer Acquisition Dashboard",
            "description": (
                "End-to-end Loyalty Customer Acquisition and Customer Journey Analytics solution "
                "to identify and target high-potential loyal customers across regions and divisions. "
                "Built a Python ML pipeline integrating transactional and behavioral data, with "
                "feature engineering on RFM metrics, customer tenure, engagement and product mix. "
                "Applied unsupervised learning for segmentation and predictive models to estimate "
                "Customer Lifetime Value (CLV) and loyalty propensity scores, surfaced in an "
                "interactive Tableau dashboard. Improved campaign targeting precision and reduced "
                "Customer Acquisition Cost (CAC)."
            ),
        },
        {
            "name": "Marketing ROI & Customer Intelligence Dashboard",
            "description": (
                "Designed an advanced dashboard using Python, PySpark, SQL and Tableau that lets "
                "marketing teams make data-driven decisions on promotional campaigns. Integrates "
                "RFM segmentation, CLV computation and customer journey analysis. Users can input "
                "campaign details (customer lists, dates) and automatically get insights on sales "
                "lift, channel performance and ROI across customer segments."
            ),
        },
        {
            "name": "Loyalty Program Analysis",
            "description": (
                "In-depth analysis of loyalty program enrollees, tracking weekly, monthly and "
                "quarterly trends in sales and orders. Used Python and ML to calculate CLV and "
                "identify high-value customers, with an interactive dashboard to monitor program "
                "performance and recommendations on which customers to retain or exclude to "
                "maximize long-term profitability."
            ),
        },
        {
            "name": "Marketing Analytics",
            "description": (
                "Led week-over-week analysis of client-run promotions using Python and PySpark. "
                "Processed large-scale sales data to measure promotional effectiveness and built "
                "an Excel-based interactive dashboard so clients could track performance metrics "
                "and optimize future marketing strategies."
            ),
        },
        {
            "name": "Credit Card Fraud Detection",
            "description": (
                "Built ML models (Logistic Regression, Decision Tree, Random Forest) with "
                "statistical techniques such as under-sampling to help recognize fraudulent "
                "credit card transactions so customers aren't charged for purchases they didn't make."
            ),
        },
    ],

    # ----- Recruiter-FAQ fields (mostly AI-drafted -- REVIEW each one) -----

    "industries": [
        "Industrial / manufacturing (sales analytics)",
        "Retail & consumer (loyalty programs)",
        "Marketing & promotions analytics",
        "FinTech (B2B invoice management)",
    ],  # REVIEW: trim/adjust to the domains you actually worked in

    "target_roles": [
        "AI Engineer", "Data Scientist", "Senior Data Analyst",
        "Analytics Consultant",
    ],  # REVIEW

    "career_goal": (
        "Growing from data analytics into AI / Machine Learning engineering. "
        "Currently learning to build production AI applications, including LLMs, "
        "RAG systems, and end-to-end ML pipelines."
    ),  # REVIEW: this matches your stated goal -- tweak the wording if you like

    "strengths": [
        "Turning complex data into clear, actionable business insights and stakeholder-ready stories",
        "Building end-to-end ML pipelines (segmentation, CLV, predictive & classification models)",
        "Strong SQL + Python data wrangling and dashboarding (Tableau, Power BI)",
    ],  # REVIEW

    "why_change": (
        "Looking to take on more advanced AI/ML engineering challenges and work on "
        "building intelligent, data-driven products end to end."
    ),  # REVIEW (optional -- set to "" to hide)

    "leadership": (
        "Works closely within analytics teams and with cross-functional client "
        "stakeholders to deliver projects."
    ),  # REVIEW: update if you have mentored/led people or a team size

    "key_achievements": [
        "Improved campaign targeting precision and reduced Customer Acquisition Cost (CAC) "
        "through a loyalty-acquisition ML solution.",
        "Delivered CLV and loyalty-propensity models embedded directly into Tableau for "
        "business users to prioritize high-value customers.",
    ],  # REVIEW: add real numbers/percentages where you can -- they impress recruiters

    "certifications": [],  # REVIEW: add any (e.g. "Google Data Analytics", "AWS ...") or leave empty

    "interests": [],  # REVIEW (optional): hobbies/interests for culture-fit questions

    # Availability / logistics. Empty "" => bot redirects to email.
    "availability": {
        "notice_period": "",                                   # REVIEW: e.g. "30 days", "Immediate"
        "relocation": "Open to relocating for the right opportunity.",   # REVIEW
        "work_mode": "Open to remote, hybrid, or onsite roles.",          # REVIEW
        "job_search_status": "Open to good opportunities.",              # REVIEW
    },

    # Compensation. Keep private (recommended). If you ever want the bot to share
    # numbers, set "disclose": True and fill current/expected.
    "compensation": {
        "disclose": False,
        "current": "",
        "expected": "",
        "note": (
            "Sayantan prefers to discuss compensation directly. Please reach out "
            "via his email for details."
        ),
    },
}