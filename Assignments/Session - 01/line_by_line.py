"""
4.	Create 'line_by_line.py' by copying your visiting card and misspelling print as `pritn` on line 4. Run it from the terminal with `python line_by_line.py` and paste the full terminal output as a comment at the end of the file. Hint: Save the file before running; the output shows which lines ran before the error stopped the program. Constraint: Keep the mistake in the saved file.
"""

print("""
|---------------------------------------|
|        BOTNICAL TECHNOLOGIES          |
|---------------------------------------|
|   Owner: Tech Burner                  |    
|   Python | AI/ML | Java | Internship  |
|   City: Mumbai | Delhi                |
|   Contact: 8050480504                 | 
|---------------------------------------|
""")

pritn("""
|---------------------------------------|
|        BOTNICAL TECHNOLOGIES          |
|---------------------------------------|
|   Owner: Tech Burner                  |    
|   Python | AI/ML | Java | Internship  |
|   City: Mumbai | Delhi                |
|   Contact: 8050480504                 | 
|---------------------------------------|
""") # python execute code line by line and stop automatic where compiler meet an error

print("""
|---------------------------------------|
|        BOTNICAL TECHNOLOGIES          |
|---------------------------------------|
|   Owner: Tech Burner                  |    
|   Python | AI/ML | Java | Internship  |
|   City: Mumbai | Delhi                |
|   Contact: 8050480504                 | 
|---------------------------------------|
""")


'''

Traceback (most recent call last):
  File "e:\06Aug_Kevin_Python\Assignments\Session - 01\line_by_line.py", line 16, in <module>
    pritn("""
    ^^^^^
NameError: name 'pritn' is not defined. Did you mean: 'print'?

'''

