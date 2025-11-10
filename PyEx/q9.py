class dog:
    def speak(self):
        return "Woof!"
class wolf(dog):
    def speak(self):
        return "Howl!"

for a in (dog(), wolf()):
    print(a.speak())