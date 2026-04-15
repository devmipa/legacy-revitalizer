import datetime
import json
from typing import List, Dict, Optional

class DataPersistence:
    def save(self, items: List[Dict], filename: str = "data.txt"):
        """
        Save a list of dictionary items to a file.

        Args:
            items (List[Dict]): The data to save.
            filename (str, optional): The file to save the data to. Defaults to "data.txt".
        """
        try:
            with open(filename, "w", encoding="utf-8") as f:
                json.dump(items, f, ensure_ascii=False, indent=2)
            print("Saved.")
        except (OSError, IOError, TypeError) as e:
            print(f"Error saving file: {e}")

    # Optionally, you can add a load method here for future extensibility
    # def load(self, filename: str = "data.txt") -> List[Dict]:
    #     with open(filename, "r") as f:
    #         # Implement deserialization logic as needed
    #         pass


class DataManager:
    def __init__(self, persistence: 'DataPersistence'):
        """
        Initialize the DataManager.

        Args:
            persistence (DataPersistence): The persistence handler to use for saving data.
        """
        self.items: List[Dict] = []
        self.persistence = persistence

    def add(self, value: str):
        """
        Add a new item with the given value and current timestamp.

        Args:
            value (str): The value to add.
        """
        if not isinstance(value, str) or not value.strip():
            print("Invalid value. Must be a non-empty string.")
            return
        t = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.items.append({"id": len(self.items) + 1, "val": value.strip(), "date": t})
        print("Added.")

    def show(self):
        """
        Print all items managed by this DataManager.
        """
        for item in self.items:
            print(f"Item: {item['id']} - {item['val']} at {item['date']}")

    def save(self, filename: str = "data.txt"):
        """
        Save all items to a file using the persistence handler.

        Args:
            filename (str, optional): The file to save the data to. Defaults to "data.txt".
        """
        self.persistence.save(self.items, filename)


class Authenticator:
    def __init__(self, user: str, password: str):
        """
        Initialize the Authenticator with credentials.

        Args:
            user (str): The username.
            password (str): The password.
        """
        self.credentials = {"user": user, "password": password}

    def authenticate(self, u: str, p: str) -> bool:
        """
        Authenticate a user with the provided username and password.

        Args:
            u (str): The username to check.
            p (str): The password to check.

        Returns:
            bool: True if credentials match, False otherwise.
        """
        if not isinstance(u, str) or not isinstance(p, str):
            return False
        # Do not print credentials or errors for security
        return u == self.credentials["user"] and p == self.credentials["password"]


class App:
    def __init__(self, data_manager: DataManager, authenticator: Authenticator):
        """
        Initialize the App with a data manager and authenticator.

        Args:
            data_manager (DataManager): The data manager instance.
            authenticator (Authenticator): The authenticator instance.
        """
        self.data_manager = data_manager
        self.authenticator = authenticator

    def handle_command(self, cmd: str, value: Optional[str] = None):
        """
        Handle a command by delegating to the appropriate data manager method.

        Args:
            cmd (str): The command to execute ("add", "show", "save").
            value (Optional[str], optional): The value to add if command is "add". Defaults to None.
        """
        if cmd == "add" and value is not None:
            self.data_manager.add(value)
        elif cmd == "show":
            self.data_manager.show()
        elif cmd == "save":
            self.data_manager.save()
        else:
            print("Unknown command.")

    def run(self):
        u_in = input("User: ")
        p_in = input("Pass: ")
        if self.authenticator.authenticate(u_in, p_in):
            print("Welcome")
            while True:
                cmd = input("What to do? (add/show/save/exit): ")
                if cmd == "exit":
                    break
                elif cmd == "add":
                    v = input("Value: ")
                    self.handle_command("add", v)
                else:
                    self.handle_command(cmd)
        else:
            print("Wrong!")


# Example usage
if __name__ == "__main__":
    persistence = DataPersistence()
    data_manager = DataManager(persistence)
    authenticator = Authenticator(user="admin", password="12345")
    app = App(data_manager, authenticator)
    app.run()


# More dead code or redundant logic
def calculate_something_else(x):
    # This is never used
    res = 0
    for i in range(x):
        res += i
    return res
