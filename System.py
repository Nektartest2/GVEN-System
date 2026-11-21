import os
import time
import hashlib



def comm_4():
 number_1 = 0
 text = input("Enter text :")
 data = input("Enter the desired character :")
 for text_ex in text:
     if text_ex == data:
         number_1 += 1
 print(number_1,"matches found")
 del data
 del text
     
    
def comm_5():
 code_str = input("Enter the code: ")
 time.sleep(1)
 exec(code_str)
 if code_str == "":
  print("\033[1;31mError:\033[0m code_str = null")
 else:
  print("\n\033[32mDone!\033[0m")
  del code_str
  
def sha_224_criate():
    text = input("enter data: ")
    hash_object = hashlib.sha224(text.encode('utf-8'))
    hex_hash = hash_object.hexdigest()
    print("\n"+hex_hash)
    main_sha_mode()  

def sha_256_criate():
    text = input("enter data: ")
    hash_object = hashlib.sha256(text.encode('utf-8'))
    hex_hash = hash_object.hexdigest()
    print("\n"+hex_hash)
    main_sha_mode()
        
def sha_512_criate():
    text_3 = input("enter data: ")
    hash_object_2 = hashlib.sha512(text_3.encode('utf-8'))
    hex_hash_2 = hash_object_2.hexdigest()
    print("\n"+hex_hash_2)
    main_sha_mode()
    
def help():
    print("\033[32m"+"commands:\n sha_256_create: create sha_256 hesh\n sha_512_create: create sha_512 hesh\n sha_224_create: create sha_224 hesh\n exit: exit from sha_mode"+"\033[0m")
    main_sha_mode()
    
def main_sha_mode():
    cmd = input("sha_mode >>>: ")
    if cmd == "sha_256_create":
        sha_256_criate()
    elif cmd == "sha_512_create":
        sha_512_criate()
    elif cmd == "сравнение":
        sravne()
    elif cmd == "help": 
        help()
    elif cmd == "sha_224_create":
        sha_224_criate()
    elif cmd == "exit":
        main()    
    else:
        print("\033[31m"+cmd+": Not command\033[0m")
        main_sha_mode()






def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")
    
def comm_3():
    
 t = time.localtime(time.time())
 localtime = time.asctime(t)
 str = "Current Time:" + time.asctime(t)
 print(str)
 main()
 
def other_1():
    clear_screen()
    print("\n #\n")
    time.sleep(0.3)
    print(" #\n# #\n #\n")
    time.sleep(1)
    print(" #\n###\n #\n")
    time.sleep(1)
    print(" #\n# #\n #\n")
    time.sleep(0.3)
    print("\n #\n")
    time.sleep(0.7)
    clear_screen()
    
def comm_1():
    try:
        num_1 = int(input("Enter 1 value: "))
        num_2 = int(input("Enter 2 value: "))
        print("Addition:", num_1 + num_2)
        print("Subtraction:", num_1 - num_2)
        print("Multiplication:", num_1 * num_2)
        if num_2 != 0:
            print("Division:", num_1 / num_2)
        else:
            print("\033[1;31mError:\033[0mdivision by 0")
    except ValueError:
        print("\033[1;31mError:\033[0mYou must enter integers!")


def comm_2():
    print('\033[32mtest: Displays the text "Test"\nhelp: Displays a list of commands\ncalculator: Opens the calculator\033[0m')
    print('\033[32mclear: Clears the screen\nanimation_1: Starts animation #1\ntime: Displays the time\nexit: closes the line\033[0m')
    print('\033[32msearch: finds matches\nmps: executes a micro Python script\nsha_mode: opens the hashing module\033[0m')
  
print('Type "help" to open the list of commands')

def main():
    while True:
        comm_in = input(">>> ").strip()
        
        if comm_in == "test":
            print("test")
        elif comm_in == "calculator":
            comm_1()
        elif comm_in == "help":
            comm_2()
        elif comm_in == "clear":
            clear_screen()
        elif comm_in == "animation_1":
            other_1()
        elif comm_in == "exit":
            print("Exiting the program...")
            break
        elif comm_in == "search":
            comm_4()
        elif comm_in == "time":
            comm_3()
        elif comm_in == "mps":
            comm_5()
        elif comm_in == "sha_mode":
            main_sha_mode()
        else:
             print(f"{comm_in}",":""\033[1;31m Not command\033[0m")

if __name__ == "__main__":
    main()