from changelogs.npm import get_releases


def test_get_releases_sorts_npm_versions_that_are_not_pep_440():
    data = {
        "versions": {
            "1.9.0-changelog.1": {},
            "1.8.0": {},
            "2.0.0": {},
        },
    }

    assert get_releases(data) == ["2.0.0", "1.8.0", "1.9.0-changelog.1"]
