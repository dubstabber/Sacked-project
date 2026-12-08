"""Game scripts reach res:// assets through the resource loader, never by reading the source file.

An exported build packs a file's imported copy and not the .wav or .png itself, so a
load_from_file() on a res:// path works in the editor and fails in the export. The footsteps
were silent in the Linux build for exactly that reason.
"""

import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
GAME_SCRIPT_DIRS = ("autoloads", "scenes")
SOURCE_FILE_READ = re.compile(r"\.load_from_file\(")


class ExportSafeLoadingTests(unittest.TestCase):
    def test_no_game_script_reads_an_asset_source_file(self):
        offenders = []
        for directory in GAME_SCRIPT_DIRS:
            for script in sorted((ROOT / directory).rglob("*.gd")):
                for number, line in enumerate(script.read_text(encoding="utf-8").splitlines(), 1):
                    if SOURCE_FILE_READ.search(line) and not line.lstrip().startswith("#"):
                        offenders.append(f"{script.relative_to(ROOT)}:{number}")
        self.assertEqual(offenders, [], "load() the resource instead: an export packs only its imported copy")


if __name__ == "__main__":
    unittest.main()
