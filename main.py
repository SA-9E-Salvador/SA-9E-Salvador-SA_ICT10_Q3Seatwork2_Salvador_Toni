# Seatwork 2 - Third Quarter
from pyscript import display, document

def intrams_checker(e):
    document.getElementById('output').innerHTML = ''
    document.getElementById('image').innerHTML = ''
    
    # Get input values
    registration = document.querySelector('input[name="registration"]:checked').value
    clearance = document.querySelector('input[name="clearance"]:checked').value
    grade_level = int(document.getElementById('level').value)
    section = document.getElementById('section').value

    # Eligibility checks
    if registration != 'registered':
        display("❌ Not eligible: You are not registered for Intramurals. Please complete your online registration.", target='output')
    elif clearance != 'cleared':
        display("❌ Not eligible: You need to secure your medical clearance from the clinic.", target='output')
    elif grade_level < 7 or grade_level > 10:
        display("❌ Not eligible: Only students from Grades 7–10 can join the Intramurals.", target='output')
    else:
        # Assign team based on section
        if section == 'ruby':
            team = 'Blue Bears'
            img = '<img src= "blue bears.jpg" width="150">'
        elif section == 'emerald':
            team = 'Red Bulldogs'
            img = '<img src= "red bulldogs.jpg" width="150">'
        elif section == 'topaz':
            team = 'Yellow Tigers'
            img = '<img src= "yellow tigers.jpg" width="150">'
        else:
            team = 'Green Hornets'
            img = '<img src= "green hornets.jpg" width="150">'

        display(f"🎉 Congratulations! You are eligible to join the Intramurals!", target='output')
        display(f"Your assigned team is: {team}", target='output')
        document.getElementById("image").innerHTML = img
