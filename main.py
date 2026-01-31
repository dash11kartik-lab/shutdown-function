def shutdown():
    choice=input("would you like to shutdown program ")
    if choice=="yes":
        print("shutting down")
    elif choice=="no":
        print("abort shutdown")
    else:
        print("sorry")
shutdown()