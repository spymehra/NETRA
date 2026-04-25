def generate_report(logs):
    report = "NETRA Security Report\n"
    report += "=" * 40 + "\n\n"

    for i, log in enumerate(logs):
        report += f"[{i+1}] Command: {log['command']}\n"
        report += f"Response:\n{log['response']}\n"
        report += "-" * 40 + "\n"

    return report