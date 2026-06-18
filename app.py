from pathlib import Path

import streamlit as st


BASE_DIR = Path(__file__).parent
ASSETS_DIR = BASE_DIR / "assets"
HERO_IMAGE = ASSETS_DIR / "integration-hero.png"
RESUME_FILE = ASSETS_DIR / "Rishabh_Jain_Resume.pdf"


PROFILE = {
    "name": "Rishabh Jain",
    "role": "Senior Software Engineer - Integration Developer",
    "email": "rishabh.15434@gmail.com",
    "phone": "+91 84472 49280",
    "location": "India",
    "summary": (
        "I design, migrate, and operate API-led middleware across MuleSoft, "
        "Boomi, and Azure Logic Apps, connecting ERPs, CRMs, queues, files, "
        "and cloud platforms with clean contracts and reliable production support."
    ),
}

METRICS = [
    ("7+", "Years in middleware and integration engineering"),
    ("4", "Integration certifications across MuleSoft and Boomi"),
    ("85%", "Error reduction delivered through Boomi monitoring dashboard"),
    ("4", "Engineers led for end-to-end product delivery"),
]

EXPERIENCE = [
    {
        "period": "Jul 2025 - Present",
        "title": "Senior Software Engineer",
        "company": "Encora Pvt. Ltd., Chennai",
        "details": (
            "Senior MuleSoft developer working on API-led connectivity, policy "
            "management, API design, technical documentation, and requirement gathering."
        ),
    },
    {
        "period": "Aug 2023 - Jul 2025",
        "title": "Professional Integration Developer",
        "company": "Billennium India Pvt. Ltd., Pune",
        "details": (
            "Led a 4-member team, drove on-premise to RTF migration, gathered "
            "requirements, built common error notification systems, reviewed RAML "
            "and code, and managed deployments."
        ),
    },
    {
        "period": "May 2023 - Aug 2023",
        "title": "Integration Developer",
        "company": "Sirion Pvt. Ltd., Gurugram",
        "details": (
            "Developed contract integrations with Nifi, led testing and design "
            "activities, and helped manage contract statuses to reduce risk and "
            "improve compliance."
        ),
    },
    {
        "period": "Jul 2021 - May 2023",
        "title": "Senior Integration Developer",
        "company": "CyntraLabs Pvt. Ltd., Noida",
        "details": (
            "Built MuleSoft solutions using API-led architecture, reviewed integrations "
            "across ActiveCampaign, FreshDesk, Snowflake, Segment, files, queues, "
            "and databases, and resolved complex production issues."
        ),
    },
    {
        "period": "Jun 2019 - Jun 2021",
        "title": "System Engineer",
        "company": "Tata Consultancy Services, Bangalore",
        "details": (
            "Administered Boomi infrastructure, managed roles and licenses, resolved "
            "production issues, and delivered integration solutions for automated "
            "data exchange."
        ),
    },
]

PROJECTS = [
    {
        "type": "Runtime migration",
        "name": "On-Premise to RTF Migration",
        "details": (
            "Coordinated multi-team migration of APIs from on-premise runtime to RTF, "
            "with rigorous testing and load testing to protect availability and "
            "delivery confidence."
        ),
    },
    {
        "type": "Azure Logic Apps",
        "name": "B2B Order Management",
        "details": (
            "Built integrations for orders, purchase orders, receipts, and shipments, "
            "using Azure Functions and Liquid transformations to push transactions "
            "to EPICOR."
        ),
    },
    {
        "type": "MuleSoft modernization",
        "name": "Python to MuleSoft CDP",
        "details": (
            "Migrated Python scripts to MuleSoft without consumer disruption, "
            "consolidating HTTP, CSV, and Snowflake sources into a customer data platform."
        ),
    },
    {
        "type": "EDI transformation",
        "name": "I-way to MuleSoft",
        "details": (
            "Rebuilt interfaces in MuleSoft while preserving upstream and downstream "
            "systems, mapping EDI formats to XML and JSON with MuleSoft best practices."
        ),
    },
    {
        "type": "Monitoring",
        "name": "Boomi Dashboard",
        "details": (
            "Integrated Boomi transaction data with Qlik dashboards for retry tracking, "
            "success and error analysis, transaction detail, ownership visibility, "
            "and faster issue resolution."
        ),
    },
    {
        "type": "Salesforce loading",
        "name": "CRC to ECM Data Loading",
        "details": (
            "Loaded complex non-profit CRM data from S3 Excel files into Salesforce by "
            "transforming data through Groovy, CSV staging, mapping rules, and object sequencing."
        ),
    },
]

