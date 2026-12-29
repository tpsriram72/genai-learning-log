def say_hello():
    return "Hello!"

def main():
    print("Main is running")
    print(say_hello())

print("This file's __name__ is:", __name__)

if __name__ == "__main__":
    main()