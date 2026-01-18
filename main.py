import os
class DatasetManagement:
    def __init__(self,numerical_path,categorical_path,threshold):
        #this is the code section for initializing our class and some variable names
        self.numerical_path=numerical_path #this indicates numerical path in the class parameter
        self.categorical_path=categorical_path #this indicates categorical path in the class parameter
        self.numericaldata=None #i first initited numerical data to be none so i can input read file later
        self.categoricaldata=None #i first initited categorical data to be none so i can input read file later
        self.threshold = threshold #we will need to add a threshold value in our class parameter
        self.maximum=None #max value first initiated as none
        self.minimum=None #min value first initiated as none
        self.categories = set() # categorical value be uniques
        self.average=0 #average value set to zero initially
        self.count=0 #count value set to zero initially
        self.total=0 #total value set to zero initially
        self.data = [] #data value set to empty array initially
    def load_numerical_file(self,):
        # Load numerical data file
        try:
            if not os.path.exists(self.numerical_path):
                raise FileNotFoundError("Numeric data file not found.")

            with open(self.numerical_path, "r") as file:
                self.numericaldata = file.readlines()
              #this raise value error if file is empty
                if not self.numericaldata:
                    raise ValueError("Numeric data file is empty.")
                #this append numerical values into our data array
                for line in self.numericaldata:
                    try:
                        value = float(line.strip())
                        self.data.append(value)
                    except ValueError:
                        print(f"Skipping invalid value: {line.strip()}")
            return True
        except (FileNotFoundError, ValueError) as e:
            print(e)
            return False
    def load_categorical_file(self,):
         # Load categorical data file
       try:
            #this raise filenotfound error if file is not fount
            if not os.path.exists(self.categorical_path):
                raise FileNotFoundError("Category file not found.")

            with open(self.categorical_path, "r") as file:
                for line in file:
                    self.categories.add(line.strip())
            return True

       except FileNotFoundError as e:
            print(e)
            return False

       return True
    #this calculate average value
    def calculate_average(self,):
        self.total=0
        self.count=0
        for value in self.data:
            self.total += value
            self.count += 1
        self.average=self.total / self.count
        return  self.average if self.count != 0 else 0
    #this calculate_minimum value
    def calculate_minimum(self,):
        if not self.data:
            return None
        minimum = self.data[0]
        for value in self.data:
            if value < minimum:
                minimum = value
        self.minimum=minimum
        return self.minimum
    #this calculate_maximum value
    def calculate_maximum(self,):
        if not self.data:
            return None
        maximum = self.data[0]
        for value in self.data:
            if value > maximum:
                maximum = value
        self.maximum=maximum
        return self.maximum
    #this code block evaluate the threshold values
    def Threshold_performance(self):
        if self.average >= self.threshold:
            return "High Performance"
        else:
            return "Needs Improvement"
    #this code block is our endpoint for displaying the result after perfoming other function above
    def display_results(self):
        print("\n--- DATASET MANAGEMENT ANALYSIS RESULTS ---")
        print(f"Total: {self.total}")
        print(f"Average: {self.average}")
        print(f"Minimum: {self.minimum}")
        print(f"Maximum: {self.maximum}")
        print(f"Performance: {self.Threshold_performance()}")
        print(f"Unique Categories Count: {len(self.categories)}")
    #this saves our report into a file name report.txt
    def save_report(self, filename="report.txt"):
        with open(filename, "w") as file:
            file.write("DATASET ANALYSIS REPORT\n")
            file.write("-----------------------\n")
            file.write(f"Total: {self.total}\n")
            file.write(f"Average: {self.average}\n")
            file.write(f"Minimum: {self.minimum}\n")
            file.write(f"Maximum: {self.maximum}\n")
            file.write(f"Performance: {self.Threshold_performance()}\n")
            file.write(f"Unique Categories Count: {len(self.categories)}\n")

        print(f"\nReport saved to {filename}")


if __name__=="__main__":
    dataset = DatasetManagement(
    numerical_path="./numerical.txt",
    categorical_path="./categories.txt",
    threshold=50
)

    dataset.load_numerical_file()
    dataset.load_categorical_file()
    dataset.calculate_average()
    dataset.calculate_maximum()
    dataset.calculate_minimum()
    dataset.Threshold_performance()
    dataset.display_results()
    dataset.save_report()