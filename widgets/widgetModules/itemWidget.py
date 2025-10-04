from PySide6.QtWidgets import QWidget, QLabel, QVBoxLayout, QMenu
from PySide6.QtGui import QFont, QCursor
from PySide6.QtCore import Qt, QSize
import subprocess

from widgets.widgetModules.iconButton import IconButton
from widgets.setThumbnailWidget import SetThumbnailWidget

# ==================================================================================================
class ItemWidget(QWidget):

    itemName = "None"
    path = ""
    widgetSize = 64 

    def __init__(self, imagePath, itemName="None", size=64, parent=None):
        super().__init__(parent)

        layout = QVBoxLayout(self)
        layout.setSpacing(0)
        layout.setContentsMargins(0, 0, 0, 0)

        self.button = IconButton(imagePath, size, self)
        self.itemName = itemName
        self.widgetSize = size
        font = QFont()
        font.setPointSize(10)
        self.label = QLabel()
        self.label.setFont(font)
        self.label.setWordWrap(True)
        self.label.setAlignment(Qt.AlignCenter)
        self.update_name(itemName)
        # check text width

        layout.addWidget(self.button)
        layout.addWidget(self.label)
        self.setMaximumWidth(size+8)

        self.label.adjustSize()
        self.setToolTip(self.itemName)
        
        self.button.setContextMenuPolicy(Qt.CustomContextMenu)
        self.button.customContextMenuRequested.connect(self.show_menu)

    def update_icon(self, imagePath):
        """
        Update the icon of the button
        """
        self.button.update_icon(imagePath)
    
    def update_name(self, name):
        """
        Update the name of the item
        """
        self.itemName = name
        self.refresh_label()
    
    def refresh_label(self):
        """
        Refresh the label text
        """
        text = ""
        width = self.label.fontMetrics().boundingRect(self.itemName).width()
        max_width = self.widgetSize-(self.widgetSize/4)
        if width > self.widgetSize:
            t = ""
            for i in range(len(self.itemName)):
                t += self.itemName[i]
                if self.label.fontMetrics().boundingRect(t).width() >= max_width:
                    text += t + "\n"
                    t = ""
                elif i == len(self.itemName) - 1:
                    text += t
        else:
            text = self.itemName
        self.label.setText(text)
    
    def update_widget_size(self, size):
        """
        Update the size of the widget
        """
        self.widgetSize = size
        self.button.setIconSize(QSize(size, size))
        self.button.setFixedSize(QSize(size, size))
        self.setMaximumWidth(size+8)
        self.refresh_label()
    
    def show_menu(self):
        pos = QCursor.pos()
        menu = QMenu(self)
        action_1 = menu.addAction("Open")
        menu.addSeparator()
        action_2 = menu.addAction("Set Thumbnail")
        action_1.triggered.connect(lambda: self.open_in_file(self.path))
        action_2.triggered.connect(self.set_thumbnail)
        menu.popup(pos)
    
    def open_in_file(self, path):
        """
        Open the path in explorer
        """
        path = path.replace("/", "\\")
        subprocess.Popen(f'explorer {path}')
    
    def set_thumbnail(self):
        """
        Set the thumbnail for the selected path.
        """
        if not self.path:
            return
        thumbnail_widget = SetThumbnailWidget(self.parent())
        thumbnail_widget.selectedPath = self.path
        thumbnail_widget.show()

    # def mousePressEvent(self, event):
    #     super(ItemWidget, self).mousePressEvent(event)
    #     if event.button() == Qt.RightButton:
    #         self.menu.popup(event.globalPos())

# ==================================================================================================