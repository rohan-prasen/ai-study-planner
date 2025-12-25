from sklearn.linear_model import LinearRegression

class AIStudyPlanner:

    # Initialize the model, seed data, and state
    def __init__(self):
        self.model = LinearRegression()
        self.X = [[2,14],[4,10],[6,5],[8,2]]
        self.y = [1,2,3.5,5]
        self.records = []
        self.trained = False
    
    # Add study record
    def add_record(self):
        s = input("Subject: ")
        d = int(input("Difficulty (1-10): "))
        u = int(input("Urgency (days left): "))
        h = float(input("Actual Study hours: "))
        self.X.append([d,u])
        self.y.append(h)
        self.records.append([s,d,u,h])
        print("Record added.")

    # Train ML model
    def train(self):
        self.model.fit(self.X, self.y)
        self.trained = True
        print("AI trained successfully.")
    
    # Predict study hours
    def predict(self):
        if not self.trained:
            print("Train AI first.")
            return
        d = int(input("Difficulty (1-10): "))
        u = int(input("Urgency (days left): "))
        h = self.model.predict([[d,u]])
        print(f"Recommended study hours: {h[0]:.2f} hours")
    
    # Calculate productivity score
    def score(self):
        if not self.records:
            print("No study data yet.")
            return
        avg = sum(record[3] for record in self.records) / len(self.records)
        print(f"Productivity score: {min(100,int(avg*20))}/100")

    # Show study summary
    def summary(self):
        if not self.records:
            print("No records found.")
            return 
        for s,d,u,h in self.records:
            print(f"{s} | Diff:{d} | Days:{u} | Hours:{h}")
    
    # Main command menu
    def menu(self):
        while True:
            print("\n1.Add 2.Train 3.Predict 4.Score 5.Summary 6.Exit")
            choice = input("Enter your choice: ")
            if choice == "1":
                self.add_record()
            elif choice == "2":
                self.train()
            elif choice == "3":
                self.predict()
            elif choice == "4":
                self.score()
            elif choice == "5":
                self.summary()
            elif choice == "6":
                print("Goodbye!")
                break
            else:
                print("Invalid choice. Please try again.")

AIStudyPlanner().menu() 