def validate_student(data):

    errors = {}


    if not data.get("name"):

        errors["name"] = "Name is required"



    if not data.get("age"):

        errors["age"] = "Age is required"



    elif data["age"] <= 0:

        errors["age"] = "Age must be positive"



    if not data.get("course"):

        errors["course"] = "Course is required"



    if not data.get("email"):

        errors["email"] = "Email is required"



    return errors