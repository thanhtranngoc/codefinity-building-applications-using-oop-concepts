
class Publication:
    def __init__(self, title):
        self.title = title
        #print("Title from Publication")
    def print_title(self):
        print(f"title: {self.title}")

# The Article class inherits from the Publication class
class Article(Publication):
    pass
    
article = Article('Inheritance in Python')      
article.print_title()