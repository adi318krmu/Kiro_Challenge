# Implementation Plan

- [ ] 1. Expand FILE_CATEGORIES dictionary with comprehensive file type mappings
  - Replace existing 5-category dictionary with 12+ categories
  - Include Images (raster, vector, raw formats), Videos, Audio (renamed from Music), Documents (text, spreadsheet, presentation), Archives, Code (languages, web, config), Applications (Windows, macOS, Linux), Ebooks, Fonts, Torrents, Disk_Images, 3D_Models
  - Use proper folder naming: underscores or capitalization for multi-word names (e.g., "Disk_Images", "3D_Models")
  - Rename "Others" to "Miscellaneous" for professionalism
  - Ensure all extensions are lowercase with leading dot
  - _Requirements: 1.1, 1.3, 1.4, 1.5, 2.2, 3.1, 3.2, 3.3, 4.1, 5.1, 6.1, 6.2, 6.3, 7.1, 8.1, 8.2, 8.3, 9.1, 9.2, 9.3, 10.1, 11.1_

- [ ]* 1.1 Write unit tests for FILE_CATEGORIES structure
  - Test minimum category count (at least 10)
  - Test specific extension presence in each category
  - Test folder naming conventions (no spaces)
  - Test that "Miscellaneous" is the default category name
  - _Requirements: 1.1, 2.2, 12.2_

- [ ]* 1.2 Write property test for extension uniqueness
  - **Feature: downloads-organizer-enhancement, Property 1: Extension uniqueness**
  - **Validates: Requirements 1.2**
  - Generate all extensions from FILE_CATEGORIES and verify each appears exactly once

- [ ]* 1.3 Write property test for category consistency
  - **Feature: downloads-organizer-enhancement, Property 2: Category consistency**
  - **Validates: Requirements 4.2, 5.2, 6.4, 7.2, 8.4, 9.4, 10.2, 11.2**
  - For each category, verify all its extensions map back to that category via get_category()

- [ ]* 1.4 Write property test for folder naming convention
  - **Feature: downloads-organizer-enhancement, Property 3: Folder naming convention**
  - **Validates: Requirements 2.2**
  - Verify all multi-word category names use underscores or proper capitalization (no spaces)

- [ ]* 1.5 Write property test for unrecognized extension handling
  - **Feature: downloads-organizer-enhancement, Property 4: Unrecognized extension handling**
  - **Validates: Requirements 12.1**
  - Generate random extensions not in FILE_CATEGORIES and verify all return "Miscellaneous"

- [ ] 2. Update get_category() function to return "Miscellaneous" instead of "Others"
  - Modify the default return value from "Others" to "Miscellaneous"
  - Ensure case-insensitive extension matching is preserved
  - _Requirements: 12.1, 12.2_

- [ ]* 2.1 Write unit tests for get_category() function
  - Test recognized extensions return correct category
  - Test unrecognized extensions return "Miscellaneous"
  - Test case-insensitive handling (.JPG, .jpg, .Jpg all work)
  - _Requirements: 1.2, 12.1_

- [ ] 3. Update organize_downloads() to use "Miscellaneous" folder name
  - Update the folder creation loop to use "Miscellaneous" instead of "Others"
  - Ensure all category folders are created before file processing
  - _Requirements: 12.2_

- [ ] 4. Checkpoint - Ensure all tests pass
  - Ensure all tests pass, ask the user if questions arise.
