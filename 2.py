# Job Sequencing with Deadlines using Greedy Method (with user input)

class Job:
    def __init__(self, job_id, deadline, profit):
        self.id = job_id
        self.deadline = deadline
        self.profit = profit


def job_sequencing(jobs):
    # Step 1: Sort jobs in descending order of profit
    jobs.sort(key=lambda x: x.profit, reverse=True)

    # Step 2: Find maximum deadline to define time slots
    max_deadline = max(job.deadline for job in jobs)

    # Step 3: Initialize all time slots to be free (-1 means free)
    slot = [-1] * max_deadline

    # Step 4: To store the sequence of jobs
    job_order = ['_'] * max_deadline

    # Step 5: Schedule jobs using Greedy approach
    for i in range(len(jobs)):
        # Try to find a free slot for this job (starting from its deadline - 1)
        for j in range(jobs[i].deadline - 1, -1, -1):
            if slot[j] == -1:
                slot[j] = i  # Job scheduled
                job_order[j] = jobs[i].id
                break

    # Step 6: Display result
    print("\nJob Sequence:", end=" ")
    total_profit = 0
    for i in range(max_deadline):
        if slot[i] != -1:
            print(job_order[i], end=" ")
            total_profit += jobs[slot[i]].profit

    print("\nTotal Profit:", total_profit)


# -----------------------------
# Main program (with user input)
# -----------------------------
if __name__ == "__main__":
    print("Job Sequencing with Deadlines using Greedy Method\n")

    n = int(input("Enter number of jobs: "))

    jobs = []
    for i in range(n):
        print(f"\nEnter details for Job {i + 1}:")
        job_id = input("Job ID (e.g. A, B, C): ")
        deadline = int(input("Deadline: "))
        profit = int(input("Profit: "))
        jobs.append(Job(job_id, deadline, profit))

    job_sequencing(jobs)