SKILLS = {
    "Integration": [
        "Mule ESB",
        "MuleSoft SDK",
        "Boomi",
        "Azure Logic Apps",
        "Nifi",
        "API-led connectivity",
        "RESTful APIs",
        "SOAP APIs",
        "HTTP",
        "SFTP",
        "FTP",
        "JMS",
        "ActiveMQ",
        "SQS",
        "Service Bus",
        "Atom Queue",
    ],
    "Data": [
        "Salesforce",
        "NetSuite",
        "Snowflake",
        "Oracle",
        "SQL",
        "EPICOR",
        "SFMC",
        "Google Drive",
        "DataWeave",
        "RAML",
        "YAML",
        "JSON",
        "XML",
        "CSV",
        "Excel",
        "EDI",
        "Liquid",
        "Groovy scripting",
    ],
    "Tools": [
        "Anypoint Studio",
        "Anypoint Platform",
        "Postman",
        "Maven",
        "Git",
        "Bitbucket",
        "Jira",
        "Confluence",
        "Java 8+",
        "Python",
        "Microservices",
        "SDLC",
        "Agile delivery",
    ],
}

CERTIFICATIONS = [
    "MuleSoft Certified Developer Level 1",
    "MuleSoft Certified Platform Architect Level 1",
    "Boomi Associate Developer",
    "Boomi Professional Developer",
]

EDUCATION = [
    "M.Tech in AI/ML, BITS Pilani WILP, 2025-2027, pursuing",
    "B.Tech in Electronics and Communication Engineering, KNIT Sultanpur, 2015-2019",
    "Class XII, Dron Public School, Meerut",
    "Class X, Jawahar Navodaya Vidyalaya, Meerut",
]


st.set_page_config(
    page_title=f"{PROFILE['name']} | Portfolio",
    page_icon="RJ",
    layout="wide",
    initial_sidebar_state="expanded",
)


