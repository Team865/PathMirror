# PathMirror
A small utility application to quickly mirror paths and autos in PathPlanner

> [!IMPORTANT]
> **This program is currently using 2026's field dimensions!** For maintainer(s), please update this to use your current year's dimensions by editing the dimensions in [constants.py](constants.py) and re-building the executable. Note that the dimensions are measured in meters, but you can set them in inches by using the `inches_to_meters()` utility function

> [!WARNING]
> This program cannot mirror paths created with Choreo

> [!WARNING]
> This program has not been tested on non-Windows operating systems (i.e. Mac and Linux)

# INSTALLATION
You can install PathMirror as a [binary executable (Windows)](https://github.com/Team865/PathMirror/releases/latest/download/pathmirror.exe) in the GitHub releases or clone the repository and run `app.py`. You can also run `build.py` to build your own executable (note that this will use the PyInstaller package, so you will need to install that yourself or run `build.py` with some package manager like uv).

# RECOMMENDATIONS
## PathPlanner Folders
> [!NOTE]
> A "PathPlanner-defined folder" refers to a folder created through PathPlanner. **PathPlanner folders are not an actual directory on disc**, but rather metadata that PathPlanner uses to group paths and autos. This can be seen through how autos and paths are not actually listed under separate directories even if they are in different PathPlanner folders

Before you use this program, it is recommended to have your PathPlanner-defined folders (both paths and autos) set up like the following:
- A folder to store paths/autos of a certain side (i.e. "Left" and "Right"). These files can be mirrored by this program
- A folder to store unique paths/autos. This are files which cannot be mirrored

This project structure is convenient as this program searches for paths/autos in a specific folder, and will proceed to mirror them. This structure will allow you to group paths and autos so that only the ones you want to mirror will be mirrored.

For example, your PathPlanner project may be set up like the following:
![Project Folder Example](docs/images/folderNaming.jpg)
- The "Left" paths folder will store paths that run on the left side which can be mirrored. This naming convention also applies to the autos folder equivalent
- The "Right" folders are the same as the "Left" folders, just for the right side instead
- The "Unique" folders will store paths/autos which cannot be mirrored using this tool

> [!Tip]
> ## Adding the executable to PATH (Windows)
> It is recommended to add the executable file to your PATH environment variables. This will allow you call it by an alias instead of having to write out the path to the executable.

# REQUIRED NAMING SCHEME
When writing the name for paths, autos, and named waypoints which CAN be mirrored, **prepend the name with "Left" or "Right" if they can be mirrored**. This is how the program knows what to mirror. For example, in 2026, if you have a double swipe auto that runs on the left side, you can name it "Left Double Swipe."<br>
When the program mirrors this auto, it will generate an mirrored auto named "Right Double Swipe." If an path/auto isn't named this way, then the mirrored file will be named "\<Original Name\> Flipped" as a fallback (**NOT RECOMMENDED**). **If a named waypoint isn't named this way, the waypoint will NOT be mirrored.**

> [!IMPORTANT]
> Before you use this program, make sure that you have created all the necessary PathPlanner-defined folders beforehand. This program will not create them for you.

# USAGE AND OPTIONS
```
pathmirror [OPTIONS] DIRECTORY
```

## Options
```
-h, --help                                  Print this help message and exit
-b, --both INPUT_FOLDER OUTPUT_FOLDER       Shorthand to mirror paths first, then 
                                            autos. This will assume the paths and 
                                            autonomous routines use the same 
                                            folder names. See -p or -a for more 
                                            information
-p, --path INPUT_FOLDER OUTPUT_FOLDER       Mirror the paths within INPUT_FOLDER, 
                                            and output them to OUTPUT_FOLDER. The 
                                            folders refer to PathPlanner-defined 
                                            folders, NOT directories
-a, --auto INPUT_FOLDER OUTPUT_FOLDER       Mirror the autos within INPUT_FOLDER, 
                                            and output them to OUTPUT_FOLDER. The 
                                            folders refer to PathPlanner-defined 
                                            folders, NOT directories. This option 
                                            will NOT automatically mirror the 
                                            paths. If you want to mirror paths 
                                            before mirroring the autos, you must 
                                            explicitly call -p or use -b
```

# EXAMPLE USAGE
Let's say you have the following PathPlanner project:
```
RobotProject-2026
└───src/main/deploy/pathplanner
    ├───navgrid.json
    ├───settings.json
    │   
    ├───autos
    │   ├───Left Depot.auto
    │   ├───Left Double Swipe Deep.auto
    │   ├───Left Double Swipe Shallow.auto
    │   ├───Left Pinch Double Swipe.auto
    │   └───Left Preloads.auto
    │       
    └───paths
        ├───Left Depot.path
        ├───Left End Neutral Zone.path
        ├───Left Neutral - Depot Intake.path
        ├───Left Neutral First Swipe Return B.path
        ├───Left Neutral First Swipe Return.path
        ├───Left Second Pass Deep.path
        ├───Left Second Pass Shallow.path
        ├───Left Start - Neutral Intake Fast.path
        ├───Left Start - Neutral Intake.path
        └───Left Start Shoot Only.path
```
This project has the following PathPlanner folders:
![PathPlanner folders](docs/images/folderNaming.jpg)

All the paths and autos are currently located in their respective "Left" folder. This is with the **exception of the Depot paths and autos**, which are located in their respective "Unique" folder as those cannot be simply mirrored programatically.

The left-side paths and autos can now be mirrored to their right side equivalent by opening the terminal in the project directory and running the following command:
> [!NOTE]
> This example will work the assumption that the executable is named `pathmirror.exe` and can be found through the PATH environment variables

> [!NOTE]
> PathPlanner doesn't seem to Hot Reload itself (even when Hot Reload is enabled?), so you should re-open PathPlanner after running this program in order to see the newly generated paths and autos.

```
pathmirror -b Left Right
```

Alternatively, you can explicitly pass in the directory path to the program to avoid having to open the terminal in the project directory:
```
pathmirror -b Left Right path/to/RobotProject-2026
```
**OR**
```
pathmirror path/to/RobotProject-2026 -b Left Right
```

This will cause the program to generate a mirrored copy for every single path in the "Left" paths folder, and output them into the "Right" paths folder (the PathPlanner-defined one). Then, the program will generate a mirrored copy for every single auto in the "Left" autos folder, and output them into the "Right" autos folder.

After the program runs, the project will now look like this:
```
RobotProject-2026
└───src/main/deploy/pathplanner
    ├───navgrid.json
    ├───settings.json
    │   
    ├───autos
    │   ├───Left Depot.auto
    │   ├───Left Double Swipe Deep.auto
    │   ├───Left Double Swipe Shallow.auto
    │   ├───Left Pinch Double Swipe.auto
    │   ├───Left Preloads.auto
    │   ├───Right Double Swipe Deep.auto
    │   ├───Right Double Swipe Shallow.auto
    │   ├───Right Pinch Double Swipe.auto
    │   └───Right Preloads.auto
    │       
    └───paths
        ├───Left Depot.path
        ├───Left End Neutral Zone.path
        ├───Left Neutral - Depot Intake.path
        ├───Left Neutral First Swipe Return B.path
        ├───Left Neutral First Swipe Return.path
        ├───Left Second Pass Deep.path
        ├───Left Second Pass Shallow.path
        ├───Left Start - Neutral Intake Fast.path
        ├───Left Start - Neutral Intake.path
        ├───Left Start Shoot Only.path
        ├───Right Depot.path
        ├───Right End Neutral Zone.path
        ├───Right Neutral - Depot Intake.path
        ├───Right Neutral First Swipe Return B.path
        ├───Right Neutral First Swipe Return.path
        ├───Right Second Pass Deep.path
        ├───Right Second Pass Shallow.path
        ├───Right Start - Neutral Intake Fast.path
        ├───Right Start - Neutral Intake.path
        └───Right Start Shoot Only.path
```
Notice how the Depot paths and autos were not mirrored as they were in their respective "Unique" folder.