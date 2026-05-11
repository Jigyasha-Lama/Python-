import os

# Specify the directory path you want to list
path = "/"

# Use the OS module to list the directory content
contents = os.listdir(path)

# Print the contents of the directory
print("Contents of the directory are:")

for item in contents:
    print(item)