import re

import pytest

from skills import PATTERNS


@pytest.mark.parametrize("skill, text, expected", [
    ("Python", "Experience with python required", True),
    ("SQL", "Strong SQL skills", True),
    ("Power BI", "Dashboards in PowerBI", True),
    ("Excel", "Delivering excellent service", False),
    ("R", "Proficiency in R or Python", True),
    ("R", "Join our R&D team", False),
    ("R", "Choosing the r…", False),
])
def test_skill_matching(skill, text, expected):
    found = re.search(PATTERNS[skill], text, flags=re.IGNORECASE)
    assert bool(found) == expected