def inject_css() -> None:
    st.markdown(
        """
        <style>
            :root {
                --bg: #0d1111;
                --panel: #151d1b;
                --panel-soft: #1b2623;
                --ink: #f6f3eb;
                --muted: #bac4bf;
                --teal: #49c5b6;
                --amber: #e2a44f;
                --line: rgba(255, 255, 255, 0.12);
            }

            .stApp {
                background: var(--bg);
                color: var(--ink);
            }

            [data-testid="stHeader"] {
                background: transparent;
            }

            [data-testid="stSidebar"] {
                background: #111715;
                border-right: 1px solid var(--line);
            }

            [data-testid="stSidebar"] * {
                color: var(--ink);
            }

            h1, h2, h3, p, li, label, span {
                letter-spacing: 0;
            }

            h1 {
                font-size: clamp(2.4rem, 6vw, 5.6rem);
                line-height: 0.98;
                margin-bottom: 1rem;
            }

            h2 {
                font-size: clamp(1.8rem, 3vw, 3.2rem);
                line-height: 1.05;
                margin-top: 1rem;
            }

            h3 {
                font-size: 1.16rem;
            }

            a {
                color: var(--teal) !important;
                text-decoration: none;
            }

            .eyebrow {
                color: var(--amber);
                font-size: 0.78rem;
                font-weight: 800;
                text-transform: uppercase;
            }

            .hero {
                min-height: 74vh;
                display: flex;
                align-items: center;
                padding: clamp(2.4rem, 7vw, 6rem) 0 clamp(1.8rem, 4vw, 3rem);
            }

            .hero-copy {
                color: var(--muted);
                font-size: 1.18rem;
                max-width: 760px;
            }

            .metric, .project-card, .skill-card, .credential-card, .experience-card {
                background: rgba(255, 255, 255, 0.055);
                border: 1px solid var(--line);
                border-radius: 8px;
                height: 100%;
                padding: 1.2rem;
            }

            .metric strong {
                color: var(--teal);
                display: block;
                font-size: clamp(2rem, 4vw, 3.8rem);
                line-height: 1;
                margin-bottom: 0.65rem;
            }

            .metric span, .project-card p, .skill-card p, .experience-card p {
                color: var(--muted);
            }

            .project-type, .period {
                color: var(--amber);
                font-size: 0.86rem;
                font-weight: 800;
                margin-bottom: 0.35rem;
            }

            .company {
                color: var(--teal);
                font-weight: 800;
                margin-bottom: 0.55rem;
            }

            .section {
                padding: clamp(2.6rem, 7vw, 5.5rem) 0;
            }

            .profile-box {
                background: linear-gradient(135deg, rgba(73, 197, 182, 0.14), rgba(226, 164, 79, 0.11));
                border: 1px solid var(--line);
                border-radius: 8px;
                color: var(--muted);
                padding: 1.35rem;
            }

            .skill-pill {
                background: rgba(73, 197, 182, 0.12);
                border: 1px solid rgba(73, 197, 182, 0.26);
                border-radius: 999px;
                color: var(--ink);
                display: inline-block;
                font-size: 0.9rem;
                font-weight: 700;
                margin: 0.25rem 0.3rem 0.25rem 0;
                padding: 0.35rem 0.7rem;
            }

            .contact-panel {
                background: var(--panel-soft);
                border: 1px solid var(--line);
                border-radius: 8px;
                padding: 1.4rem;
            }

            .stDownloadButton button, .stLinkButton a {
                border-radius: 999px;
                font-weight: 800;
            }

            .stDownloadButton button {
                background: var(--teal);
                border: 0;
                color: #07100f;
            }

            .stLinkButton a {
                border-color: rgba(255, 255, 255, 0.22);
            }

            div[data-testid="stHorizontalBlock"] {
                align-items: stretch;
            }
        </style>
        """,
        unsafe_allow_html=True,
    )


def card(html: str) -> None:
    st.markdown(html, unsafe_allow_html=True)


def sidebar() -> None:
    with st.sidebar:
        st.markdown("## Rishabh Jain")
        st.caption("Senior Integration Developer")
        st.markdown("[Email](mailto:rishabh.15434@gmail.com)")
        st.markdown("[Call](tel:+918447249280)")
        st.divider()
        page = st.radio(
            "Portfolio sections",
            ["Overview", "Experience", "Projects", "Skills", "Credentials", "Contact"],
            label_visibility="collapsed",
        )
        st.divider()
        if RESUME_FILE.exists():
            st.download_button(
                "Download resume",
                RESUME_FILE.read_bytes(),
                file_name="Rishabh_Jain_Resume.pdf",
                mime="application/pdf",
                key="sidebar_resume_download",
                use_container_width=True,
            )
        return page


def render_hero() -> None:
    left, right = st.columns([1.22, 0.78], gap="large")
    with left:
        st.markdown(
            f"""
            <section class="hero">
              <div>
                <p class="eyebrow">{PROFILE['role']}</p>
                <h1>Building resilient integration layers for enterprise systems.</h1>
                <p class="hero-copy">{PROFILE['summary']}</p>
              </div>
            </section>
            """,
            unsafe_allow_html=True,
        )
        action_a, action_b = st.columns([0.42, 0.58])
        with action_a:
            st.link_button("Contact me", f"mailto:{PROFILE['email']}", use_container_width=True)
        with action_b:
            if RESUME_FILE.exists():
                st.download_button(
                    "Download resume",
                    RESUME_FILE.read_bytes(),
                    file_name="Rishabh_Jain_Resume.pdf",
                    mime="application/pdf",
                    key="hero_resume_download",
                    use_container_width=True,
                )
    with right:
        if HERO_IMAGE.exists():
            st.image(str(HERO_IMAGE), use_container_width=True)


def render_metrics() -> None:
    cols = st.columns(4)
    for col, (value, label) in zip(cols, METRICS):
        with col:
            card(f'<div class="metric"><strong>{value}</strong><span>{label}</span></div>')


