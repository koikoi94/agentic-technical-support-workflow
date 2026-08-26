from src.agents.issue_splitter import split_issues


query = (
    "My Bluetooth printer disconnects every few minutes. "
    "Also, my API says too many requests."
)

issues = split_issues(query)

print(f"Issues detected: {len(issues)}")

for index, issue in enumerate(issues, start=1):
    print(f"{index}. {issue}")