# GLOBAL MODULES
import unittest
from parameterized import parameterized
from typing import Tuple
from unittest.mock import mock_open, patch

# LOCAL MODULES
import sys, os
sys.path.append(os.path.dirname(__file__).replace('tests', 'src'))
from nwversioninfofiles import VersionInfoFileCreator, VersionInfoFileWriter, VersionInfoFileVerifier

# SUPPORT METHODS
# TEST CLASSES
class VersionInfoFileCreatorTestCase(unittest.TestCase):

    def setUp(self):
        self.vinf_creator : VersionInfoFileCreator = VersionInfoFileCreator()
    def test_createtemplate_shouldreturnexpectedstring_wheninvoked(self) -> None:

        # Arrange
        expected : str = (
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

        # Act
        actual : str = self.vinf_creator._VersionInfoFileCreator__create_template() # type: ignore

        # Assert
        self.assertEqual(expected, actual)
    
    @parameterized.expand([
        ("2.3.14.4355", (2, 3, 14, 4355)),
        ("1.0.0.0", (1, 0, 0, 0)),
        ("10.20.30.40", (10, 20, 30, 40)),
        ("2.3.14", (2, 3, 14, 0)),
        ("1.0.0", (1, 0, 0, 0)),
        ("10.20.30", (10, 20, 30, 0))
    ])
    def test_tokenize_shouldreturnexpectedtuple_wheninvoked(self, file_version : str, expected : Tuple[int, int, int, int]) -> None:

        # Arrange
        # Act
        actual : Tuple[int, int, int, int] = self.vinf_creator._VersionInfoFileCreator__tokenize(file_version = file_version)  # type: ignore

        # Assert
        self.assertEqual(expected, actual)    
    
    @parameterized.expand([
        ("2.3", "The provided 'file_version' ('2.3') is invalid. Supported formats: '2.3.14' or '2.3.14.4355'."),
        ("1", "The provided 'file_version' ('1') is invalid. Supported formats: '2.3.14' or '2.3.14.4355'."),
        ("", "The provided 'file_version' ('') is invalid. Supported formats: '2.3.14' or '2.3.14.4355'."),
        ("1.2.3.4.5", "The provided 'file_version' ('1.2.3.4.5') is invalid. Supported formats: '2.3.14' or '2.3.14.4355'."),
    ])
    def test_tokenize_shouldraiseexception_wheninvalidfileversion(self, file_version : str, expected : str) -> None:

        with self.assertRaises(ValueError) as context:

            # Act
            self.vinf_creator._VersionInfoFileCreator__tokenize(file_version = file_version)  # type: ignore

            # Assert
            self.assertEqual(expected, str(context.exception))
    
    def test_create_shouldreturnexpectedstring_wheninvoked(self) -> None:

        # Arrange
        company_name : str = "numbworks"
        file_description : str = "An app that does something."
        file_version : str = "1.0.0"
        legal_copyright : str = "numbworks"
        original_filename : str = "app.exe"
        product_name : str = "app"

        expected_strings : list[str] = [
            "filevers=(1, 0, 0, 0)",
            "prodvers=(1, 0, 0, 0)",
            "'CompanyName', 'numbworks'",
            "'FileDescription', 'An app that does something.'",
            "'FileVersion', '1.0.0'",
            "'LegalCopyright', 'numbworks'",
            "'OriginalFilename', 'app.exe'",
            "'ProductName', 'app'"
        ]

        # Act
        actual : str = self.vinf_creator.create(
            company_name = company_name,
            file_description = file_description,
            file_version = file_version,
            legal_copyright = legal_copyright,
            original_filename = original_filename,
            product_name = product_name
        )

        # Assert
        for expected_string in expected_strings:
            self.assertIn(expected_string, actual)
class VersionInfoFileWriterTestCase(unittest.TestCase):

    def test_write_shouldreturntrueandaddsuccessmessage_whensuccessful(self) -> None:

        # Arrange
        content : str = "VSVersionInfo(...)"
        output_path : str = "test_folder/version_info_file.txt"
        expected_status : bool = True
        expected_message : str = "The provided Version Info File ('test_folder/version_info_file.txt') has been successfully written to disk."

        with patch("os.makedirs") as mocked_makedirs, \
             patch("builtins.open", mock_open()) as mocked_open:

            # Act            
            vinf_writer : VersionInfoFileWriter = VersionInfoFileWriter()
            actual : bool = vinf_writer.write(content = content, output_path = output_path)

            # Assert
            self.assertEqual(expected_status, actual)
            self.assertEqual(expected_message, vinf_writer.messages[0])
            mocked_makedirs.assert_called_once_with(os.path.dirname(os.path.abspath(output_path)), exist_ok = True)
            mocked_open.assert_called_once_with(output_path, 'w', encoding = 'utf-8')
            mocked_open().write.assert_called_once_with(content)
    def test_write_shouldreturnfalseandadderrormessage_whenoserroroccurs(self) -> None:

        # Arrange
        content : str = "Test content"
        output_path : str = "test_folder/version_info_file.txt"
        exception : OSError = OSError("Permission denied")
        expected_status : bool = False
        expected_message : str = "The provided Version Info File ('test_folder/version_info_file.txt') has not been written to disk ('Permission denied')."

        with patch("os.makedirs", side_effect = exception):

            # Act            
            vinf_writer : VersionInfoFileWriter = VersionInfoFileWriter()
            actual : bool = vinf_writer.write(content = content, output_path = output_path)

            # Assert
            self.assertEqual(expected_status, actual)
            self.assertEqual(expected_message, vinf_writer.messages[0])
class VersionInfoFileVerifierTestCase(unittest.TestCase):

    def setUp(self) -> None:
        self.vinf_verifier : VersionInfoFileVerifier = VersionInfoFileVerifier()

    def test_loadvinfcontent_shouldreturnexpectedstring_wheninvoked(self) -> None:

        # Arrange
        file_path : str = "test_folder/version_info_file.txt"
        file_content : str = "VSVersionInfo(...)"
        expected : str = file_content

        with patch("builtins.open", mock_open(read_data = file_content.encode('utf-8'))):

            # Act
            actual : str = self.vinf_verifier._VersionInfoFileVerifier__load_vinf_content(file_path = file_path)  # type: ignore

            # Assert
            self.assertEqual(expected, actual)

    @parameterized.expand([
        ("VSVersionInfo()", True),
        ("InvalidContent", False),
        ("", False)
    ])
    def test_isvinf_shouldreturnexpectedboolean_wheninvoked(self, content : str, expected : bool) -> None:

        # Arrange
        # Act
        actual : bool = self.vinf_verifier._VersionInfoFileVerifier__is_vinf(content = content)  # type: ignore

        # Assert
        self.assertEqual(expected, actual)

    def test_tryverify_shouldreturntrueandaddsuccessmessage_whenonwindowsandfilecompliant(self) -> None:

        # Arrange
        file_path : str = "test_folder/version_info_file.txt"      
        expected_status : bool = True
        expected_message : str = "The provided Version Info File ('test_folder/version_info_file.txt') is compliant."

        with patch.object(self.vinf_verifier, "_VersionInfoFileVerifier__is_windows", return_value = True), \
             patch.object(self.vinf_verifier, "_VersionInfoFileVerifier__load_vinf_content", return_value = "VSVersionInfo()"), \
             patch.object(self.vinf_verifier, "_VersionInfoFileVerifier__is_vinf", return_value = True):

            # Act            
            actual : bool = self.vinf_verifier.try_verify(file_path = file_path)

            # Assert
            self.assertEqual(expected_status, actual)
            self.assertEqual(self.vinf_verifier.messages[0], expected_message)
    def test_tryverify_shouldreturnfalseandadderrormessage_whenonwindowsandfilenotcompliant(self) -> None:

        # Arrange
        file_path : str = "test_folder/version_info_file.txt"      
        expected_status : bool = False
        expected_message : str = "The provided Version Info File ('test_folder/version_info_file.txt') is not compliant."

        with patch.object(self.vinf_verifier, "_VersionInfoFileVerifier__is_windows", return_value = True), \
             patch.object(self.vinf_verifier, "_VersionInfoFileVerifier__load_vinf_content", return_value = "InvalidContent"), \
             patch.object(self.vinf_verifier, "_VersionInfoFileVerifier__is_vinf", return_value = False):

            # Act
            actual : bool = self.vinf_verifier.try_verify(file_path = file_path)

            # Assert
            self.assertEqual(expected_status, actual)
            self.assertEqual(self.vinf_verifier.messages[0], expected_message)
    def test_tryverify_shouldreturnfalseandaddmessage_whennotonwindows(self) -> None:

        # Arrange
        file_path : str = "test/version_info.txt"      
        vinf_verifier : VersionInfoFileVerifier = VersionInfoFileVerifier()

        expected_status : bool = False
        expected_message : str = "This library is not running on Windows, the verification is not possible."

        with patch.object(vinf_verifier, "_VersionInfoFileVerifier__is_windows", return_value = False):

            # Act
            actual : bool = vinf_verifier.try_verify(file_path = file_path)

            # Assert
            self.assertEqual(expected_status, actual)
            self.assertEqual(vinf_verifier.messages[0], expected_message)

# MAIN
if __name__ == "__main__":
    result = unittest.main(argv=[''], verbosity=3, exit=False)