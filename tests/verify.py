"""Run the offline release checks with Python 3.10+ from any working directory."""
from pathlib import Path
import sys
import unittest


def main():
    sys.dont_write_bytecode = True
    here = Path(__file__).resolve().parent
    sys.path.insert(0, str(here))
    suite = unittest.defaultTestLoader.discover(str(here), pattern='test_*.py')
    result = unittest.TextTestRunner(stream=sys.stdout, verbosity=2 if '-v' in sys.argv else 1).run(suite)
    if not result.wasSuccessful():
        return 1
    from test_bundle import SCENARIOS, DOCS, SKILLS, LINKS
    print(f'{len(SKILLS)} skills. {len(DOCS)} Markdown documents. {len(LINKS)} local links.')
    print(f'{len(SCENARIOS)} scenario checks included above. These test reference coverage, not generated answers.')
    print('No network, engine, live store or player study is required by these tests.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
