def barra():
    x = 10
    a = 0
    while x > a:
        a += 1
        print("*"*a," "*(x-a))
    print("Done!")
if __name__ == "__main__":
    try:
        barra()
    finally:
        print("Finished execution.")