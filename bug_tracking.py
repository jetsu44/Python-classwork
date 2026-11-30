project_name =input("Enter project name: ")
bug_id = input("Enter bug ID: ")
bug_description = input("Enter bug description: ")
bug_severity = float(input("Enter bug severity (1-5): "))
developers_hourly_rate = float(input("Enter developer's hourly rate: ($) "))
bug_reproducible = yes_or_no = input("Is the bug reproducible? (yes/no): ").strip().lower()
fix_hours = float(input("Enter estimated hours to fix the bug: "))


fixing_cost = developers_hourly_rate * fix_hours
testing_time = fix_hours * 0.25
total_development_time = fix_hours + testing_time
total_testing_cost = developers_hourly_rate * testing_time
total_cost = fixing_cost + total_testing_cost

bug_criticality = "Critical" if bug_severity >= 4 else "Non-Critical"
fix_bug = "Yes" if bug_reproducible == "yes" else "No"
bug_fix = fix_hours > 8
total_estimated_cost = total_cost >1000

if bug_criticality:
    print(f"Bug ID: {bug_id}")
    print(f"Project Name: {project_name}")
    print(f"Bug Description: {bug_description}")
    print(f"Bug Severity: {bug_severity} ({bug_criticality})")
    print(f"Is the bug reproducible? {fix_bug}")
    print(f"Estimated hours to fix the bug: {fix_hours} hours")
    print(f"Estimated fixing cost: ${fixing_cost:.2f}")
    print(f"Estimated testing time: {testing_time:.2f} hours")
    print(f"Total development time (including testing): {total_development_time:.2f} hours")
    print(f"Estimated testing cost: ${total_testing_cost:.2f}")
    print(f"Total estimated cost to fix the bug: ${total_cost:.2f}")

    print(f"Can the bug be fixed within 8 hours? {'Yes' if bug_fix else 'No'}")
    print(f"Is the total estimated cost greater than $1000? {'Yes' if total_estimated_cost else 'No'}")

else:
    print("Bug severity is not critical. No further action required.")
    