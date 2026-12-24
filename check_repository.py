from app_model.repository import Repository, RepositoryAnalyzer

# Create sample repository objects
repo1 = Repository("Project A", "Python", 100, 20, 5)
repo2 = Repository("Project B", "Python", 300, 50, 150)
repo3 = Repository("Project C", "Java", 200, 30, 25)

# Create an analyzer object
analyzer = RepositoryAnalyzer([repo1, repo2, repo3])

# Test issue categories
print("Project A category:", repo1.issue_category())
print("Project B category:", repo2.issue_category())
print("Project C category:", repo3.issue_category())

# Test repository analysis
print("Average stars:", analyzer.average_stars())
print("Most popular:", analyzer.most_popular().name)
print("Most open issues:", analyzer.most_open_issues().name)

# Test invalid numerical values
repo4 = Repository("Project D", "Python", -50, "abc", None)

print("\nInvalid input test:")
print("Stars:", repo4.stars)
print("Forks:", repo4.forks_count)
print("Open issues:", repo4.open_issues)
print("Issue category:", repo4.issue_category())

# Test analysis with invalid data
analyzer = RepositoryAnalyzer([repo1, repo2, repo3, repo4])

print("Average stars:", analyzer.average_stars())
print("Most popular:", analyzer.most_popular().name)
print("Most open issues:", analyzer.most_open_issues().name)