# Intern Start

My first GitHub project.
my name is Parmis Yazdan doost.
This project contains some simple Python programs.
it has 3 files: 
hello.py is just a really simple program asks you about your name and your goal. and that's it. 
quiz.py ask you 3 question and gives you a feedback aboutit.
echo_mini.py can tell you about the time and by a dictionary list, if you use this 4 words : price, hello, help, mood it will talk back to you!





def split_seconds(total):
    days = total // 86400
    remain = total % 86400

    hours = remain // 3600
    mins = (remain % 3600) // 60
    sec = remain % 60

    return f"{days} days, {hours:02d}:{mins:02d}:{sec:02d}"