def render_profile() -> None:
    st.markdown('<div class="section">', unsafe_allow_html=True)
    st.markdown('<p class="eyebrow">Profile</p>', unsafe_allow_html=True)
    st.header("Integration specialist with architecture depth and production discipline.")
    st.markdown(
        """
        <div class="profile-box">
          My work focuses on API-led connectivity, runtime migration, API policy management,
          data transformation, and operational reliability. I have built integrations across
          Salesforce, Snowflake, NetSuite, EPICOR, SFTP, JMS, SQS, ActiveMQ, Google Drive,
          databases, REST, SOAP, EDI, CSV, XML, JSON, and Excel workflows.
          <br><br>
          I am comfortable across discovery, solution documentation, RAML review, DataWeave
          implementation, deployment planning, troubleshooting, and post-release support.
          Current focus: senior MuleSoft development and platform architecture while pursuing
          an M.Tech in AI/ML through BITS Pilani WILP.
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.markdown("</div>", unsafe_allow_html=True)


def render_experience() -> None:
    st.markdown('<p class="eyebrow">Experience</p>', unsafe_allow_html=True)
    st.header("From delivery ownership to platform migration.")
    for item in EXPERIENCE:
        card(
            f"""
            <div class="experience-card">
              <div class="period">{item['period']}</div>
              <h3>{item['title']}</h3>
              <div class="company">{item['company']}</div>
              <p>{item['details']}</p>
            </div>
            """
        )
        st.write("")


def render_projects() -> None:
    st.markdown('<p class="eyebrow">Selected Projects</p>', unsafe_allow_html=True)
    st.header("Migration, observability, and data movement at enterprise scale.")
    for row_start in range(0, len(PROJECTS), 3):
        cols = st.columns(3)
        for col, project in zip(cols, PROJECTS[row_start : row_start + 3]):
            with col:
                card(
                    f"""
                    <div class="project-card">
                      <div class="project-type">{project['type']}</div>
                      <h3>{project['name']}</h3>
                      <p>{project['details']}</p>
                    </div>
                    """
                )


def render_skills() -> None:
    st.markdown('<p class="eyebrow">Skills</p>', unsafe_allow_html=True)
    st.header("A practical stack for connected systems.")
    selected = st.segmented_control(
        "Skill category",
        ["All", *SKILLS.keys()],
        default="All",
        label_visibility="collapsed",
    )
    categories = SKILLS.keys() if selected == "All" else [selected]
    for category in categories:
        st.subheader(category)
        pills = "".join(f'<span class="skill-pill">{skill}</span>' for skill in SKILLS[category])
        card(f'<div class="skill-card">{pills}</div>')


def render_credentials() -> None:
    st.markdown('<p class="eyebrow">Credentials</p>', unsafe_allow_html=True)
    st.header("Certifications and education.")
    cert_col, edu_col = st.columns(2)
    with cert_col:
        items = "".join(f"<li>{item}</li>" for item in CERTIFICATIONS)
        card(f'<div class="credential-card"><h3>Certifications</h3><ul>{items}</ul></div>')
    with edu_col:
        items = "".join(f"<li>{item}</li>" for item in EDUCATION)
        card(f'<div class="credential-card"><h3>Education</h3><ul>{items}</ul></div>')


def render_contact() -> None:
    st.markdown('<p class="eyebrow">Contact</p>', unsafe_allow_html=True)
    st.header("Let us connect the systems that keep work moving.")
    st.markdown(
        """
        <div class="contact-panel">
          Available for senior integration engineering roles, MuleSoft platform work,
          API modernization, migration programs, and production reliability initiatives.
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.write("")
    col_a, col_b = st.columns(2)
    with col_a:
        st.link_button(PROFILE["email"], f"mailto:{PROFILE['email']}", use_container_width=True)
    with col_b:
        st.link_button(PROFILE["phone"], "tel:+918447249280", use_container_width=True)


def main() -> None:
    inject_css()
    page = sidebar()

    if page == "Overview":
        render_hero()
        render_metrics()
        render_profile()
        render_projects()
        render_contact()
    elif page == "Experience":
        render_experience()
    elif page == "Projects":
        render_projects()
    elif page == "Skills":
        render_skills()
    elif page == "Credentials":
        render_credentials()
    elif page == "Contact":
        render_contact()


if __name__ == "__main__":
    main()
