# ============================================
# AI Study Planning Agent (Rule-Based)
# Simulates an Agentic AI that creates a study plan
# ============================================

print("===================================")
print("        AI STUDY PLANNING AGENT     ")
print("===================================\n")

# ---- Step 1: Take User Goal ----
goal = input("What do you want to learn? ")

days = int(input("In how many days do you want to complete it? "))

hours_per_day = float(input("How many hours can you study per day? "))

print("\nAnalyzing your goal...")
print("Designing an execution strategy...\n")


# ---- Step 2: Agent Decides Strategy ----
total_hours = days * hours_per_day

if total_hours < 10:
    level = "Crash Plan"
elif total_hours < 25:
    level = "Balanced Plan"
else:
    level = "Deep Learning Plan"

print(f"Selected Strategy: {level}")
print(f"Total Study Hours Available: {total_hours} hrs\n")


# ---- Step 3: Break Goal Into Tasks (Task Decomposition) ----
def generate_tasks(goal_topic):
    return [
        f"Understand fundamentals of {goal_topic}",
        f"Learn key concepts and terminology",
        f"Practice beginner-level problems",
        f"Build small hands-on examples",
        f"Solve intermediate challenges",
        f"Revise and strengthen weak areas",
        f"Create a mini project using {goal_topic}"
    ]


tasks = generate_tasks(goal)


# ---- Step 4: Generate Daily Plan (Planning Ability) ----
print("Generating your personalized schedule...\n")

task_index = 0
tasks_per_day = len(tasks) / days

for day in range(1, days + 1):
    print(f"Day {day} Plan:")

    if task_index < len(tasks):
        print(f" • {tasks[int(task_index)]}")
        task_index += tasks_per_day
    else:
        print(" • Revision + Practice + Reflection")

    print(f"   Recommended Study Time: {hours_per_day} hours\n")


# ---- Step 5: Intelligent Advice (Adaptive Feedback) ----
print("AI Advice:")

if hours_per_day < 2:
    print("→ Focus on daily consistency. Small progress compounds.")
elif hours_per_day < 4:
    print("→ Good balance. Prioritize understanding over speed.")
else:
    print("→ High effort detected. Schedule revision to avoid burnout.")

if days <= 3:
    print("→ Tight deadline. Focus only on core concepts.")
elif days <= 7:
    print("→ Enough time for practice + reinforcement.")
else:
    print("→ Excellent timeline. Aim for mastery and application.")


# ---- Step 6: Completion Message ----
print("\n===================================")
print(" Your AI-Generated Study Plan is Ready ")
print(" Stay consistent and execute the plan! ")
print("===================================")