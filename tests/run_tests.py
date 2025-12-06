import sys
import subprocess


def main():
    if len(sys.argv) < 2:
        command = "all"  # Default to all tests if no argument is provided
    else:
        command = sys.argv[1]

    test_config = {
        "unit": {"dir": "tests/unit_tests"},
        "integration": {"dir": "tests/integration_tests"},
        "component": {"dir": "tests/component_tests"},
        "all": {"dir": "tests"},
    }

    if command not in test_config and command != "lint":
        print("Unknown option. Choose: unit | integration | component | "
              "all | lint")
        sys.exit(1)

    # LINTING
    if command == "lint":
        print("Running linter…\n")
        subprocess.run(["flake8", "src", "config"], check=False)
        return

    # TESTING (without coverage)
    cfg = test_config[command]
    pytest_cmd = ["pytest", cfg["dir"]]

    subprocess.run(pytest_cmd)


if __name__ == "__main__":
    main()
