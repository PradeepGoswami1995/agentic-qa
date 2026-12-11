
from pathlib import Path
from datetime import datetime
import html
import os


def generate_report(results, ai_suggestions, ai_summary):

    # 1. Read HTML template
    template_path = Path(__file__).parent / "report_template.html"
    template = template_path.read_text(encoding="utf-8")

    # 2. Calculate execution counts
    total = len(results)

    completed = sum(
        1 for result in results
        if result["status"] == "COMPLETED"
    )

    errors = sum(
        1 for result in results
        if result["status"] == "ERROR"
    )

    # 3. Generate scenario table rows
    rows = ""

    for result in results:

        scenario_id = html.escape(str(result["id"]))
        name = html.escape(str(result["name"]))
        status = result["status"]

        suggestion = ai_suggestions.get(
            result["id"],
            "AI suggestion unavailable."
        )

        suggestion = html.escape(str(suggestion))

        if status == "COMPLETED":
            status_class = "status-completed"
        elif status == "ERROR":
            status_class = "status-error"
        else:
            status_class = "status-blocked"

        rows += f"""
        <tr>
            <td>{scenario_id}</td>
            <td>{name}</td>
            <td>
                <span class="status {status_class}">
                    {html.escape(status)}
                </span>
            </td>
            <td class="suggestion">{suggestion}</td>
        </tr>
        """

    # 4. Replace template placeholders
    report = template.replace(
        "{{DATE}}",
        datetime.now().strftime("%d-%m-%Y %H:%M:%S")
    )

    report = report.replace("{{TOTAL}}", str(total))
    report = report.replace("{{COMPLETED}}", str(completed))
    report = report.replace("{{ERRORS}}", str(errors))
    report = report.replace("{{ROWS}}", rows)

    report = report.replace(
        "{{AI_SUMMARY}}",
        html.escape(str(ai_summary))
    )

    # 5. Save HTML report
    report_folder = Path(__file__).parent / "reports"
    report_folder.mkdir(exist_ok=True)

    report_path = report_folder / "execution_report.html"
    report_path.write_text(report, encoding="utf-8")

    print("\nHTML Report Generated Successfully!")
    print("Report Location:", report_path.resolve())

    # 6. Open report in default browser
    os.startfile(str(report_path.resolve()))

    print("Report opening requested successfully!")


