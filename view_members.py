from Database.db import get_all_members

members = get_all_members()

for member in members:
    print(member)