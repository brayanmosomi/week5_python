#create a class representing anything you like
class smartphone:
    def __init__(self, brand,model,storage):
        self.brand = brand
        self.model = model
        self.storage = storage
        
#add attributes and methods to bring it to life
    def phone_call(self,number):
        return f"Calling {number} from {self.model}"
    def phone_info(self):
        return f"{self.brand} {self.model} with {self.storage}GB storage"
    def send_message(self, number,message):
        return f"Sending message to {number}: {message}"
#use constructors to initialize your objects with unique values
phone1 = smartphone("samsung","Galaxy S20",128)
print(phone1.phone_info())
print(phone1.phone_call("0708826679"))
print(phone1.send_message("123-456-7890","Hello!"))


#add an inheritance laye to explore polymorphism

class camera(smartphone):
    def __init__(self, brand, model, storage,megapixels):
        super().__init__(brand, model, storage)
        self.megapixels = megapixels
    def take_photo(self):
        return f"Taking a photo with {self.megapixels}MP camera on {self.model}"
    def phone_info(self):
        return f"{self.brand} {self.model} with {self.storage}GB storage and {self.megapixels}MP camera"
#demonstrate encapsulation by restricting access to certain attributes or methods   

camera1 = camera("samsung","samsung s20",128,12)
print(camera1.phone_info())











#create a program that includes animal or vehicles with the same actions make each class define move diffrently
class vehicle:
    def move(self):
        pass
class car:
    def move(self):
        return "driving"
    
class boat:
    def move(self):
        return "sailing"
    
class airplane:
    def move(self):
        return "flying"

class bycicle:
    def move(self):
        return "pedaling"
    
vehicles = [car(), boat(), airplane(), bycicle()]
for v in vehicles:
    print(v.move())