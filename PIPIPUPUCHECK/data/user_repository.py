from model.user import User  # Добавляем импорт

class UserRepository:
    def __init__(self):
        self.users = []
        self.next_id = 1
        # Add a default admin user for testing
        self.add_user("admin", "password", "Administrator", "admin")

    def add_user(self, username, password, full_name, role, email="", phone=""):
        user = User(username, password, full_name, role, email, phone)
        user.id = self.next_id
        self.users.append(user)
        self.next_id += 1
        return user

    def get_user_by_username(self, username):
        for user in self.users:
            if user.username == username:
                return user
        return None

    def get_user_by_id(self, user_id):
        for user in self.users:
            if user.id == user_id:
                return user
        return None