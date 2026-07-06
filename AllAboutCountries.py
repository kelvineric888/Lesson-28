class India():
    def capital(self):
        print("New Delhi is the capital of India.")

    def language(self):
        print("Hindi is the most widely spoken language of India.")

    def type(self):
        print("India is a developing country.")


class USA():
    def capital(self):
        print("Washington, D.C. is the capital of USA.")

    def language(self):
        print("English is the primary language of USA.")

    def type(self):
        print("USA is a developed country.")


class Philippines():
    def capital(self):
        print("Manila is the capital of the Philippines.")

    def language(self):
        print("Tagalog is the most common language in the Philippines")
    
    def type(self):
        print("Philippines is a developing country.")



obj_ind = India()
obj_usa = USA()
obj_phi = Philippines()


for country in(obj_ind, obj_usa, obj_phi):
    country.capital()
    country.language()
    country.type()

    

    