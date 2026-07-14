from extensions import extensions
def test_extensions():
    assert extensions("image.png") == "image/png"
    assert extensions("image.gif") == "image/gif"
    assert extensions("image.jpg") == "image/jpeg"
    assert extensions("image.jpeg") == "image/jpeg"
    assert extensions("document.pdf") == "application/pdf"
    assert extensions("document.txt") == "text/plain"
    assert extensions("file.zip") == "application/zip"

    assert extensions("file") == "application/octet-stream"
    assert extensions("") == "application/octet-stream"

test_extensions()
