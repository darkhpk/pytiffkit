import pytiffkit


def test_import():
    """Test the package imports successfully"""
    assert pytiffkit is not None

def test_version_exist():
    """Test if the package has an attribute __version__"""
    assert hasattr(pytiffkit, "__version__")

def test_version_string():
    """Test if the __version__ attribute is a string"""
    assert isinstance(pytiffkit.__version__, str)

def test_version_isnotempty():
    """Teste if the __version__ attribute is not empty"""
    assert pytiffkit.__version__



