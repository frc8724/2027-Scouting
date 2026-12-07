import csv
from pathlib import Path
import os
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, PatternFill

gathered = [["Match Number", "Team Number", "Starting Position", "Scouter Name", "Shooter Type", "Intake Type", "Teleop Swipes", "Teleop Fuel", "Auto Swipes", "Auto Fuel", "Auto Winner", "Robot Position", "Tower Level", "Defense Rating", "Shooter Rating", "Intake Rating", "Driver Rating", "Endgame Tower Level", "Outpost Gather?", "Depot Gather?", "AZ Gather?", "NZ Gather", "Defense?", "Climber?", "Hit Defense?", "Block Defense?", "AZ Defense?", "NZ Defense?", "Extra Notes"]]
increment = 0

writeDir = Path(__file__).resolve().parent
writePath = writeDir / "scoutingData.xlsx"

def isItANumber(val):
    for item in row:
        for convert in (int, float):
            try:
                return convert(val)
            except ValueError:
                continue
            except Exception as e:
                print(f'Parse Error: {e}')
        return val

#get the data from all the csv files in the directory
for file in writeDir.glob("*.csv"):
    increment += 1
    print(f"Gathering data from {file}... (file number {increment})")
    try:
        with open(file, "r") as f:
            gathered.extend(list(csv.reader(f)))
    except Exception as e:
        print(f"Error reading {file}: {e}, skipping...")

#create a new workbook and add the gathered data to it
wb = Workbook()
sheet = wb.active
sheet.title = "Scouting Data"

for row in gathered:
    fixedRow = [isItANumber(item) for item in row]
    sheet.append(fixedRow)

#styling
sheetFont = Font(name="Nunito", bold=True, size=12, color="000000")
colorGreen = PatternFill(start_color="00FF00", end_color="00FF00", fill_type="solid")
colorRed = PatternFill(start_color="FF0000", end_color="FF0000", fill_type="solid")
colorOrange = PatternFill(start_color="FFA500", end_color="FFA500", fill_type="solid")
colorYellow = PatternFill(start_color="FFFF00", end_color="FFFF00", fill_type="solid")
colorBlue = PatternFill(start_color="0000FF", end_color="0000FF", fill_type="solid")

for cell in sheet[1]:
    cell.font = sheetFont

# dynamic style
print("Applying style...")
for row in sheet.iter_rows(min_row=2, max_row=sheet.max_row, min_col=1, max_col=sheet.max_column):
    for cell in row:
        # pretty colors
        # dynamic styling based on the value of the cell
        if type(cell.value) == str:
            val = cell.value.strip().lower()
        else:
            val = cell.value
        if cell.column == 7:  # Teleop Swipes
            if val <= 1:
                cell.fill = colorRed
            elif val >= 2 and val <= 3:
                cell.fill = colorOrange
            elif val >= 4 and val <= 5:
                cell.fill = colorYellow
            else:
                cell.fill = colorGreen
        elif cell.column == 8:  # Teleop Fuel
            if val <= 30:
                cell.fill = colorRed
            elif val >= 31 and val <= 50:
                cell.fill = colorOrange
            elif val >= 51 and val <= 70:
                cell.fill = colorYellow
            else:
                cell.fill = colorGreen
        elif cell.column == 9:  # Auto Swipes
            if val == 0:
                cell.fill = colorRed
            elif val == 1:
                cell.fill = colorOrange
            elif val == 2:
                cell.fill = colorYellow
            else:
                cell.fill = colorGreen
        elif cell.column == 10:  # Auto Fuel
            if val <= 10:
                cell.fill = colorRed
            elif val >= 11 and val <= 20:
                cell.fill = colorOrange
            elif val >= 21 and val <= 30:
                cell.fill = colorYellow
            else:
                cell.fill = colorGreen
        elif cell.column == 11:  # Auto Winner
            if val == "blue":
               cell.fill = colorBlue
            elif val == "red":
                cell.fill = colorRed
            elif val == "tie":
                cell.fill = colorYellow
        elif cell.column >= 14 and cell.column <= 17:  # Ratings
            if val == 1:
                cell.fill = colorRed
            elif val == 2:
                cell.fill = colorOrange
            elif val == 3:
                cell.fill = colorYellow
            else:
                cell.fill = colorGreen
        elif cell.column >= 18 and cell.column <= 28:  # checkboxes
            if val == "true":
                cell.fill = colorGreen
            elif val == "false":
                cell.fill = colorRed
# save
print(f"Saving to {writePath}...")
wb.save(writePath)