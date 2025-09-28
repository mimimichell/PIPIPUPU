class User:
    def __init__(self, username, password, full_name, role, email="", phone=""):
        self.username = username
        self.password = password  # In real-world, hash the password!
        self.full_name = full_name
        self.role = role
        self.email = email
        self.phone = phone
        self.id = None

    def __str__(self):
        return f"User(id={self.id}, username={self.username}, role={self.role})"

    def change_password(self, new_password):
        # In real-world, hash the password!
        self.password = new_password