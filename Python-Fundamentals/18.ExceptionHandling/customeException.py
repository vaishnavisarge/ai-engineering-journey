
class BookLimitError(Exception):
    pass

def bookCount(count):
    if count >3:
        raise BookLimitError ("You can only borrow 3 books at a time")

try:
    bookCount(5)

except BookLimitError as error:
    print(error)

else:
    print("Book borrow successfully")