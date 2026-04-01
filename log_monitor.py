def analyze_logs(file_path):
    error_count = 0
    critical_count = 0
    failed_count = 0

    try:
        with open(file_path, 'r') as file:
            for line in file:
                line = line.strip().upper()

                if "ERROR" in line:
                    error_count += 1
                if "CRITICAL" in line:
                    critical_count += 1
                if "FAILED" in line:
                    failed_count += 1

    except FileNotFoundError:
        print("Log file not found")
        return

    print("\nLog Summary:")
    print(f"ERROR: {error_count}")
    print(f"CRITICAL: {critical_count}")
    print(f"FAILED: {failed_count}")

    total_issues = error_count + critical_count + failed_count

    if total_issues >= 3:
        print("\nALERT: High system failure detected!")
    else:
        print("\nSystem is stable")


if __name__ == "__main__":
    analyze_logs("logs.txt")