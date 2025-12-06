import subprocess


# This test runs flake8 linter to check code style

# It will fail if flake8 finds any PEP8 violations
def test_flake8_linting():
    """
    Runs flake8 linting on the project.
    The test fails if flake8 reports any style errors.
    """

    # Run flake8 on the current directory (".")
    result = subprocess.run(["flake8", "."], capture_output=True, text=True)

    # If linting issues are found, print the messages to the terminal
    if result.returncode != 0:
        print(result.stdout)
        print(result.stderr)

    # Fail the test if flake8 returns a non-zero exit code (means lint issues)
    assert result.returncode == 0, "Linting failed. Fix flake8 issues."
