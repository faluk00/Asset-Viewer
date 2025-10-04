import PySide6.QtWidgets as QtWidgets
import PySide6.QtCore as QtCore
import PySide6.QtGui as QtGui
import os, sys
import winsound

from widgets.widgetModules.flowLayout import FlowLayout
from widgets.widgetModules.treeView import TreeView
from widgets.widgetModules.iconButton import IconButton
from widgets.widgetModules.itemWidget import ItemWidget
from widgets.widgetModules.itemListWidget import ItemListWidget

from widgets.addBookmarkWidget import AddBookmarkWidget
from widgets.editBookmarkWidget import EditBookmarkWidget
from widgets.newFolderWidget import NewFolderWidget
from widgets.newProjectWidget import NewProjectWidget
from widgets.newCatergoryItem import NewCatergoryItem
from widgets.settingWidget import SettingWidget

# ============================================================

class iconPath:
    # fix problem when use pyinstaller to make .exe file
    iconPath = os.path.abspath(sys.argv[0])
    iconPath = os.path.dirname(iconPath)
    iconPath = os.path.join(iconPath, "icons")
    backL = os.path.join(iconPath, "light", "back.png")
    backD = os.path.join(iconPath, "dark", "back.png")
    bookmark = os.path.join(iconPath, "bookmark.png")
    bookmark_add = os.path.join(iconPath, "bookmark_add.png")
    bookmark_remove = os.path.join(iconPath, "bookmark_remove.png")
    bookmark_edit = os.path.join(iconPath, "bookmark_edit.png")
    refresh = os.path.join(iconPath, "refresh.png")
    project = os.path.join(iconPath, "project.png")

    # tree view icons
    branch_openD = os.path.join(iconPath, "dark", "branch-open.png")
    branch_closedD = os.path.join(iconPath, "dark", "branch-closed.png")
    branch_openL = os.path.join(iconPath, "light", "branch-open.png")
    branch_closedL = os.path.join(iconPath, "light", "branch-closed.png")

    # program icon
    program_icon = os.path.join(iconPath, "program-icon.png")

# ============================================================

