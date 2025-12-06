import sys
import subprocess


def main():
    if len(sys.argv) < 2:
        print("Usage: python -m scripts.run_tests "
              "[unit | integration | component | all]")
        sys.exit(1)

    command = sys.argv[1]

    # Define folder paths for each type of test
    test_dirs = {
        "unit": "tests/unit_tests",
        "integration": "tests/integration_tests",
        "component": "tests/component_tests",
        "all": "tests"
    }

    # Make sure the command is valid
    if command not in test_dirs:
        print("Invalid option. Choose: unit | integration | component | all")
        sys.exit(1)

    # Run the appropriate tests using pytest
    test_path = test_dirs[command]
    subprocess.run(["pytest", test_path])


if __name__ == "__main__":
    main()
