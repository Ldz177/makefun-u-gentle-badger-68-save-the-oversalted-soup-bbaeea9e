"""Save the Oversalted Soup: write the rescue plan to /output/entry.txt."""

import os
import sys

ENTRY = """1. Kettle on. Ladle one-third of the broth (about 1 litre, broth only) into a jar; freeze it later as salty stock.
2. Pour in 1 litre hot water. Stir in 2 grated carrots and 200g frozen peas.
3. Simmer 8 minutes, stirring twice. Add 2 teaspoons lemon juice (or vinegar), 1 tablespoon olive oil and black pepper; taste.
4. Still too salty? Swap 500ml more broth for hot water and simmer 3 minutes. Serve with plain bread if you have it.
Why: Removing a third of the broth removes about a third of its salt; simmering draws salt from the vegetables, while fresh vegetables, acid and oil restore balance.
"""


def main() -> None:
    # Default is the sandbox path; an argument or env var may override it
    # for local testing only.
    out = (
        sys.argv[1]
        if len(sys.argv) > 1
        else os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    )
    directory = os.path.dirname(os.path.abspath(out))
    os.makedirs(directory, exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
