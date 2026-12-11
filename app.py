from datetime import date, timedelta
from pathlib import Path

import altair as alt
import pandas as pd
import streamlit as st


st.set_page_config(
    page_title="Student Study Planner",
    page_icon="📚",
    layout="wide",
)


# Readable colors and page styling
st.markdown(
    """
    <style>
    :root {
        color-scheme: light;
        --primary-color: #6541dc;
        --background-color: #f7f8ff;
        --secondary-background-color: #eef2ff;
        --text-color: #172554;
    }

    html, body, [data-testid="stAppViewContainer"], .stApp {
        color-scheme: light !important;
        background: #f7f8ff !important;
        color: #172554 !important;
    }

    [data-testid="stMain"] {
        background: linear-gradient(135deg, #f7f7ff, #f0f9ff 55%, #fff7ed) !important;
    }

    .block-container {
        max-width: 1450px;
        padding-top: 2rem;
        padding-bottom: 3rem;
    }

    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #eef0ff, #e9f7fb 75%, #f4f0ff) !important;
    }

    [data-testid="stAppViewContainer"] p,
    [data-testid="stAppViewContainer"] label,
    [data-testid="stAppViewContainer"] h1,
    [data-testid="stAppViewContainer"] h2,
    [data-testid="stAppViewContainer"] h3,
    [data-testid="stAppViewContainer"] h4,
    [data-testid="stSidebar"],
    [data-testid="stSidebar"] p,
    [data-testid="stSidebar"] label,
    [data-testid="stSidebar"] h1,
    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] h3,
    [data-testid="stSidebar"] h4,
    [data-testid="stWidgetLabel"] {
        color: #172554 !important;
    }

    .hero-card {
        padding: 1.5rem 1.8rem;
        border-radius: 24px;
        margin-bottom: 1rem;
        background: linear-gradient(115deg, #6039d8, #8056e9 48%, #20a6a6);
        box-shadow: 0 14px 36px rgba(81, 65, 160, 0.22);
    }

    .hero-card h1 {
        color: #ffffff !important;
        font-size: 2.1rem;
        margin: 0 0 0.35rem 0;
    }

    .hero-card p {
        color: #f2efff !important;
        font-size: 1.03rem;
        margin: 0;
    }

    input, textarea,
    [data-baseweb="select"] > div,
    [data-baseweb="select"] input {
        color: #172554 !important;
        background-color: #ffffff !important;
        -webkit-text-fill-color: #172554 !important;
    }

    input::placeholder, textarea::placeholder {
        color: #64748b !important;
        opacity: 1 !important;
        -webkit-text-fill-color: #64748b !important;
    }

    input[type="date"] {
        color-scheme: light !important;
    }

    [data-testid="stFileUploaderDropzone"] {
        background: #ffffff !important;
        border: 2px dashed #7182a8 !important;
    }

    [data-testid="stFileUploaderDropzone"] * {
        color: #172554 !important;
    }

    [data-testid="stFileUploaderDropzone"] button {
        background: #6541dc !important;
        color: #ffffff !important;
    }

    [data-testid="stFileUploaderDropzone"] button * {
        color: #ffffff !important;
    }

    [data-testid="stRadio"] label,
    [data-testid="stCheckbox"] label {
        color: #172554 !important;
    }

    [data-testid="stMetric"] {
        background: #ffffff !important;
        border: 1px solid #e2e8f0;
        padding: 1rem;
        border-radius: 18px;
        box-shadow: 0 7px 20px rgba(36, 54, 91, 0.07);
    }

    [data-testid="stMetricLabel"] {
        color: #53627f !important;
    }

    [data-testid="stMetricValue"] {
        color: #4c35b5 !important;
    }

    .stButton button,
    .stDownloadButton button,
    [data-testid="stFormSubmitButton"] button {
        color: #ffffff !important;
        background: linear-gradient(100deg, #6541dc, #388fca) !important;
        border: 0;
        border-radius: 12px;
        font-weight: 650;
    }

    [data-testid="stAlert"],
    div[role="alert"] {
        background-color: #eaf2ff !important;
        color: #172554 !important;
        border: 1px solid #bfd3f5 !important;
    }

    [data-testid="stAlert"] *,
    div[role="alert"] * {
        color: #172554 !important;
        opacity: 1 !important;
    }

    table.study-table {
        width: 100%;
        border-collapse: collapse;
        background: #ffffff;
        color: #172554;
        border-radius: 12px;
        overflow: hidden;
        font-size: 0.92rem;
    }

    table.study-table th {
        background: #e8eaff;
        color: #172554;
        text-align: left;
        padding: 0.7rem;
        border-bottom: 2px solid #cbd5e1;
    }

    table.study-table td {
        color: #172554;
        padding: 0.65rem;
        border-bottom: 1px solid #e2e8f0;
    }

    table.study-table tr:nth-child(even) {
        background: #f8faff;
    }

    [data-testid="stVegaLiteChart"],
    [data-testid="stArrowVegaLiteChart"] {
        background: #ffffff !important;
        border-radius: 14px;
        padding: 0.5rem;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


COLUMNS = [
    "Student",
    "Subject",
    "Study Date",
    "Hours",
    "Planned Hours",
    "Score (%)",
    "Status",
    "Notes",
]


SAMPLE_DATA = [
    ["Aarav", "Mathematics", date.today() - timedelta(days=6), 2.0, 2.0, 78, "Completed", "Algebra practice"],
    ["Aarav", "Python Programming", date.today() - timedelta(days=5), 2.5, 2.0, 85, "Completed", "Functions and lists"],
    ["Aarav", "Statistics", date.today() - timedelta(days=4), 1.5, 2.0, 72, "Completed", "Probability revision"],
    ["Aarav", "Mathematics", date.today() - timedelta(days=3), 2.0, 2.0, 81, "Completed", "Linear equations"],
    ["Aarav", "Python Programming", date.today() - timedelta(days=2), 1.0, 2.0, 88, "Completed", "Pandas basics"],
    ["Aarav", "Statistics", date.today() - timedelta(days=1), 2.0, 2.0, 76, "Completed", "Measures of spread"],
    ["Aarav", "Mathematics", date.today(), 0.0, 1.5, None, "Planned", "Revise matrices"],
    ["Aarav", "Python Programming", date.today() + timedelta(days=1), 0.0, 2.0, None, "Planned", "Build a small app"],
]


# Standardize name spacing and capitalization so equivalent names match.
def clean_student_name(value):
    return " ".join(str(value).split()).title()


# Automatically save records beside app.py.
DATA_FILE = Path(__file__).with_name("student_study_records.csv")


def load_records():
    """Load saved records, or use sample records if no saved file exists."""
    if DATA_FILE.exists():
        try:
            saved = pd.read_csv(DATA_FILE)

            if all(column in saved.columns for column in COLUMNS):
                saved = saved[COLUMNS].copy()
                saved["Student"] = saved["Student"].map(clean_student_name)
                saved["Study Date"] = (
                    pd.to_datetime(saved["Study Date"], errors="coerce").dt.date
                )
                saved["Hours"] = pd.to_numeric(saved["Hours"], errors="coerce")
                saved["Planned Hours"] = pd.to_numeric(
                    saved["Planned Hours"], errors="coerce"
                )
                saved["Score (%)"] = pd.to_numeric(
                    saved["Score (%)"], errors="coerce"
                )

                if saved["Study Date"].notna().all():
                    return saved
        except Exception:
            pass

    return pd.DataFrame(SAMPLE_DATA, columns=COLUMNS)


def save_records():
    """Save current records to the local CSV file."""
    st.session_state.records.to_csv(DATA_FILE, index=False)


if "records" not in st.session_state:
    st.session_state.records = load_records()
else:
    # Also clean records already held in the current Streamlit session.
    st.session_state.records["Student"] = (
        st.session_state.records["Student"].map(clean_student_name)
    )


# Page heading
st.markdown(
    """
    <div class="hero-card">
        <h1>📚 Your Study Planner</h1>
        <p>Plan with purpose · track your progress · celebrate every focused session</p>
    </div>
    """,
    unsafe_allow_html=True,
)

st.caption("Organise study time, record progress, and review your academic results.")


# Sidebar settings
st.sidebar.header("Your workspace")

weekly_goal = st.sidebar.slider(
    "Weekly study goal (hours)",
    min_value=2,
    max_value=40,
    value=12,
    step=1,
)

st.sidebar.caption("Progress is based on completed sessions from the past 7 days.")


# CSV import
st.sidebar.subheader("Import study records")

uploaded_file = st.sidebar.file_uploader(
    "Choose a CSV file",
    type=["csv"],
)

if uploaded_file is not None:
    if st.sidebar.button("Import CSV", use_container_width=True):
        try:
            imported = pd.read_csv(uploaded_file)
            missing = [
                column for column in COLUMNS
                if column not in imported.columns
            ]

            if missing:
                st.sidebar.error("Missing columns: " + ", ".join(missing))
            else:
                imported = imported[COLUMNS].copy()
                imported["Student"] = imported["Student"].map(clean_student_name)
                imported["Study Date"] = (
                    pd.to_datetime(imported["Study Date"], errors="coerce").dt.date
                )
                imported["Hours"] = pd.to_numeric(imported["Hours"], errors="coerce")
                imported["Planned Hours"] = pd.to_numeric(
                    imported["Planned Hours"], errors="coerce"
                )
                imported["Score (%)"] = pd.to_numeric(
                    imported["Score (%)"], errors="coerce"
                )

                if imported["Study Date"].isna().any():
                    st.sidebar.error("The CSV contains an invalid date.")
                elif imported[["Hours", "Planned Hours"]].isna().any().any():
                    st.sidebar.error("Check the hour values in the CSV.")
                elif (imported["Hours"] < 0).any():
                    st.sidebar.error("Study hours cannot be negative.")
                elif (imported["Planned Hours"] <= 0).any():
                    st.sidebar.error("Planned hours must be greater than 0.")
                elif not imported["Status"].isin(["Planned", "Completed"]).all():
                    st.sidebar.error("Status must be Planned or Completed.")
                elif not imported["Score (%)"].dropna().between(0, 100).all():
                    st.sidebar.error("Scores must be between 0 and 100.")
                else:
                    st.session_state.records = imported
                    save_records()
                    st.sidebar.success(f"Imported {len(imported)} records.")
                    st.rerun()

        except Exception as error:
            st.sidebar.error(f"Could not read the CSV: {error}")


# Restore fictional sample records
if st.sidebar.button("Restore sample data", use_container_width=True):
    st.session_state.records = pd.DataFrame(SAMPLE_DATA, columns=COLUMNS)
    save_records()
    st.rerun()


# Dashboard filters
records = st.session_state.records.copy()

st.header("Study overview")

student_col, subject_col, date_col = st.columns([1.2, 1.2, 1])

students = sorted(records["Student"].dropna().unique())
subjects = sorted(records["Subject"].dropna().unique())

with student_col:
    student_filter = st.selectbox("Student", ["All students"] + students)

with subject_col:
    subject_filter = st.selectbox("Subject", ["All subjects"] + subjects)

with date_col:
    date_filter = st.radio(
        "Date range",
        ["All dates", "Next 7 days", "Past 7 days"],
    )


# Apply selected filters
filtered = records.copy()

if student_filter != "All students":
    filtered = filtered[filtered["Student"] == student_filter]

if subject_filter != "All subjects":
    filtered = filtered[filtered["Subject"] == subject_filter]

if date_filter == "Next 7 days":
    filtered = filtered[
        filtered["Study Date"].between(
            date.today(),
            date.today() + timedelta(days=7),
        )
    ]
elif date_filter == "Past 7 days":
    filtered = filtered[
        filtered["Study Date"].between(
            date.today() - timedelta(days=7),
            date.today(),
        )
    ]


# Calculate dashboard figures
completed = filtered[filtered["Status"] == "Completed"]

total_hours = float(completed["Hours"].sum()) if not completed.empty else 0.0
average_score = (
    completed["Score (%)"].dropna().mean()
    if not completed.empty
    else None
)
completion_rate = len(completed) / len(filtered) * 100 if len(filtered) else 0


# Display metrics
metric1, metric2, metric3, metric4 = st.columns(4)

metric1.metric("Study hours completed", f"{total_hours:.1f}")
metric2.metric(
    "Average score",
    "—" if average_score is None or pd.isna(average_score)
    else f"{average_score:.1f}%",
)
metric3.metric("Sessions completed", str(len(completed)))
metric4.metric("Completion rate", f"{completion_rate:.0f}%")


# Weekly goal progress
week_start = date.today() - timedelta(days=6)

this_week = records[
    (records["Status"] == "Completed")
    & records["Study Date"].between(week_start, date.today())
]

week_hours = float(this_week["Hours"].sum()) if not this_week.empty else 0.0
progress = min(week_hours / weekly_goal, 1.0)

st.markdown(f"**This week’s goal:** {week_hours:.1f} of {weekly_goal} hours")
st.progress(progress, text="Keep going — every study session counts!")


# Bar chart: completed study hours by subject
chart_left, chart_right = st.columns(2)

with chart_left:
    st.subheader("Study hours by subject")

    if completed.empty:
        st.info("Complete a study session to see this chart.")
    else:
        hours_data = completed.groupby("Subject", as_index=False)["Hours"].sum()

        hours_chart = (
            alt.Chart(hours_data)
            .mark_bar(
                color="#7353dc",
                cornerRadiusTopLeft=6,
                cornerRadiusTopRight=6,
            )
            .encode(
                x=alt.X("Subject:N", sort="-y", title="Subject"),
                y=alt.Y("Hours:Q", title="Completed hours"),
                tooltip=["Subject", "Hours"],
            )
            .properties(height=320, background="#ffffff")
            .configure_axis(
                labelColor="#334155",
                titleColor="#172554",
                gridColor="#e2e8f0",
            )
            .configure_view(strokeOpacity=0)
        )

        st.altair_chart(hours_chart, use_container_width=True)


# Scatter chart: hours compared with scores
with chart_right:
    st.subheader("Study hours and scores")

    scored = completed.dropna(subset=["Score (%)"])

    if scored.empty:
        st.info("Add a score to a completed session to see this chart.")
    else:
        score_chart = (
            alt.Chart(scored)
            .mark_circle(size=150, opacity=0.8)
            .encode(
                x=alt.X("Hours:Q", title="Hours studied"),
                y=alt.Y(
                    "Score (%):Q",
                    title="Score (%)",
                    scale=alt.Scale(domain=[0, 100]),
                ),
                color=alt.Color("Subject:N", title="Subject"),
                tooltip=["Student", "Subject", "Hours", "Score (%)"],
            )
            .properties(height=320, background="#ffffff")
            .configure_axis(
                labelColor="#334155",
                titleColor="#172554",
                gridColor="#e2e8f0",
            )
            .configure_legend(
                labelColor="#172554",
                titleColor="#172554",
            )
            .configure_view(strokeOpacity=0)
        )

        st.altair_chart(score_chart, use_container_width=True)


# Detailed donut chart: completed study time by subject
st.subheader("Study time distribution by subject")

if completed.empty:
    st.info("Complete a study session to see the study-time donut chart.")
else:
    donut_data = completed.groupby("Subject", as_index=False)["Hours"].sum()
    donut_data = donut_data[donut_data["Hours"] > 0].copy()

    if donut_data.empty:
        st.info("Add completed study hours to see the study-time donut chart.")
    else:
        total_study_hours = float(donut_data["Hours"].sum())
        donut_data["Share"] = donut_data["Hours"] / total_study_hours
        donut_data = donut_data.sort_values("Hours", ascending=False)

        donut_col, breakdown_col = st.columns([1.5, 1])

        with donut_col:
            donut_chart = (
                alt.Chart(donut_data)
                .mark_arc(
                    innerRadius=90,
                    outerRadius=155,
                    padAngle=0.035,
                    cornerRadius=6,
                )
                .encode(
                    theta=alt.Theta("Hours:Q", stack=True),
                    color=alt.Color(
                        "Subject:N",
                        title="Subject",
                        scale=alt.Scale(scheme="tableau10"),
                        legend=alt.Legend(
                            orient="bottom",
                            titleFontSize=13,
                            labelFontSize=12,
                        ),
                    ),
                    tooltip=[
                        alt.Tooltip("Subject:N", title="Subject"),
                        alt.Tooltip(
                            "Hours:Q",
                            title="Completed hours",
                            format=".1f",
                        ),
                        alt.Tooltip(
                            "Share:Q",
                            title="Share of study time",
                            format=".1%",
                        ),
                    ],
                )
                .properties(
                    height=390,
                    background="#ffffff",
                    title=alt.Title(
                        "Completed study time by subject",
                        color="#172554",
                        fontSize=16,
                    ),
                )
                .configure_view(strokeOpacity=0)
                .configure_legend(
                    labelColor="#172554",
                    titleColor="#172554",
                )
            )

            st.altair_chart(donut_chart, use_container_width=True)

        with breakdown_col:
            st.markdown("### Your study-time summary")
            st.metric("Total completed hours", f"{total_study_hours:.1f}")
            st.metric("Subjects studied", str(len(donut_data)))

            top_subject = donut_data.iloc[0]
            st.markdown(
                f"**Most studied:** {top_subject['Subject']} "
                f"({top_subject['Hours']:.1f} hours)"
            )

            st.markdown("#### Share by subject")
            for _, row in donut_data.iterrows():
                share = float(row["Share"])
                st.markdown(
                    f"**{row['Subject']}** — "
                    f"{row['Hours']:.1f} hours ({share:.0%})"
                )
                st.progress(share)


# Show the filtered records
st.subheader("Study records")

if filtered.empty:
    st.info("No records match the selected filters.")
else:
    table_html = filtered.sort_values(
        "Study Date",
        ascending=False,
    ).to_html(
        index=False,
        classes="study-table",
        escape=True,
    )
    st.markdown(table_html, unsafe_allow_html=True)


# Add, edit, or delete study sessions
st.header("Plan or update a session")

action = st.radio(
    "Choose an action",
    ["Add a session", "Edit a session", "Delete a session"],
    horizontal=True,
)


if action == "Add a session":
    with st.form("add_form", clear_on_submit=True):
        col1, col2, col3 = st.columns(3)

        student_name = col1.text_input(
            "Student name",
            placeholder="For example, Tanvi Aggarwal",
        )
        subject_name = col2.text_input(
            "Subject",
            placeholder="For example, Python Programming",
        )
        study_date = col3.date_input("Study date", value=date.today())

        col4, col5, col6 = st.columns(3)

        hours = col4.number_input(
            "Hours completed",
            min_value=0.0,
            max_value=24.0,
            value=0.0,
            step=0.5,
        )
        planned_hours = col5.slider(
            "Planned hours",
            min_value=0.5,
            max_value=8.0,
            value=2.0,
            step=0.5,
        )
        status = col6.selectbox("Session status", ["Planned", "Completed"])

        score = st.number_input(
            "Score (%) — enter 0 if not assessed",
            min_value=0,
            max_value=100,
            value=0,
        )
        notes = st.text_input("Notes", placeholder="Topics or tasks")

        add_button = st.form_submit_button("Add session", type="primary")

    if add_button:
        if not student_name.strip() or not subject_name.strip():
            st.error("Please enter both a student name and a subject.")
        elif status == "Completed" and hours <= 0:
            st.error("A completed session needs more than 0 study hours.")
        elif status == "Planned" and hours > 0:
            st.error("For a planned session, completed hours should be 0.")
        else:
            new_record = {
                "Student": clean_student_name(student_name),
                "Subject": " ".join(subject_name.split()),
                "Study Date": study_date,
                "Hours": hours,
                "Planned Hours": planned_hours,
                "Score (%)": score if score > 0 else None,
                "Status": status,
                "Notes": notes.strip(),
            }

            st.session_state.records = pd.concat(
                [
                    st.session_state.records,
                    pd.DataFrame([new_record]),
                ],
                ignore_index=True,
            )
            save_records()
            st.success("Study session added and saved.")
            st.rerun()


elif action == "Edit a session":
    if records.empty:
        st.info("There are no records to edit.")
    else:
        choices = [
            f"{index}: {row['Student']} — {row['Subject']} — "
            f"{row['Study Date']} — {row['Status']}"
            for index, row in records.iterrows()
        ]

        choice = st.selectbox("Choose a record to edit", choices)
        row_index = int(choice.split(":", 1)[0])
        row = st.session_state.records.loc[row_index]

        with st.form("edit_form"):
            col1, col2, col3 = st.columns(3)

            edit_student = col1.text_input(
                "Student name",
                value=str(row["Student"]),
            )
            edit_subject = col2.text_input(
                "Subject",
                value=str(row["Subject"]),
            )

            saved_date = row["Study Date"]
            if not isinstance(saved_date, date):
                saved_date = date.today()

            edit_date = col3.date_input("Study date", value=saved_date)

            col4, col5, col6 = st.columns(3)

            edit_hours = col4.number_input(
                "Hours completed",
                min_value=0.0,
                max_value=24.0,
                value=float(row["Hours"]),
                step=0.5,
            )

            planned_value = max(
                0.5,
                min(8.0, float(row["Planned Hours"])),
            )
            edit_planned = col5.slider(
                "Planned hours",
                min_value=0.5,
                max_value=8.0,
                value=planned_value,
                step=0.5,
            )

            status_index = 0 if row["Status"] == "Planned" else 1
            edit_status = col6.selectbox(
                "Session status",
                ["Planned", "Completed"],
                index=status_index,
            )

            old_score = row["Score (%)"]
            old_score = 0 if pd.isna(old_score) else int(old_score)

            edit_score = st.number_input(
                "Score (%)",
                min_value=0,
                max_value=100,
                value=old_score,
            )
            edit_notes = st.text_input(
                "Notes",
                value="" if pd.isna(row["Notes"]) else str(row["Notes"]),
            )

            save_button = st.form_submit_button(
                "Save changes",
                type="primary",
            )

        if save_button:
            if not edit_student.strip() or not edit_subject.strip():
                st.error("Student name and subject cannot be blank.")
            elif edit_status == "Completed" and edit_hours <= 0:
                st.error("A completed session needs more than 0 study hours.")
            else:
                st.session_state.records.loc[row_index] = [
                    clean_student_name(edit_student),
                    " ".join(edit_subject.split()),
                    edit_date,
                    edit_hours,
                    edit_planned,
                    edit_score if edit_score > 0 else None,
                    edit_status,
                    edit_notes.strip(),
                ]
                save_records()
                st.success("Study session updated and saved.")
                st.rerun()


else:
    if records.empty:
        st.info("There are no records to delete.")
    else:
        choices = [
            f"{index}: {row['Student']} — {row['Subject']} — "
            f"{row['Study Date']} — {row['Status']}"
            for index, row in records.iterrows()
        ]

        choice = st.selectbox("Choose a record to delete", choices)
        row_index = int(choice.split(":", 1)[0])

        confirm_delete = st.checkbox(
            "I confirm that I want to delete this session."
        )

        if st.button(
            "Delete selected session",
            disabled=not confirm_delete,
        ):
            st.session_state.records = (
                st.session_state.records
                .drop(index=row_index)
                .reset_index(drop=True)
            )
            save_records()
            st.success("Study session deleted and saved.")
            st.rerun()


# Download a CSV backup
st.header("Download your records")
st.caption(
    "Records are saved beside app.py and remain available after restarting the app."
)

st.download_button(
    "Download records as CSV",
    data=st.session_state.records.to_csv(index=False).encode("utf-8"),
    file_name="study_records.csv",
    mime="text/csv",
)

with st.expander("How to read the charts"):
    st.write(
        "The bar chart sums completed hours by subject. The scatter chart "
        "compares study hours with scores. The donut chart shows each "
        "subject's share of completed study time. These charts show patterns "
        "in the records; they do not prove that study time caused a score."
    )

st.caption("MCA 411-2 Python Programming ESE-III. Sample records are fictional.")
