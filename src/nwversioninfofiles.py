'''
A library that facilitates the creation of Version Info Files for PyInstaller.

Alias: nwvinf
'''

# GLOBAL MODULES
import os
from enum import StrEnum
from typing import Tuple

# LOCAL/NW MODULES
# CONSTANTS
class FIELD(StrEnum):
    
    '''Collects all the column names used by RLDataFrameFactory.'''
    
    MAJOR = "MAJOR"
    MINOR = "MINOR"
    PATCH = "PATCH"
    BUILD = "BUILD"
    COMPANY_NAME = "COMPANY_NAME"
    FILE_DESCRIPTION = "FILE_DESCRIPTION"
    FILE_VERSION = "FILE_VERSION"
    LEGAL_COPYRIGHT = "LEGAL_COPYRIGHT"
    ORIGINAL_FILENAME = "ORIGINAL_FILENAME"
    PRODUCT_NAME = "PRODUCT_NAME"

# STATIC CLASSES
class _MessageCollectionVersionInfoFileCreator():

    '''Collects all the messages used for logging and for the exceptions for VersionInfoFileCreator.'''

    @staticmethod
    def provided_file_version_invalid(file_version : str) -> str:
        return f"The provided 'file_version' ('{file_version}') is invalid. Supported formats: '2.3.14' or '2.3.14.4355'."
class _MessageCollectionVersionInfoFileWriter():

    '''Collects all the messages used for logging and for the exceptions for VersionInfoFileWriter.'''

    @staticmethod
    def provided_vinf_successfully_written(output_path : str) -> str:
        return f"The provided Version Info File ('{output_path}') has been successfully written to disk."
    @staticmethod
    def provided_vinf_not_written(output_path : str, e : Exception) -> str:
        return f"The provided Version Info File ('{output_path}') has not been written to disk ('{e}')."
class _MessageCollectionVersionInfoFileVerifier():

    '''Collects all the messages used for logging and for the exceptions for VersionInfoFileVerifier.'''

    @staticmethod
    def this_library_not_running_on_windows() -> str:
        return "This library is not running on Windows, the verification is not possible."
    @staticmethod
    def provided_vinf_compliant(file_path : str) -> str:
        return f"The provided Version Info File ('{file_path}') is compliant."
    @staticmethod
    def provided_vinf_not_compliant(file_path : str) -> str:
        return f"The provided Version Info File ('{file_path}') is not compliant."

# CLASSES
class _VSVersionInfo:

    """Placeholder representation of PyInstaller's VSVersionInfo."""

    def __init__(self, ffi: object = None, kids: list | None = None):
        self.ffi = ffi
        self.kids = kids or []
class _FixedFileInfo:

    """Placeholder representation of PyInstaller's FixedFileInfo."""

    def __init__(
        self,
        filevers: tuple[int, int, int, int] = (0, 0, 0, 0),
        prodvers: tuple[int, int, int, int] = (0, 0, 0, 0),
        mask: int = 0x3f,
        flags: int = 0x0,
        OS: int = 0x40004,
        fileType: int = 0x1,
        subtype: int = 0x0,
        date: tuple[int, int] = (0, 0)
    ):
        pass
class _StringFileInfo:

    """Placeholder representation of PyInstaller's StringFileInfo."""

    def __init__(self, kids: list | None = None):
        self.kids = kids or []
class _StringTable:

    """Placeholder representation of PyInstaller's StringTable."""

    def __init__(self, name: str | None = None, kids: list | None = None):
        self.name = name or ''
        self.kids = kids or []
class _StringStruct:

    """Placeholder representation of PyInstaller's StringStruct."""

    def __init__(self, name: str | None = None, val: str | None = None):
        self.name = name or ''
        self.val = val or ''
class _VarFileInfo:

    """Placeholder representation of PyInstaller's VarFileInfo."""

    def __init__(self, kids: list | None = None):
        self.kids = kids or []
class _VarStruct:

    """Placeholder representation of PyInstaller's VarStruct."""

    def __init__(self, name: str | None = None, kids: list | None = None):
        self.name = name or ''
        self.kids = kids or []
