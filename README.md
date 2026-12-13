Scouting app for the 2026/2027 FRC season.
- Made in Pygame
- Android and iOS support
- Dropdowns and checkboxes for easy use on small screens

# HOW TO RUN
Extract the folder for the latest release, then double-click `desktop.exe` (the one with the Mayhem gear logo).
That's it!

# USAGE
The app is meant to be used while scouting a 2026 FIRST Robotics Competition competition.
## MATCH SETUP (Main menu)
![The main menu](assets/readme/main-menu.png)

The lime green buttons are dropdowns, click them to open and select a value.
The value for each pre-match value is displayed in the darker green rectangles at the top of the screen, as shown here.
![Value displays](assets/readme/display-buttons.png)

The "Match Chunk" and "Team Chunk" dropdowns are solely for picking a set, or "chunk", of teams and matches so they all fit on the screen.
For example, selecting 4 in the Match Chunk dropdown lets you pick from matches 31-40, as shown below:
![Example usage of "chunks"](assets/readme/chunk-example.png)

## AUTO PERIOD
![The auto menu](assets/readme/auto-menu.png)

Use the buttons labeled `+1` and `-1` to count Fuel scored and cycles of intaking Fuel to the center.
![Plus and minus buttons](assets/readme/fuel-counter.png)

The white square next to the text saying `Climber?` is a check box.
Click it if the robot climbed in auto, as well as selecting the level it climbed to.
![The climber checkbox](assets/readme/climb-checked.png)

Make sure to select the Alliance that won the auto period (scored the most points), as this will be important in the tele-op section.
![Winning Alliance dropdown](assets/readme/winning-alliance.png)

## TELEOP PERIOD
The `+1` and `-1` buttons work the same as the Auto menu.

Click the defense checkbox to bring up a menu where you can choose what type of defense the robot has done.
![Defense checkbox](assets/readme/defense-checkbox.png)
![A list of options](assets/raedme/defense-options.png)

The timer in the top-right corner counts down the time until the period ends.
![A timer](assets/readme/tele-timer1.png)

It also shows the alliance who's Hub is currently active.
![The same timer, colored blue](assets/readme/tele-timer2.png)

You can select the qualities of the robot you are scouting.
![Dropdowns showing vaious robot qualities](assets/readme/robot-type.png)

## ENDGAME PERIOD
The endgame menu has a notes box at the bottom to input data that was not covered in any other dropdown.
![Notes box](assets/readme/notes.png)

It also has ratings to tell how good the team is in general.
![Ratings dropdowns](assets/readme/ratings.png)

Scouting data is saved in C:\Users\<yourname>\FRC_Scouting_Output on Windows, ~/FRC_Scouting_Output on Linux, and /storage/emulated/0/Documents/FRC_Scouting_Output on Android.
# BUILD INSTRUCTIONS
## WINDOWS
1. Install Git from https://git-scm.com
2. Clone repo
```
git clone https://github.com/frc8724/2027-Scouting
```
3. Install Python from https://python.org (tested on 3.10.11 and newer)
4. Install dependencies with pip
```
pip install pygame-ce
pip install pyinstaller
```
5. Navigate to where you cloned the repo
6. Build with PyInstaller
```
pyinstaller desktop.py --noconsole -F --icon "assets/logo.ico"
```
7. Copy `/assets` into the `/dist` folder
8. Double-click `desktop.exe` to run!
## ANDROID
### Option 1: Build it yourself
1. Follow the [Buildozer setup instructions](https://buildozer.readthedocs.io/en/stable/installation/)
2. Install Python dependencies
```
pip install pygame
```
3. Rename GUI file to main.py
```
mv phonePortrait.py main.py
```
Or if compiling for an Android tablet:
```
mv ipad.py main.py
```
4. Run Buildozer
```
buildozer android debug
```
### Option 2: Get a pre-built APK
The APK for the latest commit can always be downloaded from [the Actions tab](https://github.com/frc8724/2027-Scouting/actions)
# KNOWN ISSUES
- App crashes on WSL, may be due to the Ubuntu version on my testing device, or the limitations of WSL itself. I do not have Linux to test on, so the app may run on Linux.