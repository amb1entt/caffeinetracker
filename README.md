# Caffeine Tracker
The CaffeineTracker CLI application is an easy way to track caffeinated beverages in a way that allows for on-demand data visualization and future analysis. 

## Table of Contents
- [Introduction](#introduction)
- [Criteria & Constraints](#criteria--constraints)
  - [Functional Requirements](#functional-requirements)
  - [Constraints](#constraints)
- [Data Visualization](#data-visualization)
- [Getting Started](#getting-started)
  - [Prerequisites](#prerequisites)
  - [1. Clone the repository](#1-clone-the-repository)
  - [2. Create a virtual environment](#2-create-a-virtual-environment)
  - [3. Install dependencies](#3-install-dependencies)
  - [4. Launch](#4-launch)
  - [5. Navigation](#5-navigation)
- [Takeaways](#takeaways)
- [Limitations & Future Work](#limitations--future-work)
- [Updates](#updates)
## Introduction
I drink *a lot* of caffeine. I'm not addicted and I can stop at any time. As somebody who also enjoys looking at data to search for broader trends, my unhealthy desire has created an opportunity for meaningful data collection. I decided to make a functional application that tracks how much caffeine I consume and from what sources. I don't own a coffee maker, so if  "brand" and "flavor" seem more geared towards energy drinks, that's because the app was built primarily with energy drinks in mind.

This repo isn't a walkthrough or a 'how-to-code'. It's a general recap of the project's premise, what I accomplished, and what I learned. Feel free to inspect the code;  I included docstrings and comments to explain the main functions.

## Criteria & Constraints
### Functional Requirements
The following sets the floor for what the application must accomplish. 
- For each beverage, the application must collect:
	- **Beverage Brand** - the brand or sub-brand of drink consumed (e.g. Monster, Red Bull, Starbucks, etc, etc)
	- **Flavor** - the specific type of drink 
	- **Caffeine amount (mg)** - the 'dosage' of caffeine contained within the beverage
	- **Time/date** - self explanatory
- The application **must** be able to generate charts and graphs for different data views.
- Users **must** be able to perform standard CRUD operations.
### Constraints
- The application **must** be coded in Python
- Chatboxes (generative AI) are permitted **only** for sanity checking and complex debugging. Manual coding with trial-and-error is what ultimately builds valuable skills. 
- The application **must** be created in less than a week. 

## Data Visualization
Finding the best way to visually represent a dataset was more difficult than it appeared. For instance, a histogram and a bar graph appear similar but represent   different *types* of datasets. Even pie charts require careful deliberation behind what slices should actually represent.

The 4 types of built-in charts are:
1. **(Bar Chart) Flavor frequency** - represents the most common flavor of beverage.
2. (**Scatter Plot) Consumption by time of day** - plots all recorded beverages by time of day.
3. **(Histogram) Hourly consumption frequency** - displays the most common consumption times sorted into one-hour bins.
4. **(Pie Chart) Caffeine intake by brand** - visualizes each brand's contribution to total number of beverages consumed. 

>images of charts will be added upon gathering more data
> :)
## Getting Started
In the rare event that you want to try this project yourself, these are the steps that should be followed. 
### Prerequisites

| Package                   | Check                           |
| ------------------------- | ------------------------------- |
| Git                       | git --version                   |
| Python (tested with 3.14) | python --version                |
| pip or pip3               | pip --version or pip3 --version |
| Tkinter                   | python -m tkinter               |
### 1. Clone the repository
```shell
git clone https://github.com/amb1entt/CaffeineTracker.git

cd CaffeineTracker
```
### 2. Create a virtual environment
A virtual environment was created only because pip demanded it. In all seriousness, a virtual environment helps to create an isolated workspace where installed packages can exist on a per-project basis. This ultimately helps avoid versioning conflicts between projects and makes identifying the dependencies required for sharing a project with others dead simple. 

Start by creating a virtual environment inside the project folder.
```shell
python -m venv .venv
```

Activate the virtual environment using the command most appropriate for your operating system.

**Linux (bash)**
```bash
source .venv/bin/activate
```

**Windows (Powershell)**
```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies
```
python -m pip install -r requirements.txt
```

### 4. Launch
The application creates "data.csv" in the working directory if an existing "data.csv" is not found. The CSV is saved after additions, edits, and deletions.
```
python main.py
```

### 5. Navigation
I've been begging for a reason to add ASCII art and here it is. The following is the main navigation structure including the specific keystrokes in "( )".
```Text
Main Menu
├── (A) Add Entry
├── (M) Modify Entry
│   ├── (D) Edit
│   ├── (R) Remove
│   └── (E) Return
├── (V) View Data
│   ├── (1) Bar Chart
│   ├── (2) Scatter Plot
│   ├── (3) Histogram
│   ├── (4) Pie Chart
│   └── (E) Return
├── (man) Manual
└── (E) Exit
```


## Takeaways
CaffeineTracker is a straightforward project formed out of the desire to practice Python in a constructive way that produces tangible results. Aside from building my coding skills, other notable takeaways include: 
1. **Syntax review** - after learning Java and JavaScript, coming back to Python required revisiting syntax.
2. **Flow control** - building nested menus required understanding the differences between 'break', 'continue', and 'return'.  Basic, but important. 
3. **Error handling** - built familiarity with try/except statements to gracefully handle exceptions.
4. **Input validation** - foundational input validation was implemented such as variable type checks, integer sign checks, etc.
5. **Persistent storage** - the application uses a CSV file to store data between executions. Data is read only when necessary and then saved shortly after modification to minimize data loss.  
6. **Built familiarity with Pandas and Matplotlib** - knowing these libraries can be useful for network automation, analyzing logs, interpreting large datasets, general research, etc.
7. **Data preparation** - data preparation has an enormous impact on the value and contents of a chart or graph.  As somebody less familiar with data analysis and statistics, I frequently stumbled while deciding when to sum columns with shared attributes versus when to leave them separate. These foundational decisions extend to correctly identifying *which* columns will be used in a graph as it can make the difference between counting the number of beverages with the same amount of caffeine and counting the total amount of caffeine across all beverages.

## Limitations & Future Work
Like any program, my application has many known limitations. The following are the most significant or common limitations a user may experience while using the app.
- **Input validation** - only foundational input validation has been implemented. I say "foundational" as this script can be broken with certain user inputs. For the sake of time and practicality, I only implemented measures against the most common invalid inputs.
- **Custom data types** - coffee-shop or home-brewed coffee may be difficult to log using the existing CSV structure.
- **Difficulty backdating past drinks** - new entries automatically receive the current timestamp when created. The only way to backdate missed drinks is to create a new entry and then modify it to contain the correct time. Allowing the user to use either a custom time or the real system time during entry creation would resolve this problem.
- **Limited options for visualization** - I'm no data scientist, and I'm certain I've overlooked a great way to represent beverage data collected by CaffeineTracker. Users are unable to explore new visualizations as the application does not support custom chart creation from the CLI.
- **Local storage** - a single CSV stores all data. A real risk of data loss exists in the event of hardware failure, file corruption, device loss/theft, accidental CSV deletion, etc.

The following features would be nice to include in future iterations of the project. Implementation of image uploads seems especially interesting with the potential to dip into self-hosting and homelabbing.
- **Rating** - a rating and ranking system to track current preferences. Could be used to estimate general taste preferences.
- **Image upload** - Allow users to attach an image to a single entry. Such images could then be attached to a physical location using the image's GPS metadata.
- **Custom graphs** - Allow users to specify graph type, axis types, axis labels, etc.
- **GUI** - menu navigation would be cleaner and more professional. Buttons are always a plus.

## Updates
2026-11-30 - initial upload
2026-12-03 - adding TOC