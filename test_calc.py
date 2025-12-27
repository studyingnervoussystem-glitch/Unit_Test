from calculator import square

def main():
    test_square()


def test_square():
    if square(2) != 4:
        print("Error")
    if square(3) != 9:
        print("Incorrect")

if __name__ == "__main__":
    main()
