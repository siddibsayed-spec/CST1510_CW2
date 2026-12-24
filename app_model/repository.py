"""
repository.py - Additional classes for GitHub repository analysis.
"""

import math


class Repository:
    """Represents an individual GitHub repository."""

    def __init__(self, name, language, stars, forks_count, open_issues):
        self.name = name
        self.language = language
        self.stars = self.validate_number(stars)
        self.forks_count = self.validate_number(forks_count)
        self.open_issues = self.validate_number(open_issues)

    def validate_number(self, value):
        """Check that a value is a valid non-negative number."""
        try:
            number = float(value)
            if math.isfinite(number) and number >= 0:
                return number
        except (ValueError, TypeError):
            pass

        return None

    def issue_category(self):
        """Categorise the repository based on its open issues."""
        if self.open_issues is None:
            return "Unknown"
        elif self.open_issues >= 100:
            return "High"
        elif self.open_issues >= 10:
            return "Medium"
        else:
            return "Low"


class RepositoryAnalyzer:
    """Analyses a collection of GitHub repositories."""

    def __init__(self, repositories):
        self.repositories = repositories

    def average_stars(self):
        """Calculate the average number of repository stars."""
        valid_stars = [repo.stars for repo in self.repositories
                       if repo.stars is not None]
        if not valid_stars:
            return None
        return round(sum(valid_stars) / len(valid_stars), 2)

    def most_popular(self):
        """Find the repository with the highest number of stars."""
        valid_repos = [repo for repo in self.repositories
                       if repo.stars is not None]

        if not valid_repos:
            return None

        return max(valid_repos, key=lambda repo: repo.stars)

    def most_open_issues(self):
        """Find the repository with the highest number of open issues."""
        valid_repos = [repo for repo in self.repositories
                       if repo.open_issues is not None]

        if not valid_repos:
            return None

        return max(valid_repos, key=lambda repo: repo.open_issues)