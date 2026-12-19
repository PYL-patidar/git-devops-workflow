```python
def welcome():
    print("=" * 40)
    print("       DEVOPS GIT WORKFLOW PROJECT")
    print("=" * 40)

    print("\nWelcome to our DevOps Project!")
    print("This project demonstrates Git and GitHub workflows.")

    print("\nGit Best Practices:")
    print("1. Use meaningful commit messages.")
    print("2. Work with feature branches.")
    print("3. Create Pull Requests.")
    print("4. Review code before merging.")
    print("5. Use tags for version releases.")

    print("\nProject Status: Active")
    print("Version: 1.0.0")
    print("=" * 40)


def show_git_commands():
    print("\n--- Useful Git Commands ---")

    commands = {
        "git init": "Initialize repository",
        "git status": "Check repository status",
        "git add .": "Stage changes",
        "git commit": "Save changes",
        "git push": "Push changes to GitHub",
        "git pull": "Get latest changes",
        "git branch": "View branches"
    }

    for command, description in commands.items():
        print(f"{command:<15} : {description}")


if __name__ == "__main__":
    welcome()
    show_git_commands()
```