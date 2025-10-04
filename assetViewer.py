import PySide6.QtWidgets as QtWidgets
import PySide6.QtCore as QtCore
import PySide6.QtGui as QtGui
import sys
import os

from assetViewerWidget import AssetViewerWidget
from assetViewerObject import AssetViewerObject

# ============================================================
# Asset Viewer
class AssetViewer(AssetViewerWidget, AssetViewerObject):

    appsActionList = []

    def __init__(self):
        self.load_config()
        super(AssetViewer, self).__init__()

        self.set_widget_geometry()
        self.refresh(False)
        self.update_flow_layout(self.CurrentPath)
        self.itemListWidget.refresh_items(self.CurrentPath)
    
    def createToolBar(self):
        super(AssetViewer, self).createToolBar()
        self.refreshExternalAppToolBar()

    def createWidgets(self):
        super(AssetViewer, self).createWidgets()

        # load data from config file
        self.rootPathBox.setText(self.get_default_path())

    def createConnections(self):
        super(AssetViewer, self).createConnections()
        self.bookmarkList.itemClicked.connect(self.select_bookmark)
        self.bookmarkList.currentItemChanged.connect(self.select_bookmark)
        self.projectList.itemClicked.connect(self.select_project)
        self.backButton.clicked.connect(self.back_to_previous_path)

        self.addBookmarkWidget.addBookmarkButton.clicked.connect(self.add_new_bookmark)
        self.editBookmarkWidget.updateBookmarkButton.clicked.connect(self.update_bookmark_item)
        self.editBookmarkWidget.deleteBookmarkButton.clicked.connect(self.remove_bookmark)
        self.newProjectWidget.createButton.clicked.connect(self.create_new_project)
        self.settingWidget.saveButton.clicked.connect(self.save_config)

        # check bug
        self.settingWidget.folderListWidget.newSubFolderButton.clicked.connect(self.print_check)
    
    def save_config(self):
        super(AssetViewer, self).save_config()
        self.refresh(playSound=False)

    def refresh(self, playSound=True):
        """
        Refresh the asset viewer
        """
        self.settingWidget.Data = self.Data
        self.settingWidget.refresh()
        if self.CurrentPath != self.get_default_path():
            self.CurrentPath = self.get_default_path()
        self.treeView.update_model_root(self.CurrentPath)
        self.rootPathBox.setText(self.CurrentPath.replace("\\", "/"))
        self.addBookmarkWidget.startPath = self.get_default_path()
        self.editBookmarkWidget.startPath = self.get_default_path()
        self.newFolderWidget.startPath = self.CurrentPath
        self.newFolderWidget.pathBox.setText(self.CurrentPath)

        self.editBookmarkWidget.refresh_bookmarks(self.get_bookmarks())
        self.updateBookmarkList(self.get_bookmarks())
        self.updateProjectList(self.get_projects())

        self.newProjectWidget.startPath = self.get_default_path()
        self.newProjectWidget.pathBox.setText(self.get_default_path())
        self.newProjectWidget.update_project_template(self.Data["projectTemplate"])

        self.newCatergoryItemWidget.startPath = self.CurrentPath
        self.newCatergoryItemWidget.update_category_template(self.Data["projectTemplate"]["CategorySubFolders"])
        self.refreshExternalAppToolBar()
        super(AssetViewer, self).refresh(playSound)

    def refreshExternalAppToolBar(self):
        """
        Refresh external app
        """
        # remove old action buttons
        for action in self.appsActionList:
            self.toolBar.removeAction(action)
        self.appsActionList = []
        # add new action buttons
        externalApps = self.get_external_apps()
        for app in externalApps:
            fileInfo = QtCore.QFileInfo(app)
            iconProvider = QtWidgets.QFileIconProvider()
            icon = iconProvider.icon(fileInfo)
            action = QtGui.QAction(
                icon,
                "app",
                self
            )
            action.triggered.connect(lambda checked, app=app: self.open_in_explorer(app))
            self.appsActionList.append(action)
            self.toolBar.addAction(action)

    def create_new_folder(self):
        """
        Create new folder
        """
        name = self.newFolderWidget.newFolderNameBox.text()
        path = self.newFolderWidget.pathBox.text()

        if os.path.exists(path):
            self.create_folder(path, name)
            # clear input
            self.newFolderWidget.newFolderNameBox.clear()
            self.newFolderWidget.pathBox.clear()
            self.newFolderWidget.close()

            self.update_content(self.treeView.CurrentItem)

    def create_new_current_date_folder(self):
        """
        Create new folder with current date
        """
        self.create_current_date_folder(self.SelectedPath)
        self.update_content(self.treeView.CurrentItem)

    def create_new_version_folder(self):
        """
        Create new version folder
        """
        self.create_version_folder(self.SelectedPath)
        self.update_content(self.treeView.CurrentItem)

    def create_new_project(self):
        """
        Create new project
        """
        project_name = self.newProjectWidget.projectNameBox.text()
        project_path = self.newProjectWidget.pathBox.text()
        project_template = self.newProjectWidget.projectTemplate

        if project_name:
            self.create_project(project_name, project_path, project_template)
            # clear input
            self.newProjectWidget.projectNameBox.clear()
            self.newProjectWidget.pathBox.clear()
            message = QtWidgets.QMessageBox(self.newProjectWidget)
            message.warning(self, "Success", 'Project created!')
            self.newProjectWidget.close()
        else:
            message = QtWidgets.QMessageBox(self.newProjectWidget)
            message.warning(self, "Error", 'Please enter project name!')

    def create_category_item(self):
        """
        Create new category item
        """
        sceneName = self.newCatergoryItemWidget.itemNameBox.text()
        path = self.newCatergoryItemWidget.targetPathBox.text()
        category = self.newCatergoryItemWidget.categoryTypeCombo.currentText()

        self.create_category_sub_folders(
            sceneName,
            path,
            category
        )

        self.newCatergoryItemWidget.itemNameBox.clear()
        self.newCatergoryItemWidget.close()
        
    
    def add_bookmark_from_selected(self):
        """
        Add bookmark from selected path in tree view
        """
        path = self.treeView.CurrentItem
        name = os.path.basename(path)
        # confirm dialog
        message = QtWidgets.QMessageBox(self)
        message.setWindowTitle("Add Bookmark")
        message.setText(f"Add {name} to bookmark?")
        message.setStandardButtons(QtWidgets.QMessageBox.Yes | QtWidgets.QMessageBox.No)
        message.setDefaultButton(QtWidgets.QMessageBox.Yes)
        reply = message.exec()
        if reply == QtWidgets.QMessageBox.Yes:
            self.add_bookmark(name, path)
            self.save_config()

    def open_selected_in_explorer(self):
        """
        Open selected item in explorer
        """
        self.open_in_explorer(self.treeView.CurrentItem)
    
    # path
    def update_current_path(self, path):
        """
        Update the current path
        """
        super(AssetViewer, self).update_current_path(path)
        self.rootPathBox.setText(self.CurrentPath.replace("\\", "/"))
    
    def update_selected_path(self):
        """
        Update selected path
        """
        super(AssetViewer, self).update_selected_path()
        self.SelectedPath = self.treeView.CurrentItem
        self.newCatergoryItemWidget.targetPathBox.setText(self.SelectedPath)
    
    def back_to_previous_path(self):
        """
        Back to previous path
        """
        super(AssetViewer, self).back_to_previous_path()
        self.rootPathBox.setText(self.CurrentPath)
        self.refresh(playSound=False)
    
    # bookmark
    def select_bookmark(self):
        """
        Select bookmark from bookmark list in toolbar
        """
        index = self.bookmarkList.currentRow()
        super(AssetViewer, self).select_bookmark(index)
        self.treeView.update_model_root(self.CurrentPath)

        self.bookmarkMenu.close()

    def add_new_bookmark(self):
        """
        Add bookmark from menu
        """
        name = self.addBookmarkWidget.bookmarkNameBox.text()
        path = self.addBookmarkWidget.bookmarkPathBox.text()

        message = QtWidgets.QMessageBox()
        if name and os.path.exists(path):
            self.add_bookmark(name, path)
            self.save_config()
            # clear input
            self.addBookmarkWidget.bookmarkNameBox.clear()
            self.addBookmarkWidget.bookmarkPathBox.clear()

            message.warning(self, "Success", 'Bookmark added!')
            self.addBookmarkWidget.close()
        else:
            message.warning(self, "Error", 'Please enter valid bookmark name and path!')
    
    def update_bookmark_item(self):
        """
        Edit bookmark
        """
        index, name, path = self.editBookmarkWidget.update_bookmark()
        message = QtWidgets.QMessageBox()
        message.warning(self, "Success", 'Bookmark updated!')

        super(AssetViewer, self).update_bookmark_item(index, name, path)
        self.save_config()
    
    def remove_bookmark(self):
        """
        Remove bookmark
        """
        removeBookmark = self.editBookmarkWidget.delete_bookmark()
        if removeBookmark:
            index, item = removeBookmark
            if item in self.get_bookmarks():
                super(AssetViewer, self).remove_bookmark(index)
                message = QtWidgets.QMessageBox(self)
                message.warning(self, "Success", f'{item[0]} removed!')
                self.save_config()

    def select_project(self):
        """
        Set current project
        """
        index = self.projectList.currentRow()
        self.update_current_project(index)
        self.treeView.update_model_root(self.CurrentPath)
        self.CurrentProject = self.Data["projects"][index][1]

        self.projectMenu.close()

    def set_widget_geometry(self):
        """
        Set widget geometry
        """
        position = None; size = None; spliterSizes = None
        is_use_default_setting = self.Data["useDefaultWidgetSetting"]
        if not is_use_default_setting:
            size = self.Data["widgetRecentData"]["size"]
            spliterSizes = self.Data["widgetRecentData"]["splitterSizes"]
            if self.Data["widgetRecentData"]["listView"]:
                self.itemListScroll.setHidden(False)
                self.flowLayoutScroll.setHidden(True)
        
        is_use_default_position = self.Data["useDefaultPosition"]
        if not is_use_default_position:
            position = self.Data["widgetRecentData"]["position"]
        
        super(AssetViewer, self).set_widget_geometry(position, size, spliterSizes)
    
    def update_recent_widget_geometry(self):
        """
        Update recent widget geometry
        """
        position, size, splitterSizes = self.get_recent_widget_geometry()
        if self.itemListScroll.isHidden():
            current_item_view = False
        else:
            current_item_view = True
        self.Data["widgetRecentData"]["position"] = position
        self.Data["widgetRecentData"]["size"] = size
        self.Data["widgetRecentData"]["splitterSizes"] = splitterSizes
        self.Data["widgetRecentData"]["listView"] = current_item_view
        self.save_config()

    def closeEvent(self, event):
        super(AssetViewer, self).closeEvent(event)
        self.update_recent_widget_geometry()

    # for bug check
    def print_check(self):
        print("Main", self.Data["projectTemplate"].get("folders").get("Deliver"))
        print("Setting", self.settingWidget.Data["projectTemplate"].get("folders").get("Deliver"))

# ============================================================

if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    win = AssetViewer()
    win.show()
    sys.exit(app.exec())