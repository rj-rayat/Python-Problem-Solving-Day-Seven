info = {
    "bangla":int(input("Enter your Bangla marks : ")),
    "english":int(input("Enter your English marks : ")),
    "math":int(input("Enter your Math marks : ")),
}

total = 0
failed = False

for i in info.values():
    if i < 33:
        failed = True
    total = total + i

average = total / len(info)

if failed and average > 70 :
    print(f"He is failed but average is above 70")
elif failed:
    print("He is failed")
else:
    print(f"His total marks is {total} and he got average {average}")
