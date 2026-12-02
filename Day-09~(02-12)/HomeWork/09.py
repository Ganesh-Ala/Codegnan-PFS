print('''9. Movie or Short Video
If a person has at least 2 hours of free time, suggest a movie; otherwise, suggest a short video.
Test Case 1
Input: Free time: 3 hours
Output: Watch a movie
Test Case 2
Input: Free time: 1 hour
Output: Watch a short video  ''')
print()

free_time = int(input("Enter your Hours: "))
if free_time >= 2:
    print("Watch a movie")
else:
    print("Watch a short video")