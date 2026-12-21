entry = "I set it as my ringtone to wake up faster. Now I can sleep through phone calls too."

print(entry)

try:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry + "\n")
except OSError:
    pass
