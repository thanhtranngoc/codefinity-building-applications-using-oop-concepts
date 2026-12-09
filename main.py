class Product:
    def __init__(self, name):
        self.name = name
        
        def speak(self):
            return f"{self.name} n."
class Electronics(Product):
    def play(self):
        return f"{self.name} this is an electronic product."    
class Clothing(Product):
    def play(self):
        return f"{self.name} this is a clothing product."

# The Article class inherits from the Publication class
#class Article(Publication):
    #pass
    
#article = Article('Inheritance in Python')      
#article.print_title()