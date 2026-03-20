def demo():
    a = [1, 2, 4, 5]
    print("start:", a)

    a.insert(2, 3)
    print("insert 3 @2:", a)

    a.append(6)
    print("append 6:", a)

    a.pop(1)
    print("pop index 1:", a)

    a.remove(4)
    print("remove value 4:", a)

    del a[0]
    print("del index 0:", a)

if __name__ == "__main__":
    demo()