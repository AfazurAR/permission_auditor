"""
Company Access & Folder Permission Auditor
Author: Afazur Rahman
Description:
Simulate a company's folder structure and check who has access to what.
This mirrors Windows / NSCC-style lab folders (Marketing, Sales, Management).
NO external libraries required.
"""

# ----------------------------
# 1. SAMPLE DATA (nested dict)
# ----------------------------
company_folders = {
    "E:\\CompanyInc": {
        "level": "root",
        "permissions": ["Administrators", "IT"],
        "children": {
            "Management": {
                "permissions": ["Administrators", "Management"],
                "children": {
                    "BOrca_Files": {
                        "permissions": ["Administrators", "BOrca"],
                        "children": {}
                    }
                }
            },
            "Marketing": {
                "permissions": ["Administrators", "Marketing", "SalesAndMarketing"],
                "children": {
                    "Ad Campaign": {
                        "permissions": ["Administrators", "Marketing"],
                        "children": {
                            "Collateral": {
                                "permissions": ["Administrators", "Marketing"],
                                "children": {}
                            }
                        }
                    }
                }
            },
            "Sales": {
                "permissions": ["Administrators", "Sales"],
                "children": {
                    "Quarterly": {
                        "permissions": ["Administrators", "Sales", "Auditors"],
                        "children": {}
                    }
                }
            }
        }
    }
}

# --------------------------------
# 2. USER / GROUP SAMPLE DATA
# --------------------------------
class User:
    def __init__(self, username, groups=None):
        self.username = username
        self.groups = groups or []

    def __repr__(self):
        return f"User(username='{self.username}', groups={self.groups})"


users = {
    "arahman": User("arahman", ["Administrators", "IT"]),
    "bORCA": User("bORCA", ["BOrca", "Management"]),
    "mmarketing": User("mmarketing", ["Marketing"]),
    "ssales": User("ssales", ["Sales"]),
    "auditor": User("auditor", ["Auditors"])
}


# --------------------------------
# 3. HELPER FUNCTIONS
# --------------------------------
def list_all_folders(tree, parent_path=""):
    """Return a flat list of (path, permissions) from the nested structure."""
    items = []
    for folder_name, folder_info in tree.items():
        current_path = folder_name if not parent_path else parent_path + "\\" + folder_name.split("\\")[-1]
        items.append((current_path, folder_info.get("permissions", [])))
        children = folder_info.get("children", {})
        if children:
            items.extend(list_all_folders(children, current_path))
    return items


def user_has_access(user_obj, folder_permissions):
    """Check if user belongs to any group that matches folder permissions."""
    for g in user_obj.groups:
        if g in folder_permissions:
            return True
    return False


def get_user_access_report(username):
    """Build a list of folders the user can access."""
    if username not in users:
        return None

    user_obj = users[username]
    folders = list_all_folders(company_folders)
    accessible = []
    inaccessible = []

    for path, perms in folders:
        if user_has_access(user_obj, perms):
            accessible.append((path, perms))
        else:
            inaccessible.append((path, perms))

    return {
        "user": user_obj,
        "accessible": accessible,
        "inaccessible": inaccessible
    }


def print_user_access_report(report):
    """Pretty print the report in CLI."""
    user_obj = report["user"]
    print("=" * 60)
    print(f"ACCESS REPORT FOR: {user_obj.username}")
    print(f"GROUPS: {', '.join(user_obj.groups)}")
    print("=" * 60)

    print("\nFolders this user CAN access:")
    for path, perms in report["accessible"]:
        print(f"  ✔ {path}   (perms: {', '.join(perms)})")

    print("\nFolders this user CANNOT access:")
    for path, perms in report["inaccessible"]:
        print(f"  ✖ {path}   (perms: {', '.join(perms)})")

    print("\nTotal accessible:", len(report["accessible"]))
    print("Total inaccessible:", len(report["inaccessible"]))
    print("=" * 60)


def list_departments():
    """Quick view of top-level children."""
    root = company_folders["E:\\CompanyInc"]["children"]
    print("Top-level folders / departments:")
    for name in root:
        print(f" - {name}")


def show_all_folders():
    """Dump everything."""
    folders = list_all_folders(company_folders)
    print("All folders in simulated drive:")
    for path, perms in folders:
        print(f"{path}  --> {', '.join(perms)}")


# --------------------------------
# 4. NEW FEATURE: TREE VIEW
# --------------------------------
def print_tree(tree, indent=""):
    """Recursively print the company folder structure like a directory tree."""
    for i, (folder_name, folder_info) in enumerate(tree.items()):
        is_last = i == len(tree) - 1
        connector = "└── " if is_last else "├── "
        print(indent + connector + folder_name.split("\\")[-1])
        children = folder_info.get("children", {})
        if children:
            new_indent = indent + ("    " if is_last else "│   ")
            print_tree(children, new_indent)


def show_tree():
    print("Simulated Company Folder Structure:\n")
    print_tree(company_folders)
    print()


# --------------------------------
# 5. SIMPLE CLI MENU
# --------------------------------
def main():
    while True:
        print("\n--- Company Permission Auditor ---")
        print("1. Show folder tree (visual)")
        print("2. List departments")
        print("3. Show ALL folders & permissions")
        print("4. Check access for a user")
        print("5. Show all users")
        print("0. Exit")

        choice = input("Enter choice: ").strip()

        if choice == "1":
            show_tree()

        elif choice == "2":
            list_departments()

        elif choice == "3":
            show_all_folders()

        elif choice == "4":
            username = input("Enter username (e.g. arahman, bORCA): ").strip()
            report = get_user_access_report(username)
            if report is None:
                print("User not found.")
            else:
                print_user_access_report(report)

        elif choice == "5":
            print("Known users:")
            for uname, uobj in users.items():
                print(f" - {uname}: {uobj.groups}")

        elif choice == "0":
            print("Goodbye.")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
