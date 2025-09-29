# working with strings
from pyscript import display, document

def student_profile(e):
    document.getElementById('output').innerHTML = " "

    data1 = document.getElementById('name').value
    data2 = document.getElementById('age').value
    data3 = document.getElementById('school').value

    message = f'''Student profile
    Name   : {data1}
    Age    : {data2}
    School : {data3}
    
    Notes :
    {data1} is currently {data2} years old and studies at {data3}.\n
    This information was available thanks to your inputs and displayed using\n
    a multiline string in Python through PyScript.
    '''

    display(message, target='output')