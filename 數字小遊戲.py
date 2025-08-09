secret_number = 69
while True:
    guess = int(input("猜猜這個1到1000的神奇小數字: "))
    if guess > secret_number:
        print("太大了傻逼")
    elif guess < secret_number:
        print("太小了傻逼")
    else:
        print("你還是有點腦嘛")
        break
