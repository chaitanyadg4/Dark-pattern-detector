
import json
from pathlib import Path

import pandas as pd
import streamlit as st

from main import DarkPatternApplication


# =========================================
# PAGE CONFIGURATION
# =========================================

st.set_page_config(
    page_title="Dark Pattern Detector",
    page_icon="🛡️",
    layout="wide"
)

EVIDENCE_FILE = Path("evidence/violations.json")
REPORT_FILE = Path("reports/compliance_report.csv")


# =========================================
# LOAD AUDIT LOGS
# =========================================

def load_audit_logs():

    if not EVIDENCE_FILE.exists():
        return []

    try:
        with EVIDENCE_FILE.open("r", encoding="utf-8") as file:
            return json.load(file)

    except (json.JSONDecodeError, OSError):
        return []


# =========================================
# LOAD COMPLIANCE REPORT
# =========================================

def load_compliance_report():

    if not REPORT_FILE.exists():
        return pd.DataFrame()

    try:
        return pd.read_csv(REPORT_FILE)

    except Exception:
        return pd.DataFrame()


# =========================================
# PREPARE AUDIT HISTORY TABLE
# =========================================

def prepare_history_table(audit_logs):

    records = []

    for number, audit in enumerate(audit_logs, start=1):

        violations = audit.get("violations", [])

        records.append({
            "Audit Number": number,
            "Website": audit.get("url", "Unknown"),
            "Date": audit.get("timestamp", "Unknown"),
            "Total Violations": len(violations),
            "High Severity": sum(
                item.get("severity") == "High"
                for item in violations
            ),
            "Medium Severity": sum(
                item.get("severity") == "Medium"
                for item in violations
            ),
            "Low Severity": sum(
                item.get("severity") == "Low"
                for item in violations
            )
        })

    return pd.DataFrame(records)


# =========================================
# APPLICATION TITLE
# =========================================

st.title("🛡️ Dark Pattern & Deceptive UX Detector")

st.write(
    "An intelligent website auditing system "
    "for detecting deceptive e-commerce practices."
)

st.divider()


# =========================================
# WEBSITE AUDIT SECTION
# =========================================

st.header("🔍 Audit an E-Commerce Website")

with st.form("website_audit_form"):

    website_url = st.text_input(
        "Enter Website URL",
        placeholder="http://localhost:8000/sample_shop.html"
    )

    st.subheader("Product Price Details")

    col1, col2 = st.columns(2)

    with col1:

        listed_price = st.number_input(
            "Listed Product Price (₹)",
            min_value=0.0,
            value=0.0,
            step=1.0
        )

    with col2:

        final_total = st.number_input(
            "Final Checkout Price (₹)",
            min_value=0.0,
            value=0.0,
            step=1.0
        )

    st.caption(
        "Enter both prices to calculate drip pricing. "
        "Leave both as 0 if price details are unavailable."
    )

    audit_button = st.form_submit_button(
        "🚀 Audit Website",
        type="primary",
        use_container_width=True
    )


# =========================================
# EXECUTE WEBSITE AUDIT
# =========================================

if audit_button:

    if not website_url.strip():

        st.error("Please enter a website URL.")

    else:

        website_url = website_url.strip()

        if not website_url.startswith(("http://", "https://")):
            website_url = "https://" + website_url

        if (listed_price > 0 and final_total == 0) or (
            listed_price == 0 and final_total > 0
        ):

            st.error(
                "Please enter both prices, "
                "or leave both as 0."
            )

        elif listed_price > 0 and final_total < listed_price:

            st.error(
                "Final checkout price should not be lower "
                "than the listed product price for this test."
            )

        else:

            if listed_price == 0 and final_total == 0:
                listed_value = None
                final_value = None

            else:
                listed_value = listed_price
                final_value = final_total

            try:

                with st.spinner("Scanning website... Please wait."):

                    application = DarkPatternApplication()

                    result = application.audit_website(
                        website_url,
                        listed_value,
                        final_value
                    )

                    st.session_state["last_audit_result"] = result

                st.success("Website audit completed successfully!")

                st.rerun()

            except Exception as error:

                st.error("Website audit failed.")
                st.exception(error)


