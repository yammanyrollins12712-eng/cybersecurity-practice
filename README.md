# Removing a hardcoded password from a Python demo

A Codacy exercise led me to a small but important configuration bug. The verification function read `ADMIN_PASSWORD` from the environment, but the demo assigned a fixed value to that variable when the script started. That meant changing the environment outside the script had no effect.

This revision removes the assignment. The caller supplies a temporary value, the script prompts once, and the tests check that running the demo leaves the original configuration intact.

## Run the tests

Use Python 3.10 or newer. The project uses only the standard library.

```sh
python3 -m unittest -v
```

The eight tests generate temporary values and isolate the process environment. They cover exact matches, incorrect input, missing and blank configuration, Unicode and spaces, cancelled input, and what the command prints. You can run them without setting a password.

## Try it in a terminal

From the project directory on macOS or Linux, run the following command. Use a made-up value for this local exercise. The command prompts twice, first to set an example value for the child process and then to check your input.

```sh
python3 -c 'import getpass, os, sys; os.environ["ADMIN_PASSWORD"] = getpass.getpass("Set a demo value: "); os.execl(sys.executable, sys.executable, "security_test.py")'
```

| Input | Result | Exit code |
| --- | --- | --- |
| Same nonblank value at both prompts | Access Granted | 0 |
| Different value at the second prompt | Access Denied | 1 |
| Blank configuration or a cancelled verification prompt | Check stops | 2 |

## What changed

- [security_test.py](security_test.py) reads the configuration without setting a fallback. It separates the comparison from terminal input and output.
- [test_security.py](test_security.py) checks that the command returns the right status and never prints the supplied values.

The scope is a local demonstration of hardcoded credential remediation (CWE-798). The comparison still uses a plaintext value in process memory. Use synthetic inputs only. This exercise does not implement account storage, sessions, or production sign-in.

[Project background](https://yammany-rollins.vercel.app/#devsecops) · [Yammany Rollins](https://yammany-rollins.vercel.app/)
