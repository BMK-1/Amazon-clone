class User:
    def __init__(self, username, email, password):
        self.username = username
        self.email = email
        self.password = password

    def __repr__(self):
        return f"<User {self.username}>"

    def check_password(self, password):
        return self.password == password

    def update_email(self, new_email):
        self.email = new_email

    def update_password(self, new_password):
        self.password = new_password