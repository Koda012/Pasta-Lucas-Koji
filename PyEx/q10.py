class person:
    def walk(self):
        return "Walking"
    def scream(self):
        return "aaaaaaH"

class baby(person):
    def scream(self):
        return "buaaaaaaaaaaa"
    def walk(self):
        return "Crawling"

for a in (baby(),):
    print(a.walk())
    print(a.scream())