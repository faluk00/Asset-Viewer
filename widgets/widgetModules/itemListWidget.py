from PySide6.QtWidgets import QListWidget, QFileIconProvider, QMenu
from PySide6.QtGui import QPixmap, QCursor
from PySide6.QtCore import Qt, QFileInfo, Signal
import os, subprocess

from widgets.widgetModules.customListWidgetItem import CustomListWidgetItem
from widgets.setThumbnailWidget import SetThumbnailWidget

# ==================================================================================================

class ItemListWidget(QListWidget):

    #path_signal = Signal(str)

    def __init__(self, parent=None):
        super(ItemListWidget, self).__init__(parent)
        self.setContextMenuPolicy(Qt.CustomContextMenu)
        self.customContextMenuRequested.connect(self.show_menu)
    
    def refresh_items(self, path, size=64):
        """
        Refresh the items in the list
        """
        if os.path.isfile(path):
            return

        self.clear()

        previousPath = os.path.dirname(path)
        fileInfo = QFileInfo(path)
        iconProvider = QFileIconProvider()
        icon = iconProvider.icon(fileInfo)

        item = CustomListWidgetItem(
            text = "Back",
            path = previousPath,
            image = icon.pixmap(size, size)
        )
        item.setData(Qt.UserRole, previousPath)
        self.addItem(item)
        self.setItemWidget(item, item.widget)

        items = os.listdir(path)
        for item in items:
            # check if item is a ".thumbnail"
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
                    icon = QPixmap(thumbnailPath)
                else:
                    fileInfo = QFileInfo(itemPath)
                    icon = iconProvider.icon(fileInfo).pixmap(size, size)
            else:
                fileInfo = QFileInfo(itemPath)
                icon = iconProvider.icon(fileInfo).pixmap(size, size)

            file_type = item.split(".")[-1]
            if file_type in ["png", "jpg", "jpeg", "gif", "bmp", "tiff", "webp", "svg"]:
                pixmap = QPixmap(itemPath)
                listWidgetItem = CustomListWidgetItem(
                    text = item,
                    path = itemPath,
                    image = pixmap
                )
            else:
                listWidgetItem = CustomListWidgetItem(
                    text = item,
                    path = itemPath,
                    image = icon
                )
            listWidgetItem.setData(Qt.UserRole, itemPath)
            self.addItem(listWidgetItem)
            self.setItemWidget(listWidgetItem, listWidgetItem.widget)
        
        self.update_items_image_size(size)
    
    def update_items_image_size(self, size):
        """
        Update the image size of the items
        """
        for i in range(self.count()):
            item = self.item(i)
            item.update_image_size(size)
    
    def show_menu(self):
        current_item = self.currentItem()
        if current_item is None:
            return
        path = current_item.path
        pos = QCursor.pos()
        menu = QMenu(self)
        action_1 = menu.addAction("Open")
        menu.addSeparator()
        action_2 = menu.addAction("Set Thumbnail")
        action_1.triggered.connect(lambda: self.open_in_file(path))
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
        current_item = self.currentItem()
        if current_item is None:
            return
        path = current_item.path
        thumbnail_widget = SetThumbnailWidget(self.parent())
        thumbnail_widget.selectedPath = path
        thumbnail_widget.show()

# ==================================================================================================