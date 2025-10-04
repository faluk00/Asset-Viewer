import PySide6.QtWidgets as QtWidgets
import PySide6.QtCore as QtCore
import os, shutil

# =====================================================================================

class SetThumbnailWidget(QtWidgets.QWidget):

    WINDOW_TITLE = "Set Thumbnail"
    selectedPath = None

    def __init__(self, parent=None):
        super(SetThumbnailWidget, self).__init__(parent)

        self.setWindowTitle(self.WINDOW_TITLE)
        self.setWindowFlags(QtCore.Qt.WindowType.Window)

        self.createWidgets()
        self.createLayout()
        self.createConnections()

        self.resize(480, 100)

    def createWidgets(self):
        self.thumbnailPathLineEdit = QtWidgets.QLineEdit()
        self.thumbnailPathLineEdit.setPlaceholderText("Thumbnail Path")
        self.thumbnailPathLineEdit.setFixedHeight(30)

        self.browseButton = QtWidgets.QPushButton("...")
        self.browseButton.setFixedSize(30, 30)
        
        self.setThumbnailButton = QtWidgets.QPushButton("Set Thumbnail")
        self.setThumbnailButton.setFixedSize(120, 30)
        self.closeButton = QtWidgets.QPushButton("Close")
        self.closeButton.setFixedSize(80, 30)

    def createLayout(self):
        thumbnail_layout = QtWidgets.QHBoxLayout()
        thumbnail_layout.addWidget(self.thumbnailPathLineEdit)
        thumbnail_layout.addWidget(self.browseButton)

        button_Layout = QtWidgets.QHBoxLayout()
        button_Layout.addWidget(self.setThumbnailButton)
        button_Layout.addWidget(self.closeButton)

        main_layout = QtWidgets.QVBoxLayout(self)
        main_layout.setContentsMargins(10, 10, 10, 10)
        main_layout.setSpacing(10)

        main_layout.addLayout(thumbnail_layout)
        main_layout.addLayout(button_Layout)
    
    def createConnections(self):
        self.browseButton.clicked.connect(self.search_path)
        self.setThumbnailButton.clicked.connect(self.set_thumbnail)
        self.closeButton.clicked.connect(self.close)

    def search_path(self):
        """
        Open a file dialog to select a thumbnail path.
        """
        dialog = QtWidgets.QFileDialog(self)
        path = dialog.getOpenFileName(self, "Select Thumbnail", "", "Images (*.png *.jpg *.jpeg *.bmp *.gif)")
        if path[0]:
            self.thumbnailPathLineEdit.setText(path[0])
        
    def set_thumbnail(self):
        """
        Set the thumbnail for the selected path.
        """
        if not self.selectedPath:
            QtWidgets.QMessageBox.warning(self, "Warning", "No path selected.")
            return
        elif not os.path.exists(self.selectedPath):
            QtWidgets.QMessageBox.warning(self, "Warning", "Selected path does not exist.")
            return
        elif not os.path.exists(self.thumbnailPathLineEdit.text()):
            QtWidgets.QMessageBox.warning(self, "Warning", "Thumbnail path does not exist.")
            return
        
        thumbnail_path = self.thumbnailPathLineEdit.text()
        # selected path parent directory
        parent_path = os.path.dirname(self.selectedPath)
        thumbnail_dir_path = os.path.join(parent_path, ".thumbnail")
        if not os.path.exists(thumbnail_dir_path):
            os.makedirs(thumbnail_dir_path)
        
        # get selected path name
        selected_path_name = os.path.basename(self.selectedPath)
        # get thumbnail file type
        thumbnail_file_type = thumbnail_path.split(".")[-1]
        # create thumbnail file name
        thumbnail_file_name = selected_path_name + "." + thumbnail_file_type
        # create thumbnail file path
        thumbnail_file_path = os.path.join(thumbnail_dir_path, thumbnail_file_name)
        # copy thumbnail file to thumbnail directory
        if os.path.exists(thumbnail_file_path):
            os.remove(thumbnail_file_path)
        shutil.copy(thumbnail_path, thumbnail_file_path)

        self.close()

# ============================================================