class Book:
    def __init__(self,title,author,copies):
        self.title = title
        self._author = author
        self.__copies = copies
    def display_details(self):
        print("Title: ", self.title)    
        print("Author: ",self._author)
        print("copies: ", self.__copies)    
    def borrow_book(self, new_copies):
        if new_copies > 0:
            self.__copies -= new_copies
            print(f"{new_copies} book borrowed successfully",) 
        else:
            print("not borrowed")       
    def return_book(self, retun_copies):
        if retun_copies > 0:
            self.__copies += retun_copies
            print(f"{retun_copies} books returned successfully")
        else:
            print("no books returned")
book1 = Book("python basics","qase",10) 

book1.borrow_book(3)  
book1.return_book(2)
print("Updated Book Details")
print("--------------------")
book1.display_details()                     