def get_full_name(first_name : str, last_name : str, age: int) -> str:


    full_name = first_name.title() + " " + last_name.title() + " is this old " + str(age)
    return full_name


print(get_full_name("john", "doe", 20))
