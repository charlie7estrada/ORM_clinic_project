from models import Owners, session 
#Need the Users model to create and search for users
#need the sesssion to add users to our db



#Create Login function
#get email and password from user
#check database for owner with the given email
#if you find an owner, check if the found owners password is the same as the given password
#if so return user
def login():
    email = input("Enter email: ")
    password = input("Enter password: ")
    user = session.query(Owners).filter_by(email=email).first()
    if not user:
        print("Email not found")
        return None
    if user.password != password:
        print("Incorrect password.")
        return None
    return user



#Create Register function
#get all info required to create an owner from the user
#try and create an Owner from the info (will fail if email is already in user)
#if you succeed return user
#except error and print message
def register():
    name = input("Enter your name: ")
    phone = input("Enter your phone number: ")
    email = input("Enter your email: ")
    password = input("Enter your password: ")

    user = Owners(name=name, phone=phone, email=email, password=password)
    session.add(user)
    session.commit()
    print(f"Registration successful! Welcome, {user.name}.")
    return user


