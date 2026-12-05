

   

class UserProfile:
    def __init__(self, username, email, age):
        self.username = username
        self.email = email
        self.age = age
    def update_email(self, new_email):
        self.email =  new_email
        return f"Update to : {self.email}"