class VersionInfoFileCreator:

    '''Collects all the logic related to the creation of a Version Info File.'''
    
    def __create_template(self) -> str:

        '''Creates the template for a Version Info File.'''

        return (
            "VSVersionInfo(\n"
            "  ffi=FixedFileInfo(\n"
            "    filevers=(MAJOR, MINOR, PATCH, BUILD),\n"
            "    prodvers=(MAJOR, MINOR, PATCH, BUILD),\n"
            "    mask=0x3f,\n"
            "    flags=0x0,\n"
            "    OS=0x40004,\n"
            "    fileType=0x1,\n"
            "    subtype=0x0,\n"
            "    date=(0, 0)\n"
            "    ),\n"
            "  kids=[\n"
            "    StringFileInfo(\n"
            "      [\n"
            "      StringTable(\n"
            "        '040904B0',\n"
            "        [StringStruct('CompanyName', 'COMPANY_NAME'),\n"
            "        StringStruct('FileDescription', 'FILE_DESCRIPTION'),\n"
            "        StringStruct('FileVersion', 'FILE_VERSION'),\n"
            "        StringStruct('InternalName', 'ORIGINAL_FILENAME'),\n"
            "        StringStruct('LegalCopyright', 'LEGAL_COPYRIGHT'),\n"
            "        StringStruct('OriginalFilename', 'ORIGINAL_FILENAME'),\n"
            "        StringStruct('ProductName', 'PRODUCT_NAME'),\n"
            "        StringStruct('ProductVersion', 'FILE_VERSION')])\n"
            "      ]), \n"
            "    VarFileInfo([VarStruct('Translation', [1033, 1200])])\n"
            "  ]\n"
            ")"
        )
    def __tokenize(self, file_version : str) -> Tuple[int, int, int, int]:

        '''
            Tokenizes a version string into [major, minor, patch, build] components.

            Supported formats:
                - "2.3.14.4355" -> [2, 3, 14, 4355]
                - "2.3.14" -> [2, 3, 14, 0]
        '''

        tokens : list[str] = file_version.split('.')

        if len(tokens) == 3:
            return (int(tokens[0]), int(tokens[1]), int(tokens[2]), 0)
        elif len(tokens) == 4:
            return (int(tokens[0]), int(tokens[1]), int(tokens[2]), int(tokens[3]))
        else:
            raise ValueError(_MessageCollectionVersionInfoFileCreator.provided_file_version_invalid(file_version))
    
    def create(
        self,
        company_name : str, 
        file_description : str, 
        file_version : str, 
        legal_copyright : str, 
        original_filename : str, 
        product_name : str) -> str:
        
        '''Creates a Version Info File out of the provided arguments.'''

        major, minor, patch, build = self.__tokenize(file_version)

        content : str = self.__create_template()        
        content = content.replace(FIELD.MAJOR, str(major))
        content = content.replace(FIELD.MINOR, str(minor))
        content = content.replace(FIELD.PATCH, str(patch))
        content = content.replace(FIELD.BUILD, str(build))
        content = content.replace(FIELD.COMPANY_NAME, company_name)
        content = content.replace(FIELD.FILE_DESCRIPTION, file_description)
        content = content.replace(FIELD.FILE_VERSION, file_version)
        content = content.replace(FIELD.LEGAL_COPYRIGHT, legal_copyright)
        content = content.replace(FIELD.ORIGINAL_FILENAME, original_filename)
        content = content.replace(FIELD.PRODUCT_NAME, product_name)
        
        return content
class VersionInfoFileWriter:
    
    '''Collects all the logic related to writing a Version Info File to disk.'''

    @property
    def messages(self) -> tuple[str, ...]:
        '''Returns an immutable copy of messages.'''
        return tuple(self.__messages)

    def __init__(self) -> None:
        self.__messages : list[str] = []

    def write(self, content : str, output_path : str) -> bool:

        '''Returns True if the provided Version Info File has been successfully written to disk.'''

        try:

            os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok = True)
            
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write(content)
            
            self.__messages.append(_MessageCollectionVersionInfoFileWriter.provided_vinf_successfully_written(output_path))

            return True
            
        except Exception as e:

            self.__messages.append(_MessageCollectionVersionInfoFileWriter.provided_vinf_not_written(output_path, e))
            
            return False
class VersionInfoFileVerifier:
    
    '''Collects all the logic related to the verification of a Version Info File.'''
    
    @property
    def messages(self) -> tuple[str, ...]:
        '''Returns an immutable copy of messages.'''
        return tuple(self.__messages)

    def __init__(self) -> None:
        self.__messages : list[str] = []

    def __load_vinf_content(self, file_path : str) -> str:

        '''Loads and decodes the content of a Version Info File, supporting BOM and text encodings.'''

        raw_data : bytes = b''

        with open(file_path, 'rb') as fp:
            raw_data = fp.read()

        text : str = ''
        
        if raw_data.startswith(b'\xef\xbb\xbf'):
            text = raw_data[3:].decode('utf-8')
            return text
            
        try:

            text = raw_data.decode('utf-8')
            
            return text
        
        except UnicodeDecodeError:
            
            text = raw_data.decode('latin-1')

            return text
    def __is_vinf(self, content : str) -> bool:

        '''Returns True if the provided content evaluates to a valid VSVersionInfo structure.'''

        namespace : dict = {
            'VSVersionInfo': _VSVersionInfo,
            'FixedFileInfo': _FixedFileInfo,
            'StringFileInfo': _StringFileInfo,
            'StringTable': _StringTable,
            'StringStruct': _StringStruct,
            'VarFileInfo': _VarFileInfo,
            'VarStruct': _VarStruct
        }

        try:

            info : object = eval(content, {"__builtins__": None}, namespace)
            is_valid : bool = isinstance(info, _VSVersionInfo)
            
            return is_valid
        
        except Exception:
            
            return False

    def try_verify(self, file_path: str) -> bool:

        '''
            Returns True if the provided Version Info File can be successfully parsed.

            Returns False if the Version Info File is not compliant or an exception is raised.
        '''

        try:

            content : str = self.__load_vinf_content(file_path)
            is_valid_file : bool = self.__is_vinf(content)
            
            if is_valid_file:
                
                self.__messages.append(_MessageCollectionVersionInfoFileVerifier.provided_vinf_compliant(file_path))           
                return True
            
            else:
                
                self.__messages.append(_MessageCollectionVersionInfoFileVerifier.provided_vinf_not_compliant(file_path))    
                return False
            
        except Exception as e:

                self.__messages.append(str(e))
                return False

# MAIN
if __name__ == "__main__":
    pass