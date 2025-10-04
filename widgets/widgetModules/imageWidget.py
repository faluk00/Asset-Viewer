from PySide6.QtWidgets import QLabel
from PySide6.QtGui import QPixmap

# ============================================================

class ImageWidget(QLabel):
	
    def __init__(self, image, width = 300, parent = None):
		
        super(ImageWidget, self).__init__(parent)
        self.width = width
        self.update_image(image)
	
    def update_image(self, image):
        """
        Update the image
        """
        pixmap = QPixmap(image)
        pixmap = pixmap.scaledToWidth(self.width)
        self.setPixmap(pixmap)
	
    def update_width(self, width):
        """
        Update the width
        """
        self.width = width
        self.update_image(self.pixmap)

# ============================================================