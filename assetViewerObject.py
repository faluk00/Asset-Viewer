import os
import json
import subprocess

from datetime import date

# ============================================================
# User Config
class UserConfig:
    userName = os.getlogin()
    documentsPath = f"C:/Users/{userName}/Documents"
    configPath = f"C:/Users/{userName}/Documents/assetViewerConfig.json"

class DefaultProjectTemplate:
    projectTemplate = {
        "folders": {
            "Assets": [
                "Buildings",
                "Characters",
                "Props",
                "Sets",
                "Vehicles",
                "Weapons"
            ],
            "Deliver": [],
            "Documents": [],
            "Images": [
                "SourceImages",
                "ReferenceImages",
                "Thumbnail"
            ],
            "Movies": [],
            "Originals_Materials": [],
            "Scenes": [],
            "Sounds": [],
            "Temp": []
        },
        "CategorySubFolders": {
            "Assets": [
                "Model",
                "Rig",
                "Texture",
                "Animation",
                "LookDev",
                "Export"
            ],
            "Scenes": []
        }
    }

# ============================================================

class AssetViewerObject(object):

    ConfigPath =  UserConfig()
    # get the path of the asset viewer
    Data = {}
    PreviousPath = []
    SelectedPath = ""
    CurrentPath = ""
    CurrentProject = ""

    def create_config(self):
        """
        Create the config file
        """
        with open(self.ConfigPath.configPath, "w") as file:
            data = {
                "defaultPath": self.ConfigPath.documentsPath,
                "bookmark": [],
                "projects":[],
                "defaultWidth": 800,
                "defaultHeight": 600,
                "useDefaultWidgetSetting": True,
                "useDefaultPosition": True,
                "projectTemplate": DefaultProjectTemplate.projectTemplate,
                "externalApps": [
                    "C:/Program Files/Autodesk/Maya2022/bin/maya.exe",
                    "C:/Program Files/Blender Foundation/Blender 4.3/blender.exe"
                ],
                "widgetRecentData":{
                    "geometry":[0, 0, 800, 600],
                    "splitterSizes":[200, 600],
                    "listView":False
                },
                "darkMode": False
            }
            json.dump(data, file, indent=4)
    
    def load_config(self):
        """
        Load the config file
        """
        if not os.path.exists(self.ConfigPath.configPath):
            self.create_config()

        with open(self.ConfigPath.configPath, "r") as file:
            self.Data = json.load(file)
            self.CurrentPath = self.Data["defaultPath"]
    
    def save_config(self):
        """
        Save the config file
        """
        with open(self.ConfigPath.configPath, "w") as file:
            json.dump(self.Data, file, indent=4)
    
    # create functions
    def create_project(self, project_name, path = None, template = None):
        """
        Create a new project
        """
        if path is None:
            path = self.Data["defaultPath"]
        # get template
        if template is None:
            template = self.Data["projectTemplate"]
        # create project folder
        project_path = os.path.join(path, project_name)
        if not os.path.exists(project_path):
            os.makedirs(project_path)
        
        # set current path
        self.CurrentPath = project_path
        self.CurrentProject = project_path
        
        # create subfolders
        for key, value in template["folders"].items():
            
            catergory_path = os.path.join(project_path, key)
            if not os.path.exists(catergory_path):
                os.makedirs(catergory_path)
            
            if value:
                for subfolder in value:
                    path = os.path.join(project_path, key, subfolder)
                    if not os.path.exists(path):
                        os.makedirs(path)
        
        # add project to the list
        self.Data["projects"].append([project_name, project_path])
        self.save_config()
    
    def create_category_sub_folders(
            self,
            sceneName,
            path,
            category
        ):
        """
        Create subfolders for the category
        """
        folders = self.Data["projectTemplate"]["CategorySubFolders"][category]
        for folder in folders:
            output_path = os.path.join(path, sceneName, folder, "progress")
            if not os.path.exists(output_path):
                os.makedirs(output_path)
    
    def create_current_date_folder(self, path):
        """
        Create a folder with the current date
        """
        today = date.today()
        today = today.strftime("%Y-%m-%d")
        if os.path.isfile(path):
            path, filename = os.path.split(path)
        path = os.path.join(path, today)
        if not os.path.exists(path):
            os.makedirs(path)
    
    def create_version_folder(self, path):
        """
        Create a version folder
        """
        current_version = 1
        version_folder = os.path.join(path, f"v{current_version:02}")
        while os.path.exists(version_folder):
            current_version += 1
            version_folder = os.path.join(path, f"v{current_version:02}")
        os.makedirs(version_folder)

    def create_folder(self, path, folder_name):
        """
        Create a new folder
        """
        if not os.path.isdir(path):
            print("Invalid input path")
            return
        
        new_folder = os.path.join(path, folder_name)
        if not os.path.exists(new_folder):
            print(f"Making {new_folder}")
            os.makedirs(new_folder)
    
    # update functions
    def update_default_path(self, path):
        """
        Update the default path
        """
        self.Data["defaultPath"] = path
    
    def update_bookmark(self, bookmark):
        """
        Update the bookmark
        """
        self.Data["bookmark"] = bookmark
    
    def update_external_apps(self, apps):
        """
        Update the external apps
        """
        self.Data["externalApps"] = apps
    
    def update_default_size(self, width, height):
        """
        Update the default size
        """
        self.Data["defaultWidth"] = width
        self.Data["defaultHeight"] = height

    def update_useDefaultSize(self, value):
        """
        Update the use default size
        """
        self.Data["useDefaultSize"] = value
    
    def update_project_template(self, template):
        """
        Update the project template
        """
        self.Data["projectTemplate"] = template
    
    def update_current_path(self, path):
        """
        Update the current path
        """
        self.PreviousPath.append(self.CurrentPath)
        self.CurrentPath = path
    
    def update_current_project(self, index):
        """
        Update the current project
        """
        self.CurrentProject = self.Data["projects"][index][1]
        self.update_current_path(self.CurrentProject)

    def updateRecentWidgetData(self, data):
        """
        Update the recent widget data
        """
        self.Data["widgetRecentData"] = data
    
    # get functions
    def get_default_path(self):
        """
        Get the default path
        """
        return self.Data["defaultPath"]
    
    def get_list_of_projects(self):
        """
        Get the list of projects
        """
        return os.listdir(self.Data["defaultPath"])

    def get_bookmarks(self):
        """
        Get the bookmark
        """
        return self.Data["bookmark"]
    
    def get_projects(self):
        """
        Get the projects
        """
        return self.Data["projects"]
    
    def get_default_size(self):
        """
        Get default size
        """
        return self.Data["defaultWidth"], self.Data["defaultHeight"]
    
    def get_current_path(self):
        """
        Get the current path
        """
        return self.CurrentPath
    
    def get_selected_path(self):
        """
        Get the selected path
        """
        return self.SelectedPath
    
    def get_current_project(self):
        """
        Get the current project
        """
        return self.CurrentProject
    
    def get_external_apps(self):
        """
        Get the external apps
        """
        return self.Data["externalApps"]
    
    # external app functions
    def add_external_app(self, programPath):
        """
        Add an external app
        """
        self.Data["externalApps"].append(programPath)
    
    def remove_external_app(self, index):
        """
        Remove an external app
        """
        self.Data["externalApps"].pop(index)

    # bookmark functions
    def add_bookmark(self, name, path):
        """
        Add a bookmark
        """
        if [name, path] not in self.Data["bookmark"]:
            self.Data["bookmark"].append([name, path])
    
    def select_bookmark(self, index):
        """
        Select a bookmark
        """
        self.update_current_path(self.Data["bookmark"][index][1])
    
    def remove_bookmark(self, index):
        """
        Remove a bookmark
        """
        self.Data["bookmark"].pop(index)
    
    def update_bookmark_item(self, index, name, path):
        """
        Edit a bookmark
        """
        self.Data["bookmark"][index] = [name, path]

    # open functions
    def open_in_explorer(self, path):
        """
        Open the path in explorer
        """
        path = path.replace("/", "\\")
        subprocess.Popen(f'explorer {path}')
    
    def open_file(self, path):
        """
        Open the file
        """
        os.startfile(path)
    
    def search_item(self, search_term):
        """
        Search for the item from the current path
        """
        results = []
        for root, dirs, files in os.walk(self.CurrentPath):
            for name in files:
                if search_term.lower() in name.lower():
                    results.append(os.path.join(root, name))
            for name in dirs:
                if search_term.lower() in name.lower():
                    results.append(os.path.join(root, name))
        return results
    
    def back_to_previous_path(self):
        """
        Back to the previous path
        """
        if self.PreviousPath:
            self.CurrentPath = self.PreviousPath.pop()

# ============================================================