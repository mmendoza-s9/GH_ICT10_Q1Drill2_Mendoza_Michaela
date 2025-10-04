from pyscript import display, document # pyright: ignore[reportMissingImports]

def student_profile(e):
    document.getElementById('output').innerHTML = "" 
       
    name = document.getElementById('name').value
    age = document.getElementById('age').value
    school = document.getElementById('school').value

    message = f'''Student Profile\n
    Name:\t{name}
    Age:\t{age}
    School:\t{school}

    Notes:
    {name} is currently {age} years old and studies at {school}.
    This information was gathered through input fields and displayed using
    a multiline string in Python via Pyscript.
    '''
output_div = document.getElementById('output')
output_div.innerText = message

    display(message, target="output")