# =========================================
# LOAD LATEST AUDIT DATA
# =========================================

audit_logs = load_audit_logs()
compliance_df = load_compliance_report()


# =========================================
# AUDIT OVERVIEW
# =========================================

if audit_logs:

    latest_audit = audit_logs[-1]
    violations = latest_audit.get("violations", [])

    st.divider()
    st.header("📊 Audit Overview")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Audits", len(audit_logs))

    col2.metric("Total Violations", len(violations))

    col3.metric(
        "High Severity",
        sum(
            item.get("severity") == "High"
            for item in violations
        )
    )

    snapshot_path = Path(
        latest_audit.get("snapshot", "")
    )

    col4.metric(
        "DOM Snapshot",
        "Available" if snapshot_path.is_file() else "Missing"
    )


    # =====================================
    # LATEST WEBSITE AUDIT
    # =====================================

    st.divider()
    st.header("🌐 Latest Website Audit")

    st.write("**Website:**", latest_audit.get("url", "Unknown"))

    st.write("**Audit Date:**", latest_audit.get("timestamp", "Unknown"))

    st.write(
        "**Evidence Snapshot:**",
        latest_audit.get("snapshot", "Not available")
    )


    # =====================================
    # DETECTED DARK PATTERNS
    # =====================================

    st.divider()
    st.header("🚨 Detected Dark Patterns")

    if violations:

        violation_df = pd.DataFrame(violations)

        st.dataframe(
            violation_df,
            use_container_width=True,
            hide_index=True
        )

    else:

        st.success("No suspicious patterns detected.")


    # =====================================
    # DOWNLOAD AUDIT REPORTS
    # =====================================

    st.divider()
    st.header("📥 Download Audit Reports")

    if violations:

        violation_df = pd.DataFrame(violations)

        csv_data = violation_df.to_csv(
            index=False
        ).encode("utf-8")

        json_data = json.dumps(
            latest_audit,
            indent=4,
            ensure_ascii=False
        ).encode("utf-8")

        col1, col2 = st.columns(2)

        with col1:

            st.download_button(
                "📄 Download Audit Report (CSV)",
                data=csv_data,
                file_name="dark_pattern_audit_report.csv",
                mime="text/csv",
                use_container_width=True
            )

        with col2:

            st.download_button(
                "📋 Download Audit Log (JSON)",
                data=json_data,
                file_name="dark_pattern_audit_log.json",
                mime="application/json",
                use_container_width=True
            )

    else:

        st.info("No violations available to export.")


    # =====================================
    # DETECTOR PERFORMANCE
    # =====================================

    st.divider()
    st.header("📈 Detector Performance Overview")

    if violations:

        detector_counts = (
            pd.DataFrame(violations)["detector"].value_counts()
        )

        st.bar_chart(detector_counts)

    else:

        st.info("No violation data available.")


    # =====================================
    # SEVERITY ANALYSIS
    # =====================================

    st.divider()
    st.header("⚠️ Violation Severity Analysis")

    if violations:

        severity_counts = (
            pd.DataFrame(violations)["severity"].value_counts()
        )

        st.bar_chart(severity_counts)

    else:

        st.info("No severity data available.")


    # =====================================
    # COMPLIANCE EVALUATION
    # =====================================

    st.divider()
    st.header("📋 Compliance Evaluation Metrics")

    if not compliance_df.empty:

        st.dataframe(
            compliance_df,
            use_container_width=True,
            hide_index=True
        )

        metric_values = pd.to_numeric(
            compliance_df["Result"],
            errors="coerce"
        )

        numeric_metrics = pd.DataFrame({
            "Metric": compliance_df["Metric"],
            "Result": metric_values
        }).dropna()

        if not numeric_metrics.empty:

            st.subheader("Metric Visualization")

            st.bar_chart(
                numeric_metrics.set_index("Metric")
            )

    else:

        st.warning("Compliance report not found.")


    # =====================================
    # EVIDENCE SNAPSHOT
    # =====================================

    st.divider()
    st.header("🗂️ Evidence and Audit Logs")

    if snapshot_path.is_file():

        st.success("HTML evidence snapshot is available.")

        with st.expander("View HTML Snapshot"):

            html_content = snapshot_path.read_text(
                encoding="utf-8"
            )

            st.code(html_content, language="html")

    else:

        st.warning("HTML evidence snapshot is missing.")

    with st.expander("View Complete JSON Audit Record"):

        st.json(latest_audit)


    # =====================================
    # AUDIT HISTORY
    # =====================================

    st.divider()
    st.header("📚 Website Audit History")

    history_df = prepare_history_table(audit_logs)

    st.write(
        "View all previously scanned websites "
        "and their detected violations."
    )

    st.dataframe(
        history_df.sort_values(
            "Audit Number",
            ascending=False
        ),
        use_container_width=True,
        hide_index=True
    )

    # Download complete history
    history_csv = history_df.to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(
        "📥 Download Complete Audit History",
        data=history_csv,
        file_name="website_audit_history.csv",
        mime="text/csv"
    )


    # =====================================
    # COMPARE TWO AUDITS
    # =====================================

    st.divider()
    st.header("⚖️ Compare Website Audits")

    if len(audit_logs) >= 2:

        audit_options = {}

        for index, audit in enumerate(audit_logs):

            label = (
                f"Audit {index + 1} | "
                f"{audit.get('url', 'Unknown')} | "
                f"{audit.get('timestamp', 'Unknown')}"
            )

            audit_options[label] = index

        option_labels = list(audit_options.keys())

        col1, col2 = st.columns(2)

        with col1:

            first_label = st.selectbox(
                "Select First Audit",
                option_labels,
                index=0
            )

        with col2:

            second_label = st.selectbox(
                "Select Second Audit",
                option_labels,
                index=len(option_labels) - 1
            )

        first_audit = audit_logs[audit_options[first_label]]
        second_audit = audit_logs[audit_options[second_label]]

        if first_label == second_label:

            st.warning("Please select two different audits.")

        else:

            first_violations = first_audit.get("violations", [])
            second_violations = second_audit.get("violations", [])

            comparison_df = pd.DataFrame({
                "Comparison": [
                    "Total Violations",
                    "High Severity",
                    "Medium Severity",
                    "Low Severity"
                ],

                "First Website": [
                    len(first_violations),
                    sum(v.get("severity") == "High" for v in first_violations),
                    sum(v.get("severity") == "Medium" for v in first_violations),
                    sum(v.get("severity") == "Low" for v in first_violations)
                ],

                "Second Website": [
                    len(second_violations),
                    sum(v.get("severity") == "High" for v in second_violations),
                    sum(v.get("severity") == "Medium" for v in second_violations),
                    sum(v.get("severity") == "Low" for v in second_violations)
                ]
            })

            st.write("**First Website:**", first_audit.get("url", "Unknown"))

            st.write("**Second Website:**", second_audit.get("url", "Unknown"))

            st.dataframe(
                comparison_df,
                use_container_width=True,
                hide_index=True
            )

            st.subheader("Violation Comparison Chart")

            chart_df = comparison_df.set_index("Comparison")

            st.bar_chart(chart_df)

    else:

        st.info(
            "Run at least two website audits "
            "to compare their results."
        )


else:

    st.info(
        "No audit records found. "
        "Enter a website URL and click Audit Website to begin."
    )


# =========================================
# FOOTER
# =========================================

st.divider()

st.caption(
    "Dark Pattern & Deceptive UX Detector | Academic Project"
)
