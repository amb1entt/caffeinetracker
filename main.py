from datetime import datetime
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator
import matplotlib
matplotlib.use('TkAgg')

def loadCSV():
    try:
        df = pd.read_csv("data.csv")
    except FileNotFoundError:
        df = pd.DataFrame(columns=["brand", "flavor", "caffeine", "dateTime"])
        df.to_csv('data.csv', index=False)
    return df

def saveCSV(df):
    df.to_csv('data.csv', index=False)

def get_number(prompt, exitAllowed):
    """Get input from user
    Args:
        prompt (string) - the text displayed during input
        exitAllowed (boolean) - whether the character 'E' is allowed
    Returns:
        userInput (int) - user input as an integer
    """
    while True:
        try:
            userInput = input(prompt).strip()
            if (userInput == ""):
                print("==>Try again")
                continue
            if exitAllowed:     # check whether exit character is allowed (boolean)
                if (userInput.upper() == "E"):
                    return ("E")        
            if (int(userInput) >= 0):       # ensures input is non-negative
                return (int(userInput))
        except ValueError:
            print("==>Enter a number")

def get_text(prompt):
    """Get input from user
    Args:
        prompt (string) - the text displayed during input
    Returns:
        userInput (string) - UPPERCASE user input   
    """
    while True:
        try:
            userInput = input(prompt).strip()
            if (userInput == ""):
                print("==>Try again")
                continue
            return (userInput.upper())
        except Exception as e:
            print(f"==>Error has occured: {e}")
       
def add_entry(needSave):
    """Get beverage info from user
    Args:
        needSave (boolean) - whether user input should be added to the dataset or returned 
    Returns:
        [dependent on args] brand (string), flavor (string), caffeineAmount (int) - beverage information 
    """
    print("\n<==ADD AN ENTRY==>")
    brand = get_text("Type -- ")
    flavor = get_text("Flavor -- ")
    caffeineAmount = get_number("AF (mg) -- ", False)

    if (needSave):
        df = loadCSV()       

        nowObj = datetime.now()     # obtains current time
        dateTime = nowObj.strftime("%H:%M %d/%m/%Y")        # formats current time

        entry = [brand, flavor, caffeineAmount, dateTime]      # builds new entry as a list
        df.loc[len(df)] = entry     # appends new entry to CSV

        saveCSV(df)
        print("==>Success")
    else: return (brand, flavor, caffeineAmount)

def modify_entry():
    """Modify one of the previous 10 entries. Calls add_entry()
    Args:
        none
    Returns:
        none
    """
    while True:     # while loop to select modification action
        print("\n<==MODIFY AN EXISTING ENTRY==>")
        df = loadCSV()
        print (df.head())       #print previous 5 entries

        choice = get_text("(D) edit, (R) remove, (E) exit -- ")
        if (choice == "E"):
            return
        elif (choice not in ("D", "R")):
            continue
        
        while True:     # navigation and index selection validation
            indexToModify = get_number("Specify index number or 'E' to exit -- ", True)
            if (indexToModify == "E"):
                break      # leave loop
            elif (indexToModify in df.index):
                break
            else:
                print("==>Index not in table")
        
        if (indexToModify == "E"):      # redundant, but protects following statements from executing while var is str 'E'
            continue        # restarts DRE loop
        
        elif (choice == "D"):     # edit an existing entry
            brand, flavor, caffeineAmount = add_entry(False)        # call add_entry() function to obtain new beverage details
            dateTime = get_text("Date/Time (24hr) hh:mm dd/mm/yyyy -- ")
            newEntry = [brand, flavor, caffeineAmount, dateTime]      # bulid new entry as a list

            print(f"Confirm modification: \n {df.loc[indexToModify]}\n New:\n {newEntry}")   

            confirm = get_text(f"Confirm edit (Y/N) -- ")        # get user conformation before modification commit
            if (confirm == "Y"):
                    df.loc[indexToModify] = newEntry        # overwrites selected index with updated 'newEntry'
                    saveCSV(df)
                    print ("==>SUCCESS")
            elif(confirm == "N"):
                    print("==>CANCELED")
    
        elif (choice == "R"):       # remove an exisiting entry
            confirm = get_text(f"Confirm deletion of \n{df.loc[indexToModify]} \n(Y/N) -- ")        # get user conformation before modification commit
            if (confirm == "Y"):
                df = df.drop(index=[indexToModify])     # drop row
                saveCSV(df)
                print ("==>SUCCESS") 
            elif(confirm == "N"):
                print("==>CANCELED")              

