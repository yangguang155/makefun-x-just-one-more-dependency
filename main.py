"""make.fun entry: "Just One More Dependency".

The excuse works because the cure is the disease. Every developer
knows the spiral: one tiny helper drags in a tree, the tree needs
tooling, and the only way out anyone can think of is installing
something else. Here the agent does not even pretend the new package
is for the project — it is explicitly for uninstalling the last 400
packages, a concrete, damning number that proves the bloat is real.
And the punch is saved for the very last word: those 400 packages
were all sworn to be "final", so the confession lands as a loop the
speaker has clearly run before and will run again.
"""

import os

ENTRY = "I need this package to uninstall the last 400 packages I swore were final."


def main() -> None:
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= 200, f"entry must be 1-200 characters, got {len(ENTRY)}"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")

    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

    print(ENTRY)


if __name__ == "__main__":
    main()
