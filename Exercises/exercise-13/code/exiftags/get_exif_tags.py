from PIL import Image
from PIL.ExifTags import TAGS
import os
def get_exif_tags():
    ret = {}
    i = Image.open("images/image.jpg")
    info = i._getexif()
    if info is not None:
        for tag, value in info.items():
            decoded = TAGS.get(tag, tag)
            ret[decoded] = value
    else:
        print("No EXIF data found")
    return ret

def main():
    exif_tags = get_exif_tags()
    print(exif_tags)

if __name__ == '__main__':
    main()