def view_data():
    """User selects between 4 chart presets that built from most recent dataset
    Args:
        none
    Returns:
        none; makes a bunch of cool graphics though.
    """
    
    while True:     # navigation and chart selection 
        print("\n<==VIEW DATA==>")
        df = loadCSV()

        if df.empty:        # protects against crashes from loading empty datasets
            print("No entries loaded")
            return

        prompt = ("Specify chart type or 'E' to exit\n"
                  "1 - [Bar Chart] - flavor frequency\n"
                  "2 - [Scatter Plot] - beverage consumption by time (24 hr)\n"
                  "3 - [Histogram] - beverage consumption frequency\n"
                  "4 - [Pie Chart] - total caffeine intake by dosage\n"
                  #"5 - [Line Chart] - caffeine consumption over 7 days\n" <- will add with more data
                  "-- ")
        
        choice = get_number(prompt, True)
        if (choice == "E"):
            return      # leave function
        elif (choice == 1):
            df["flavor"].value_counts().plot.bar(edgecolor='black', linewidth=1.5)      # selects 'flavor' column and sums duplicates
            showplt("Flavor Frequency", "Flavor", "Count", 1, )
        elif (choice == 2):
            combined_df = df.assign(fullName=df["brand"] + " - " + df["flavor"])        # combines 'brand' and 'flavor' into new column
            scatter_df = combined_df.assign(time=df["dateTime"].str.split(" ").str[0])      # removes the date from 'dateTime' 
            scatter_df.plot.scatter(x="time", y="fullName")
            showplt("Beverage Consumption", "Time", "Beverage", None)        
        elif (choice == 3):
            hist_df = df["dateTime"].str.split(":").str[0].astype(int)      # split time element of 'dateTime' to get hour. Convert to integer
            hist_df.plot.hist(bins=range(0, 25), edgecolor='black', linewidth=1.5)
            showplt("Beverage Consumption", "Time (1hr Buckets)", "Frequency", 1)
        elif (choice == 4):
            grouped_df = df.groupby("caffeine")       # group all beverages by caffeine dosage.
            total_df = grouped_df["caffeine"].sum()        # select caffeine colum and take sum
            total_df.plot.pie(autopct="%1.1f%%")        # autopct shows percentages on pie chart
            plt.title("Caffeine Intake by Dosage (mg)")      # pie chart has no x-label/y-label. Must call plt methods manually
            plt.show()
    
def showplt(title, xlabel, ylabel, yTickMultiple):
    plt.title(title)
    plt.xlabel(xlabel)
    if (yTickMultiple is not None):
        ax = plt.gca()      # MultipleLocator requires grabbing the current access
        ax.yaxis.set_major_locator(MultipleLocator(yTickMultiple))    # axis tick will exist every mulpile of 'yMultipleTicks'
    plt.ylabel(ylabel)
    plt.show()

def manual():
    """prints all valid navigation inputs
    Args:        
        none
    Returns:
        none
    """
    print(
        "\n<==MANUAL==>\n"
        "A - Add new entry\n"
        "M - Modify previous entry\n"
        "V - View data\n"
        "E - Exits gracefully\n"
        "man - Here, the manual\n"
    )

while True:
    print("\n<==MAIN MENU==>")
    userInput = get_text("(A) add, (M) modify, (V) view, (E) exit, or (man) -- ")

    #handles user input processing
    if (userInput == "A" ):
        add_entry(True)
    elif (userInput == "M"):
        modify_entry()
    elif (userInput == "V"):
        view_data()
    elif (userInput.lower() == "man"):
        manual()
    elif (userInput == "E"):
        break
    else:
        print("invalid input")