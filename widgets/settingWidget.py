import PySide6.QtWidgets as QtWidgets
import PySide6.QtCore as QtCore
import os

from widgets.widgetModules.tabWidget import TabWidget
from widgets.widgetModules.intLineEdit import IntLineEdit
from widgets.projectFoldersWIdget import ProjectFoldersWidget

# ============================================================
# Setting Widget
class SettingWidget(QtWidgets.QWidget):

    WINDOW_TITLE = "Setting"
    WINDOW_WIDTH = 400
    Data = {} # can pass by value

    def __init__(self, parent=None):
        super(SettingWidget, self).__init__(parent)

        self.setWindowTitle(self.WINDOW_TITLE)
        self.setMinimumWidth(self.WINDOW_WIDTH)
        self.setWindowFlags(QtCore.Qt.Window)

        self.createWidgets()
        self.createLayout()
        self.createConnections()

    def createWidgets(self):
        # main data widgets
        self.defaultPathBox = QtWidgets.QLineEdit()
        self.defaultPathBox.setPlaceholderText("Default Path")
        self.defaultPathSearchButton = QtWidgets.QPushButton("...")
        self.defaultPathSearchButton.setFixedSize(30, 30)

        # self.defaultWidthBox = IntLineEdit()
        # self.defaultWidthBox.setPlaceholderText("Default Width")
        # self.defaultHeightBox = IntLineEdit()
        # self.defaultHeightBox.setPlaceholderText("Default Height")
        self.isUseDefaultWidgetSetting = QtWidgets.QCheckBox("Use Default Widget Setting")
        self.isUseDefaultPosition = QtWidgets.QCheckBox("Use Default Widget Position")
        self.isDarkMode = QtWidgets.QCheckBox("Dark Mode")

        # project list
        self.projectList = QtWidgets.QListWidget()
        self.projectNameBox = QtWidgets.QLineEdit()
        self.projectNameBox.setPlaceholderText("Project Name")
        self.projectPathBox = QtWidgets.QLineEdit()
        self.projectPathBox.setPlaceholderText("Project Path")
        self.projectPathSearchButton = QtWidgets.QPushButton("...")
        self.projectPathSearchButton.setFixedSize(30, 30)
        self.addProjectButton = QtWidgets.QPushButton("Add")
        self.addProjectButton.setFixedSize(50, 30)
        self.editProjectInfoButton = QtWidgets.QPushButton("Edit")
        self.editProjectInfoButton.setFixedSize(50, 30)
        self.removeProjectButton = QtWidgets.QPushButton("Remove")
        self.removeProjectButton.setFixedSize(50, 30)

        # project template
        self.folderListWidget = ProjectFoldersWidget()
        
        # sub folder catergory
        self.catergoryFolderWidget = ProjectFoldersWidget()
        self.catergoryFolderWidget.newFolderBox.setPlaceholderText("New Category")

        # external apps
        self.externalAppPathBox = QtWidgets.QLineEdit()
        self.externalAppPathBox.setPlaceholderText("Path")
        self.externalAppPathSearchButton = QtWidgets.QPushButton("...")
        self.externalAppPathSearchButton.setFixedSize(30, 30)
        self.addExternalAppButton = QtWidgets.QPushButton("Add")
        self.addExternalAppButton.setFixedSize(50, 30)
        self.editExternalAppButton = QtWidgets.QPushButton("Edit")
        self.editExternalAppButton.setFixedSize(50, 30)
        self.removeExternalAppButton = QtWidgets.QPushButton("Remove")
        self.removeExternalAppButton.setFixedSize(50, 30)
        self.externalAppList = QtWidgets.QListWidget()

        self.saveButton = QtWidgets.QPushButton("Save")
        self.saveButton.setFixedSize(100, 30)

        self.cancelButton = QtWidgets.QPushButton("Cancel")
        self.cancelButton.setFixedSize(100, 30)

    def createLayout(self):
        layout = QtWidgets.QVBoxLayout(self)
        layout.setSpacing(5)
        layout.setContentsMargins(5, 5, 5, 5)

        tabWidget = TabWidget()

        # default path layout
        defaultPathLayout = QtWidgets.QHBoxLayout()
        defaultPathLayout.addWidget(self.defaultPathBox)
        defaultPathLayout.addWidget(self.defaultPathSearchButton)
        # main data layout
        mainDataWidget = QtWidgets.QWidget()
        mainDataLayout = QtWidgets.QFormLayout(mainDataWidget)
        mainDataLayout.addRow("Default Path", defaultPathLayout)
        mainDataLayout.addRow(self.isUseDefaultWidgetSetting)
        mainDataLayout.addRow(self.isUseDefaultPosition)
        mainDataLayout.addRow(self.isDarkMode)

        # project list layout
        projectListWidget = QtWidgets.QWidget()
        projectListLayout = QtWidgets.QVBoxLayout(projectListWidget)
        projectListLayout.setSpacing(5)
        projectListLayout.setContentsMargins(5, 5, 5, 5)
        # project info layout
        projectPathLayout = QtWidgets.QHBoxLayout()
        projectPathLayout.addWidget(self.projectPathBox)
        projectPathLayout.addWidget(self.projectPathSearchButton)
        projectInfoLayout = QtWidgets.QFormLayout()
        projectInfoLayout.addRow("Project Name", self.projectNameBox)
        projectInfoLayout.addRow("Project Path", projectPathLayout)
        # project buttons layout
        projectButtonsLayout = QtWidgets.QHBoxLayout()
        projectButtonsLayout.addWidget(self.addProjectButton)
        projectButtonsLayout.addWidget(self.editProjectInfoButton)
        projectButtonsLayout.addWidget(self.removeProjectButton)
        # add into project list layout
        projectListLayout.addWidget(QtWidgets.QLabel("Project List"))
        projectListLayout.addWidget(self.projectList)
        projectListLayout.addLayout(projectInfoLayout)
        projectListLayout.addLayout(projectButtonsLayout)

        # external apps layout
        externalAppWidget = QtWidgets.QWidget()
        externalAppLayout = QtWidgets.QVBoxLayout(externalAppWidget)
        externalAppLayout.setSpacing(5)
        externalAppLayout.setContentsMargins(5, 5, 5, 5)
        # external app info layout
        externalAppPathLayout = QtWidgets.QHBoxLayout()
        externalAppPathLayout.addWidget(self.externalAppPathBox)
        externalAppPathLayout.addWidget(self.externalAppPathSearchButton)
        externalAppInfoLayout = QtWidgets.QFormLayout()
        externalAppInfoLayout.addRow("Path", externalAppPathLayout)
        # external app buttons layout
        externalAppButtonsLayout = QtWidgets.QHBoxLayout()
        externalAppButtonsLayout.addWidget(self.addExternalAppButton)
        externalAppButtonsLayout.addWidget(self.editExternalAppButton)
        externalAppButtonsLayout.addWidget(self.removeExternalAppButton)
        # add into external apps layout
        externalAppLayout.addWidget(QtWidgets.QLabel("External Apps"))
        externalAppLayout.addWidget(self.externalAppList)
        externalAppLayout.addLayout(externalAppInfoLayout)
        externalAppLayout.addLayout(externalAppButtonsLayout)

        # add into tab widget
        tabWidget.addTab("Main", mainDataWidget)
        tabWidget.addTab("Project List", projectListWidget)
        tabWidget.addTab("Project Template", self.folderListWidget)
        tabWidget.addTab("Catergory Folder", self.catergoryFolderWidget)
        tabWidget.addTab("External Apps", externalAppWidget)

        # buttons layout
        buttonLayout = QtWidgets.QHBoxLayout()
        buttonLayout.addWidget(self.saveButton)
        buttonLayout.addWidget(self.cancelButton)

        layout.addWidget(tabWidget)
        layout.addLayout(buttonLayout)

    def createConnections(self):
        self.defaultPathBox.returnPressed.connect(self.set_default_path)
        self.defaultPathBox.textChanged.connect(self.set_default_path)
        self.defaultPathSearchButton.clicked.connect(self.searchDefaultPath)
        self.externalAppPathSearchButton.clicked.connect(self.searchExternalAppPath)
        self.isUseDefaultWidgetSetting.clicked.connect(self.toggle_use_default_size)
        self.isUseDefaultPosition.clicked.connect(self.toogle_use_default_position)
        self.isDarkMode.clicked.connect(self.toggle_dark_mode)

        # project list
        self.projectPathSearchButton.clicked.connect(self.search_project_path)
        self.projectList.itemClicked.connect(self.select_project_list)
        self.projectList.currentItemChanged.connect(self.select_project_list)
        self.addProjectButton.clicked.connect(self.add_project)
        self.editProjectInfoButton.clicked.connect(self.edit_project)
        self.removeProjectButton.clicked.connect(self.remove_project)

        # project's folder
        self.folderListWidget.newFolderButton.clicked.connect(self.add_folder)
        self.folderListWidget.removeFolderButton.clicked.connect(self.remove_folder)
        self.folderListWidget.newSubFolderButton.clicked.connect(self.add_sub_folder)
        self.folderListWidget.removeSubFolderButton.clicked.connect(self.remove_sub_folder)

        # catergor folder
        self.catergoryFolderWidget.newFolderButton.clicked.connect(self.add_catergory_folder)
        self.catergoryFolderWidget.removeFolderButton.clicked.connect(self.remove_catergory_folder)
        self.catergoryFolderWidget.newSubFolderButton.clicked.connect(self.add_catergory_sub_folder)
        self.catergoryFolderWidget.removeSubFolderButton.clicked.connect(self.remove_catergory_sub_folder)

        # external apps
        self.externalAppList.itemClicked.connect(self.select_current_external_app)
        self.externalAppList.currentItemChanged.connect(self.select_current_external_app)
        self.addExternalAppButton.clicked.connect(self.add_external_app)
        self.editExternalAppButton.clicked.connect(self.edit_external_app)
        self.removeExternalAppButton.clicked.connect(self.remove_external_app)

        self.saveButton.clicked.connect(self.save)
        self.cancelButton.clicked.connect(self.cancel)

    def refresh(self):
        self.defaultPathBox.setText(self.Data["defaultPath"])
        # self.defaultWidthBox.setText(str(self.Data["defaultWidth"]))
        # self.defaultHeightBox.setText(str(self.Data["defaultHeight"]))
        self.isUseDefaultWidgetSetting.setChecked(self.Data["useDefaultWidgetSetting"])
        self.isUseDefaultPosition.setChecked(self.Data["useDefaultPosition"])
        self.isDarkMode.setChecked(self.Data["darkMode"])
        self.folderListWidget.update_folder_list(self.Data["projectTemplate"])
        self.catergoryFolderWidget.update_folder_list(self.Data["projectTemplate"], key="CategorySubFolders")
        self.refresh_external_app_list()
        self.refresh_project_list()

    # default path
    def set_default_path(self):
        """
        Set default path for project
        """
        self.Data["defaultPath"] = self.defaultPathBox.text()

    def searchDefaultPath(self):
        dialog = QtWidgets.QFileDialog(self)
        dialog.setDirectory(self.defaultPathBox.text())
        newPath = dialog.getExistingDirectory()
        if newPath:
            self.defaultPathBox.setText(newPath)
            self.Data["defaultPath"] = newPath
    
    # projectFoldersWidget
    def add_folder(self):
        """
        Add new folder into folder list
        """
        folder = self.folderListWidget.add_folder()
        if folder:
            self.Data["projectTemplate"]["folders"][folder] = []
    
    def add_sub_folder(self):
        """
        Add new sub folder into sub folder list
        """
        data = self.folderListWidget.add_sub_folder()
        if data:
            self.Data["projectTemplate"]["folders"][data[0]] = data[1]

    def remove_folder(self):
        """
        Remove selected folder from folder list
        """
        folder = self.folderListWidget.remove_folder()
        if folder:
            self.Data["projectTemplate"]["folders"].pop(folder)
    
    def remove_sub_folder(self):
        """
        Remove selected sub folder from sub folder list
        """
        data = self.folderListWidget.remove_sub_folder()
        if data:
            self.Data["projectTemplate"]["folders"][data[0]] = data[1]
    
    # project list
    def search_project_path(self):
        dialog = QtWidgets.QFileDialog(self)
        dialog.setDirectory(self.Data["defaultPath"])
        newPath = dialog.getExistingDirectory()
        if newPath:
            self.projectPathBox.setText(newPath)

    def add_project(self):
        name = self.projectNameBox.text()
        path = self.projectPathBox.text()
        if os.path.exists(path):
            self.Data["projects"].append([name, path])
            self.refresh_project_list()
            messageBox = QtWidgets.QMessageBox(self)
            messageBox.warning(self, "Add Project", f"\"{name}\" Added!")
    
    def edit_project(self):
        currentItem = self.projectList.currentItem()
        index = self.projectList.currentRow()
        if currentItem:
            name = self.projectNameBox.text()
            path = self.projectPathBox.text()
            self.Data["projects"][index] = [name, path]
            self.refresh_project_list()
            messageBox = QtWidgets.QMessageBox(self)
            messageBox.warning(self, "Edit Project", f"\"{name}\" hase been Edited!")
    
    def remove_project(self):
        currentItem = self.projectList.currentItem()
        if currentItem:
            messageBox = QtWidgets.QMessageBox(self)
            messageBox.setWindowTitle("Remove Project")
            messageBox.setText("Are you sure to remove this project?")
            messageBox.setStandardButtons(QtWidgets.QMessageBox.Yes | QtWidgets.QMessageBox.No)
            messageBox.setDefaultButton(QtWidgets.QMessageBox.Yes)
            reply = messageBox.exec()
            if reply == QtWidgets.QMessageBox.Yes:
                index = self.projectList.currentRow()
                self.Data["projects"].pop(index)
                self.refresh_project_list()
    
    def select_project_list(self):
        currentItem = self.projectList.currentItem()
        if currentItem:
            name = currentItem.text()
            path = currentItem.data(QtCore.Qt.UserRole)
            self.projectNameBox.setText(name)
            self.projectPathBox.setText(path)
    
    def refresh_project_list(self):
        self.projectList.clear()
        for name, path in self.Data["projects"]:
            item = QtWidgets.QListWidgetItem(name)
            item.setData(QtCore.Qt.UserRole, path)
            self.projectList.addItem(item)

    # catergory folder
    def add_catergory_folder(self):
        folder = self.catergoryFolderWidget.add_folder()
        if folder:
            self.Data["projectTemplate"]["CategorySubFolders"][folder] = []
    
    def add_catergory_sub_folder(self):
        data = self.catergoryFolderWidget.add_sub_folder()
        if data:
            self.Data["projectTemplate"]["CategorySubFolders"][data[0]] = data[1]
    
    def remove_catergory_folder(self):
        folder = self.catergoryFolderWidget.remove_folder()
        if folder:
            self.Data["projectTemplate"]["CategorySubFolders"].pop(folder)
    
    def remove_catergory_sub_folder(self):
        data = self.catergoryFolderWidget.remove_sub_folder()
        if data:
            self.Data["projectTemplate"]["CategorySubFolders"][data[0]] = data[1]
    
    # external apps
    def searchExternalAppPath(self):
        dialog = QtWidgets.QFileDialog(self)
        dialog.setDirectory('C:/Program Files')
        newPath = dialog.getOpenFileName(self, "Select File")
        if newPath:
            self.externalAppPathBox.setText(newPath[0])
    
    def select_current_external_app(self):
        currentItem = self.externalAppList.currentItem()
        if currentItem:
            path = currentItem.text()
            icon = currentItem.data(QtCore.Qt.UserRole)
            self.externalAppPathBox.setText(path)
            self.externalAppIconBox.setText(icon)
    
    def add_external_app(self):
        path = self.externalAppPathBox.text()
        if os.path.exists(path):
            self.Data["externalApps"].append(path)
            self.refresh_external_app_list()
            messageBox = QtWidgets.QMessageBox(self)
            messageBox.warning(self, "Add External App", "App Added!")
    
    def edit_external_app(self):
        currentItem = self.externalAppList.currentItem()
        index = self.externalAppList.currentRow()
        if currentItem:
            path = self.externalAppPathBox.text()
            self.Data["externalApps"][index] = path
            self.refresh_external_app_list()
            messageBox = QtWidgets.QMessageBox(self)
            messageBox.warning(self, "Edit External App", "Edited!")
    
    def remove_external_app(self):
        currentItem = self.externalAppList.currentItem()
        if currentItem:
            messageBox = QtWidgets.QMessageBox(self)
            messageBox.setWindowTitle("Remove External App")
            messageBox.setText("Are you sure to remove this app?")
            messageBox.setStandardButtons(QtWidgets.QMessageBox.Yes | QtWidgets.QMessageBox.No)
            messageBox.setDefaultButton(QtWidgets.QMessageBox.Yes)
            reply = messageBox.exec()
            if reply == QtWidgets.QMessageBox.Yes:
                index = self.externalAppList.currentRow()
                self.Data["externalApps"].pop(index)
                self.refresh_external_app_list()

    def refresh_external_app_list(self):
        self.externalAppList.clear()
        externalApps = self.Data["externalApps"]
        for path in externalApps:
            self.externalAppList.addItem(path)

    def toggle_dark_mode(self):
        isDarkMode = self.isDarkMode.isChecked()
        self.Data["darkMode"] = isDarkMode

    def toggle_use_default_size(self):
        isUseDefaultWidgetSetting = self.isUseDefaultWidgetSetting.isChecked()
        self.Data["useDefaultWidgetSetting"] = isUseDefaultWidgetSetting
    
    def toogle_use_default_position(self):
        isUseDefaultPosition = self.isUseDefaultPosition.isChecked()
        self.Data["useDefaultPosition"] = isUseDefaultPosition

    def save(self):
        messageBox = QtWidgets.QMessageBox(self)
        messageBox.warning(self, "Save Setting", "Saved!")
        self.close()

    def cancel(self):
        self.close()

# ============================================================