class AssetViewerWidget(QtWidgets.QMainWindow):

    ChildrenWidgets = []
    ItemWidgetSize = 64

    def __init__(self):
        super(AssetViewerWidget, self).__init__()
        self.setWindowTitle("Asset Viewer")
        self.setGeometry(100, 100, 800, 600)

        # Set the program icon
        self.setWindowIcon(QtGui.QIcon(iconPath.program_icon))

        self.addBookmarkWidget = AddBookmarkWidget(self)
        self.editBookmarkWidget = EditBookmarkWidget(self)
        self.newFolderWidget = NewFolderWidget(self)
        self.newProjectWidget = NewProjectWidget(self)
        self.newCatergoryItemWidget = NewCatergoryItem(self)
        self.settingWidget = SettingWidget(self)

        self.ChildrenWidgets.append(self.addBookmarkWidget)
        self.ChildrenWidgets.append(self.editBookmarkWidget)
        self.ChildrenWidgets.append(self.newFolderWidget)
        self.ChildrenWidgets.append(self.newProjectWidget)
        self.ChildrenWidgets.append(self.newCatergoryItemWidget)
        self.ChildrenWidgets.append(self.settingWidget)

        self.createWidgets()
        self.createLayouts()
        self.createConnections()
        self.createMenuBar()
        self.createToolBar()

        self.applyLightTheme()
        # get center of the screen position
        self.move(QtGui.QGuiApplication.primaryScreen().geometry().center() - self.rect().center())

    def createMenuBar(self):
        menuBar = QtWidgets.QMenuBar()
        self.setMenuBar(menuBar)

        # edit menu
        editMenu = menuBar.addMenu("&Edit")
        preferencesAction = editMenu.addAction("Preferences")
        preferencesAction.triggered.connect(self.settingWidget.show)

        refreshAction = editMenu.addAction("Refresh")
        refreshAction.triggered.connect(lambda: self.refresh(playSound=True))

        # create menu
        createMenu = menuBar.addMenu("&Create")
        createNewProjectAction = createMenu.addAction("New Project")
        createNewProjectAction.triggered.connect(self.newProjectWidget.show)
        createCatergoryAction = createMenu.addAction("New Category Item")
        createCatergoryAction.triggered.connect(self.newCatergoryItemWidget.show)
        createNewFolderAction = createMenu.addAction("New Folder")
        createNewFolderAction.triggered.connect(self.newFolderWidget.show)

        # bookmark menu
        bookmarkMenu = menuBar.addMenu("&Bookmark")
        addBookmarkAction = QtGui.QAction(
            QtGui.QIcon(iconPath.bookmark_add),
            "Add Bookmark",
            bookmarkMenu
        )
        addBookmarkAction.triggered.connect(self.addBookmarkWidget.show)
        editBookmarkAction = QtGui.QAction(
            QtGui.QIcon(iconPath.bookmark_edit),
            "Edit Bookmark",
            bookmarkMenu
        )
        editBookmarkAction.triggered.connect(self.editBookmarkWidget.show)

        # add actions to menu
        bookmarkMenu.addAction(addBookmarkAction)
        bookmarkMenu.addAction(editBookmarkAction)

        menuBar.addMenu(editMenu)
        menuBar.addMenu(createMenu)
        menuBar.addMenu(bookmarkMenu)
    
    def createToolBar(self):
        self.toolBar = QtWidgets.QToolBar("Tools", self)
        self.addToolBar(QtCore.Qt.LeftToolBarArea, self.toolBar)
        self.addToolBarBreak()

        project_Action = QtGui.QAction(
            QtGui.QIcon(iconPath.project),
            "Project",
            self
        )
        project_Action.triggered.connect(self.showProjectMenu)
        bookmark_Action = QtGui.QAction(
            QtGui.QIcon(iconPath.bookmark),
            "Bookmark",
            self
        )
        bookmark_Action.triggered.connect(self.showBookmarkMenu)

        self.toolBar.addAction(project_Action)
        self.toolBar.addAction(bookmark_Action)

    def createWidgets(self):
        # root path widgets
        self.rootPathBox = QtWidgets.QLineEdit()
        self.rootPathBox.setPlaceholderText("Enter root path...")
        self.backButton = IconButton(iconPath.backL, 24)
        self.updateRootButton = QtWidgets.QPushButton("Update")
        self.updateRootButton.setFixedWidth(60)
        self.updateRootButton.setFixedHeight(24)

        self.projectList = QtWidgets.QListWidget()
        self.projectList.setFixedWidth(200)

        self.createProjectMenu()

        # bookmark widgets
        self.bookmarkList = QtWidgets.QListWidget()
        self.bookmarkList.setFixedWidth(200)

        self.createBookmarkMenu()

        # selected path widgets
        self.selectedPathLabel = QtWidgets.QLabel("Selected Path:")
        self.selectedPathBox = QtWidgets.QLineEdit()
        self.useSelectedPathButton = QtWidgets.QPushButton("^^^")
        self.useSelectedPathButton.setFixedWidth(60)

        # tree view widgets
        self.searchBox = QtWidgets.QLineEdit()
        self.searchBox.setPlaceholderText("Search...")
        self.treeView = TreeView()
        # add create dir in menu
        self.treeView.menu.addSeparator()
        addBookmarkAction = self.treeView.menu.addAction("Add Bookmark")
        self.treeView.menu.addSeparator()
        openFileAction = self.treeView.menu.addAction("Open File")
        self.treeView.menu.addSeparator()
        newDirAction = self.treeView.menu.addAction("Create New Folder")
        newDateDirAction = self.treeView.menu.addAction("Create Current Date Folder")
        newVersionDirAction = self.treeView.menu.addAction("Create New Version Folder")
        self.treeView.menu.addSeparator()
        # add connections
        addBookmarkAction.triggered.connect(self.add_bookmark_from_selected)
        openFileAction.triggered.connect(self.open_selected_in_explorer)
        newDirAction.triggered.connect(self.show_new_folder_widget)
        newDateDirAction.triggered.connect(self.create_new_current_date_folder)
        newVersionDirAction.triggered.connect(self.create_new_version_folder)

        # item widgets
        self.switchItemViewButton = QtWidgets.QPushButton("Switch View")
        self.switchItemViewButton.setFixedWidth(120)
        self.itemSizeSlider = QtWidgets.QSlider(QtCore.Qt.Horizontal)
        self.itemSizeSlider.setRange(1, 4)
        self.itemSizeSlider.setValue(1)
        self.itemSizeSlider.setTickInterval(1)
        self.itemSizeSlider.setFixedWidth(128)

        self.itemListWidget = ItemListWidget()
        # self.itemListWidget.setHidden(True)

    def createLayouts(self):
        # create main layout
        mainLayoutWidget = QtWidgets.QWidget()
        mainLayout = QtWidgets.QVBoxLayout(mainLayoutWidget)
        mainLayout.setContentsMargins(5, 5, 5, 5)
        mainLayout.setSpacing(5)

        # set central widget
        self.setCentralWidget(mainLayoutWidget)

        # root path layout
        rootPathLayout = QtWidgets.QHBoxLayout()
        rootPathLayout.addWidget(self.backButton)
        rootPathLayout.addWidget(self.rootPathBox)
        rootPathLayout.addWidget(self.updateRootButton)
        
        # selected path layout
        selectedPathLayout = QtWidgets.QHBoxLayout()
        selectedPathLayout.addWidget(self.selectedPathLabel)
        selectedPathLayout.addWidget(self.selectedPathBox)
        selectedPathLayout.addWidget(self.useSelectedPathButton)

        # tree view layout
        treeLayoutWidget = QtWidgets.QWidget()
        treeLayout = QtWidgets.QVBoxLayout(treeLayoutWidget)
        treeLayout.setContentsMargins(0, 0, 0, 0)
        treeLayout.setSpacing(0)
        treeLayout.addWidget(self.searchBox)
        treeLayout.addWidget(self.treeView)

        # content layout
        self.flowLayoutWidget = QtWidgets.QWidget()
        self.flowLayout = FlowLayout(self.flowLayoutWidget)
        # self.flowLayout.addWidget(QtWidgets.QLabel("No items found."))
        self.flowLayoutScroll = QtWidgets.QScrollArea()
        self.flowLayoutScroll.setWidgetResizable(True)
        self.flowLayoutScroll.setWidget(self.flowLayoutWidget)

        self.itemListScroll = QtWidgets.QScrollArea()
        self.itemListScroll.setHidden(True)
        self.itemListScroll.setWidgetResizable(True)
        self.itemListScroll.setWidget(self.itemListWidget)

        itemInfoLayout = QtWidgets.QHBoxLayout()
        itemInfoLayout.addWidget(self.switchItemViewButton)
        itemInfoLayout.addStretch()
        itemInfoLayout.addWidget(self.itemSizeSlider)

        itemLayoutWidget = QtWidgets.QWidget()
        itemLayout = QtWidgets.QVBoxLayout(itemLayoutWidget)
        itemLayout.setContentsMargins(0, 0, 0, 0)
        itemLayout.setSpacing(0)
        itemLayout.addLayout(itemInfoLayout)
        itemLayout.addWidget(self.flowLayoutScroll)
        itemLayout.addWidget(self.itemListScroll)

        # split layout
        self.splitLayout = QtWidgets.QSplitter(QtCore.Qt.Horizontal)
        self.splitLayout.addWidget(treeLayoutWidget)
        self.splitLayout.addWidget(itemLayoutWidget)
        self.splitLayout.setStretchFactor(1, 1)

        # add widgets to layout
        mainLayout.addLayout(rootPathLayout)
        mainLayout.addLayout(selectedPathLayout)
        mainLayout.addWidget(self.splitLayout)

    def createConnections(self):
        self.searchBox.textChanged.connect(self.filter_tree)
        self.updateRootButton.clicked.connect(self.update_root_path)
        self.rootPathBox.returnPressed.connect(self.update_root_path)
        self.useSelectedPathButton.clicked.connect(self.use_selected_path)
        self.switchItemViewButton.clicked.connect(self.switch_item_view)
        self.itemSizeSlider.valueChanged.connect(self.update_item_widget_size)
        self.treeView.pressed.connect(self.update_selected_path)

        self.settingWidget.isDarkMode.toggled.connect(self.toggleTheme)
        self.newFolderWidget.createButton.clicked.connect(self.create_new_folder)
        self.newCatergoryItemWidget.createButton.clicked.connect(self.create_category_item)

        self.itemListWidget.doubleClicked.connect(self.update_item_list_widget)

    # Prototype functions
    def refresh(self, playSound=True):

        if playSound:
            # Play system sound
            winsound.MessageBeep(type=winsound.MB_OK)

    def create_new_folder(self):
        pass

    def create_new_current_date_folder(self):
        pass

    def create_new_version_folder(self):
        pass

    def create_new_project(self):
        pass

    def create_category_item(self):
        pass

    def add_bookmark_from_selected(self):
        pass

    def open_selected_in_explorer(self):
        pass

    # ============================================================
    def filter_tree(self, text):
        """
        Filter the tree view based on the text.
        """
        self.treeView.filter_tree(text)

    def update_root_path(self):
        """
        Update the root path of the tree view.
        """
        path = self.rootPathBox.text()
        self.treeView.update_model_root(path)
    
    def use_selected_path(self):
        """
        Use the selected path.
        """
        self.rootPathBox.setText(self.selectedPathBox.text())
        self.treeView.update_model_root(self.selectedPathBox.text())
        self.selectedPathBox.clear()
    
    def update_selected_path(self):
        """
        Update the selected path.
        """
        self.selectedPathBox.setText(self.treeView.CurrentItem)
        self.update_content(self.treeView.CurrentItem)
    
    def update_content(self, path):
        """
        Update the content of the widget.
        """
        self.update_flow_layout(path)
        self.itemListWidget.refresh_items(path, self.ItemWidgetSize)
    
    def update_item_list_widget(self):
        """
        Update the item list widget.
        """
        current_item = self.itemListWidget.currentItem()
        if current_item:
            self.update_content(current_item.path)

    def update_flow_layout(self, path):
        """
        Update the flow layout.
        """
        if os.path.isfile(path):
            return

        # clear child widget
        for i in reversed(range(self.flowLayout.count())): 
            a = self.flowLayout.itemAt(i).widget()
            a.setParent(None)
            a.close()
        
        # create back button
        previousePath = os.path.dirname(path)
        if self.settingWidget.isDarkMode.isChecked():
            backIcon = iconPath.backD
        else:
            backIcon = iconPath.backL
        icon = QtGui.QPixmap(backIcon)
        backButton = ItemWidget(icon, "Back", self.ItemWidgetSize, self.flowLayoutWidget)
        backButton.path = previousePath
        backButton.button.externalFunction = self.update_content
        backButton.button.functionArgs = [previousePath]
        self.flowLayout.addWidget(backButton)

        iconProvider = QtWidgets.QFileIconProvider()

        items = os.listdir(path)
        for item in items:
            #check if item is a ".thumbnail"
            if item == ".thumbnail":
                continue

            itemPath = os.path.join(path, item)
            # check image from .thumbnail
            thumbnailPath = os.path.join(path, ".thumbnail")
            itemName = item.split(".")[0]
            if os.path.exists(thumbnailPath):
                thumbnailItemList = os.listdir(thumbnailPath)
                index = [i for i, elem in enumerate(thumbnailItemList) if itemName in elem]
                if index:
                    thumbnailPath = os.path.join(thumbnailPath, thumbnailItemList[index[0]])
                    icon = QtGui.QPixmap(thumbnailPath)
                else:
                    fileInfo = QtCore.QFileInfo(itemPath)
                    icon = iconProvider.icon(fileInfo).pixmap(self.ItemWidgetSize, self.ItemWidgetSize)
            else:
                fileInfo = QtCore.QFileInfo(itemPath)
                icon = iconProvider.icon(fileInfo).pixmap(self.ItemWidgetSize, self.ItemWidgetSize)

            # check file type
            # if file type is image use item path
            file_type = item.split(".")[-1]
            if file_type in ["jpg", "png", "jpeg", "tiff", "gif", "bmp"]:
                itemWidget = ItemWidget(itemPath, item, self.ItemWidgetSize, self.flowLayoutWidget)
            else:
                itemWidget = ItemWidget(icon, item, self.ItemWidgetSize, self.flowLayoutWidget)
                itemWidget.button.setIcon(icon)
                itemWidget.button.setFixedSize(QtCore.QSize(self.ItemWidgetSize, self.ItemWidgetSize))
           
            itemWidget.path = itemPath
            itemWidget.button.externalFunction = self.update_content
            itemWidget.button.functionArgs = [itemPath]

            self.flowLayout.addWidget(itemWidget)
    
    def update_item_widget_size(self):
        """
        Update the item widget size.
        """
        self.ItemWidgetSize = 32 * pow(2, self.itemSizeSlider.value())
        for i in range(self.flowLayout.count()):
            itemWidget = self.flowLayout.itemAt(i).widget()
            itemWidget.update_widget_size(self.ItemWidgetSize)
        self.itemListWidget.update_items_image_size(self.ItemWidgetSize)
    
    def switch_item_view(self):
        """
        Switch between list view and icon view.
        """
        if self.itemListScroll.isHidden():
            self.itemListScroll.setHidden(False)
            self.flowLayoutScroll.setHidden(True)
        else:
            self.itemListScroll.setHidden(True)
            self.flowLayoutScroll.setHidden(False)

    # Projects
    def createProjectMenu(self):
        """
        Create project list menu.
        """
        self.projectMenu = QtWidgets.QMenu(self)

        projectWidget = QtWidgets.QWidget()
        projectLayout = QtWidgets.QVBoxLayout(projectWidget)
        projectLayout.setContentsMargins(5, 5, 5, 5)
        projectLayout.setSpacing(5)

        projectLayout.addWidget(QtWidgets.QLabel("Projects"))
        projectLayout.addWidget(self.projectList)
        
        projectWidgetAction = QtWidgets.QWidgetAction(self)
        projectWidgetAction.setDefaultWidget(projectWidget)

        self.projectMenu.addAction(projectWidgetAction)
    
    def showProjectMenu(self, position):
        """
        Show project list menu.
        """
        if not position:
            position = QtGui.QCursor.pos()
        self.projectMenu.exec(position)
    
    def updateProjectList(self, projects):
        """
        Update project list.
        """
        self.projectList.clear()
        for name, path in projects:
            item = QtWidgets.QListWidgetItem(name)
            item.setData(QtCore.Qt.UserRole, path)
            self.projectList.addItem(item)

    # Bookmark
    def createBookmarkMenu(self):
        """
        Create the bookmark menu.
        """
        self.bookmarkMenu = QtWidgets.QMenu(self)

        bookmarkWidget = QtWidgets.QWidget()
        bookmarkLayout = QtWidgets.QVBoxLayout(bookmarkWidget)
        bookmarkLayout.setContentsMargins(5, 5, 5, 5)
        bookmarkLayout.setSpacing(5)

        bookmarkLayout.addWidget(QtWidgets.QLabel("Bookmarks"))
        bookmarkLayout.addWidget(self.bookmarkList)
        
        bookmarkWidgetAction = QtWidgets.QWidgetAction(self)
        bookmarkWidgetAction.setDefaultWidget(bookmarkWidget)

        self.bookmarkMenu.addAction(bookmarkWidgetAction)
    
    def showBookmarkMenu(self, position):
        """
        Show the bookmark menu.
        """
        if not position:
            position = QtGui.QCursor.pos()
        self.bookmarkMenu.exec(position)
    
    def updateBookmarkList(self, bookmarks):
        """
        Update the bookmark list.
        """
        self.bookmarkList.clear()
        for name, path in bookmarks:
            item = QtWidgets.QListWidgetItem(name)
            item.setData(QtCore.Qt.UserRole, path)
            self.bookmarkList.addItem(item)
    
    def show_new_folder_widget(self):
        """
        Show the new folder widget.
        """

        self.newFolderWidget.pathBox.setText(self.treeView.CurrentItem)
        self.newFolderWidget.show()

    # Theme
    # TODO fix stylesheet for itemListWidget
    def applyDarkTheme(self):
        """
        Apply dark theme to the UI.
        """
        stylesheet = """
        QMainWindow {
            background-color: #2b2b2b;
        }
        QWidget {
                background-color: #323232;
                color: #f0f0f0;
        }
        QMenuBar {
            background-color: #2b2b2b;
            color: #ffffff;
        }
        QMenuBar::item {
            background-color: #2b2b2b;
            color: #ffffff;
        }
        QMenuBar::item::selected {
            background-color: #3c3c3c;
        }
        QMenu {
            background-color: #2b2b2b;
            color: #ffffff;
        }
        QMenu::item::selected {
            background-color: #3c3c3c;
        }
        QToolBar {
            background-color: #2b2b2b;
            color: #ffffff;
        }
        QToolBar::item:hover {
            background-color: #3c3c3c;
        }
        QLineEdit {
            background-color: #3c3c3c;
            color: #ffffff;
            border: 1px solid #5a5a5a;
        }
        QPushButton {
            background-color: #3c3c3c;
            color: #ffffff;
            border: 1px solid #5a5a5a;
        }
        QPushButton:hover {
            background-color: #4a4a4a;
            color: #ffffff;
        }
        QLabel {
            color: #ffffff;
        }
        QTreeView {
            background-color: #3c3c3c;
            color: #ffffff;
            border: 1px solid #5a5a5a;
        }
        QTreeView::item {
            background-color: #3c3c3c;
            color: #ffffff;
        }
        QTreeView::item:selected {
            background-color: #5a5a5a;
            color: #ffffff;
        }
        QTreeView::item:hover {
            background-color: #4a4a4a;
            color: #ffffff;
        }
        QTreeView::branch:has-children:!has-siblings:closed,
        QTreeView::branch:closed:has-children:has-siblings {
                border-image: none;
                image: url(%s);
        }

        QTreeView::branch:open:has-children:!has-siblings,
        QTreeView::branch:open:has-children:has-siblings  {
                border-image: none;
                image: url(%s);
        }
        QScrollArea {
            background-color: #3c3c3c;
            color: #ffffff;
            border: 1px solid #5a5a5a;
        }
        QSplitter::handle {
            background-color: #3c3c3c;
            color: #ffffff;
            border: 1px solid #5a5a5a;
        }
        QTabWidget::pane {
            border: 1px solid #323232;
            background-color: #323232;
            color: #f0f0f0;
        }
        QTabBar::tab {
            background-color: #323232;
            color: #f0f0f0;
        }
        QTabBar::tab:selected {
            background-color: #5a5a5a;
            color: #f0f0f0;
        }
        QSlider::groove:horizontal {
            background-color: #5a5a5a;
            height: 8px;
            border: 1px solid #3c3c3c;
        }
        QSlider::handle:horizontal {
            background-color: #FFFFFF;
            width: 8px;
            height: 8px;
            border-radius: 4px;
        }
        QComboBox {
            background-color: #3c3c3c;
            color: #ffffff;
            border: 1px solid #5a5a5a;
        }
        QComboBox::drop-down {
            background-color: #3c3c3c;
            color: #ffffff;
            border: 1px solid #5a5a5a;
        }
        """% (
            iconPath.branch_closedD.replace("\\", "/"),
            iconPath.branch_openD.replace("\\", "/")
        )
        self.setStyleSheet(stylesheet)

        for widget in self.ChildrenWidgets:
            widget.setStyleSheet(stylesheet)

        self.backButton.update_icon(iconPath.backD)

    def applyLightTheme(self):
        """
        Apply light theme to the UI.
        """
        stylesheet = """
        QTreeView::branch:has-children:!has-siblings:closed,
        QTreeView::branch:closed:has-children:has-siblings {
                border-image: none;
                image: url(%s);
        }

        QTreeView::branch:open:has-children:!has-siblings,
        QTreeView::branch:open:has-children:has-siblings  {
                border-image: none;
                image: url(%s);
        }
        QSlider::groove:horizontal {
            background-color: #FFFFFF;
            height: 8px;
            border: 1px solid #5a5a5a;
        }
        QSlider::handle:horizontal {
            background-color: #3c3c3c;
            width: 8px;
            height: 8px;
            border-radius: 4px;
        }
        QPushButton {
            background-color: #f0f0f0;
            color: #000000;
            border: 1px solid #5a5a5a;
        }
        QPushButton:hover {
            background-color: #b5d8ff;
            color: #000000;
        }
        """ % (
            iconPath.branch_closedL.replace("\\", "/"),
            iconPath.branch_openL.replace("\\", "/")
        )
        self.setStyleSheet(stylesheet)

        for widget in self.ChildrenWidgets:
            widget.setStyleSheet(stylesheet)

        self.backButton.update_icon(iconPath.backL)

    def toggleTheme(self):
        """
        Toggle between dark and light theme.
        """
        if self.settingWidget.isDarkMode.isChecked():
            self.applyDarkTheme()
        else:
            self.applyLightTheme()
    
    def get_recent_widget_geometry(self):
        """
        Get the geometry of the widget.
        """
        geometry = self.geometry()
        position = [geometry.x(), geometry.y()]
        size = [geometry.width(), geometry.height()]
        splitterSizes = self.splitLayout.sizes()
        return position, size, splitterSizes
    
    def set_widget_geometry(
            self,
            position=None,
            size=None,
            splitterSizes=None
        ):
        """
        Set the geometry of the widget.
        """
        if position:
            self.move(*position)
        else:
            self.move(QtGui.QGuiApplication.primaryScreen().geometry().center() - self.rect().center())
        if size:
            self.resize(*size)
        else:
            self.resize(800, 600)
        if splitterSizes:
            self.splitLayout.setSizes(splitterSizes)

    def closeEvent(self, event):
        super(AssetViewerWidget, self).closeEvent(event)
        self.get_recent_widget_geometry()

        for widget in self.ChildrenWidgets:
            widget.close()
    
    # @QtCore.Slot(str)
    # def print_signal(self):
    #     """
    #     Print signal to console.
    #     """
    #     assert isinstance(str), "text must be a string"
    #     print("Signal received:", str)

# ============================================================

# import sys
# if __name__ == "__main__":
#     app = QtWidgets.QApplication(sys.argv)
#     win = AssetViewerWidget()
#     win.show()
#     sys.exit( app.exec() )