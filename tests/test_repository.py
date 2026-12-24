"""
Tests for the Repository and RepositoryAnalyzer classes.
"""

from app_model.repository import Repository, RepositoryAnalyzer


def test_valid_numbers():
    """Check that valid numerical values are stored correctly."""
    repo = Repository("Project A", "Python", 100, 20, 5)

    assert repo.stars == 100
    assert repo.forks_count == 20
    assert repo.open_issues == 5
def test_invalid_numbers():
    """Check that invalid numerical values are rejected."""
    repo = Repository("Project B", "Python", -10, "abc", None)

    assert repo.stars is None
    assert repo.forks_count is None
    assert repo.open_issues is None
def test_issue_categories():
    """Check that repositories are categorised correctly."""
    low = Repository("Project A", "Python", 100, 20, 5)
    medium = Repository("Project B", "Python", 200, 30, 25)
    high = Repository("Project C", "Python", 300, 50, 150)
    unknown = Repository("Project D", "Python", 100, 20, None)

    assert low.issue_category() == "Low"
    assert medium.issue_category() == "Medium"
    assert high.issue_category() == "High"
    assert unknown.issue_category() == "Unknown"
def test_average_stars():
    """Check that the average stars are calculated correctly."""
    repo1 = Repository("Project A", "Python", 100, 20, 5)
    repo2 = Repository("Project B", "Python", 300, 50, 150)

    analyzer = RepositoryAnalyzer([repo1, repo2])

    assert analyzer.average_stars() == 200
def test_most_popular():
    """Check that the repository with the most stars is returned."""
    repo1 = Repository("Project A", "Python", 100, 20, 5)
    repo2 = Repository("Project B", "Python", 300, 50, 150)

    analyzer = RepositoryAnalyzer([repo1, repo2])

    assert analyzer.most_popular().name == "Project B"
def test_most_open_issues():
    """Check that the repository with the most open issues is returned."""
    repo1 = Repository("Project A", "Python", 100, 20, 150)
    repo2 = Repository("Project B", "Python", 300, 50, 5)

    analyzer = RepositoryAnalyzer([repo1, repo2])

    assert analyzer.most_open_issues().name == "Project A"
def test_empty_repositories():
    """Check that an empty repository list is handled safely."""
    analyzer = RepositoryAnalyzer([])

    assert analyzer.average_stars() is None
    assert analyzer.most_popular() is None
    assert analyzer.most_open_issues() is None
def test_missing_values():
    """Check that invalid values are ignored during analysis."""
    repo1 = Repository("Project A", "Python", 100, 20, 5)
    repo2 = Repository("Project B", "Python", None, 30, None)

    analyzer = RepositoryAnalyzer([repo1, repo2])

    assert analyzer.average_stars() == 100
    assert analyzer.most_popular().name == "Project A"
    assert analyzer.most_open_issues().name == "Project A"
