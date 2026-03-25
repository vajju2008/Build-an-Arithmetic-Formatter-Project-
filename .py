def arithmetic_arranger(problems, show_answers=False):
    # Error: Too many problems
    if len(problems) > 5:
        return 'Error: Too many problems.'

    first_line = []
    second_line = []
    dashes = []
    results = []

    for problem in problems:
        parts = problem.split()
        operand1 = parts[0]
        operator = parts[1]
        operand2 = parts[2]

        # Error: Operator must be '+' or '-'
        if operator not in ['+', '-']:
            return "Error: Operator must be '+' or '-'."

        # Error: Numbers must only contain digits
        if not (operand1.isdigit() and operand2.isdigit()):
            return 'Error: Numbers must only contain digits.'

        # Error: Numbers cannot be more than four digits
        if len(operand1) > 4 or len(operand2) > 4:
            return 'Error: Numbers cannot be more than four digits.'

        # Calculate width of the problem
        # The width is the length of the longest operand + 2 spaces (for operator and gap)
        length = max(len(operand1), len(operand2)) + 2
        
        top = operand1.rjust(length)
        bottom = operator + operand2.rjust(length - 1)
        line = "-" * length
        
        first_line.append(top)
        second_line.append(bottom)
        dashes.append(line)

        if show_answers:
            if operator == '+':
                res = str(int(operand1) + int(operand2))
            else:
                res = str(int(operand1) - int(operand2))
            results.append(res.rjust(length))

    # Join the lines with four spaces between problems
    arranged_problems = "    ".join(first_line) + "\n" + \
                        "    ".join(second_line) + "\n" + \
                        "    ".join(dashes)
    
    if show_answers:
        arranged_problems += "\n" + "    ".join(results)

    return arranged_problems