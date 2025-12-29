import pyperclip
import json
import Settings

def logg():
    print(json.dumps(copys, indent=4))


print("***WELCOME IN TEXT BOMBER***")
usertext = input("Enter your text: ")
l = int(input("Enter your l! "))

result = usertext * l
print(result)

pyperclip.copy(result)
print("Текст скопирован в буфер обмена!")

copys = {
    "text": result
}

with open("data.json", "w", encoding="utf-8") as f:
    json.dump(copys, f, indent=4, ensure_ascii=False)

print("Текст сохранён в data.json")

print("Do you want to see logged in? (y/n)")
choice = input("Enter your choice: ")
if choice == "y":
    logg()
if choice == "n":
    exit()

Settings.randomnum()
