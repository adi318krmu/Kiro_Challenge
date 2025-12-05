# Design Document

## Overview

This design enhances the existing downloads organizer by expanding file categorization from 5 categories to 12+ comprehensive categories, improving folder naming conventions, and maintaining backward compatibility with the existing codebase structure. The enhancement focuses on the FILE_CATEGORIES dictionary and related categorization logic while preserving the core organization workflow.

## Architecture

The system maintains its existing single-module architecture with the following components:

1. **Configuration Layer**: Expanded FILE_CATEGORIES dictionary with comprehensive file type mappings
2. **Categorization Engine**: The get_category() function that maps file extensions to categories
3. **Organization Engine**: The organize_downloads() function that orchestrates the file moving process
4. **Folder Management**: The create_folder() function for directory creation

The architecture remains unchanged to minimize risk and maintain simplicity.

## Components and Interfaces

### Enhanced FILE_CATEGORIES Dictionary

```python
FILE_CATEGORIES = {
    "Images": [...],           # Raster, vector, and raw image formats
    "Videos": [...],           # All common video formats
    "Audio": [...],            # Music and audio files (renamed from "Music")
    "Documents": [...],        # Text, spreadsheets, presentations
    "Archives": [...],         # Compressed files
    "Code": [...],             # Programming files, scripts, configs
    "Applications": [...],     # Executables and installers
    "Ebooks": [...],          # Digital book formats
    "Fonts": [...],           # Font files
    "Torrents": [...],        # Torrent files
    "Disk_Images": [...],     # ISO, IMG files
    "3D_Models": [...],       # 3D file formats
}
```

### Function Interfaces

All existing function signatures remain unchanged:

- `create_folder(folder_path: Path) -> None`
- `get_category(extension: str) -> str`
- `organize_downloads(downloads_path: Path) -> None`

## Data Models

### Category Mapping Structure

```python
{
    "Category_Name": [".ext1", ".ext2", ...],
    ...
}
```

**Constraints:**
- Category names use proper capitalization or underscores for multi-word names
- All extensions are lowercase strings starting with a dot
- Each extension appears in exactly one category
- The "Miscellaneous" category is implicit (returned for unrecognized extensions)

### File Extension Format

- Type: `str`
- Format: Lowercase with leading dot (e.g., ".pdf", ".jpg")
- Validation: Handled by `item.suffix` from pathlib

## Data Flow

1. User executes script
2. System iterates through files in downloads folder
3. For each file:
   - Extract extension using `item.suffix`
   - Call `get_category(extension)` to determine category
   - Create target folder if needed
   - Handle naming conflicts
   - Move file to target folder
4. System reports completion


## Correctness Properties

*A property is a characteristic or behavior that should hold true across all valid executions of a system-essentially, a formal statement about what the system should do. Properties serve as the bridge between human-readable specifications and machine-verifiable correctness guarantees.*

### Property Reflection

After analyzing all acceptance criteria, several properties can be consolidated:

- Requirements 4.2, 5.2, 6.4, 7.2, 8.4, 9.4, 10.2, and 11.2 all test the same concept: extensions within a category map to the same category name. These can be combined into one comprehensive property.
- Many "example" tests verify specific extensions are in specific categories. These are important for validation but are concrete examples rather than universal properties.

### Properties

Property 1: Extension uniqueness
*For any* file extension that appears in the FILE_CATEGORIES dictionary, that extension should appear in exactly one category's extension list.
**Validates: Requirements 1.2**

Property 2: Category consistency
*For any* category in FILE_CATEGORIES, all extensions in that category's list should map to the same category name when passed to get_category().
**Validates: Requirements 4.2, 5.2, 6.4, 7.2, 8.4, 9.4, 10.2, 11.2**

Property 3: Folder naming convention
*For any* category name in FILE_CATEGORIES, if the name contains multiple words, it should use either underscores or proper capitalization (no spaces).
**Validates: Requirements 2.2**

Property 4: Unrecognized extension handling
*For any* file extension that does not appear in any category's extension list, get_category() should return the same default miscellaneous category name.
**Validates: Requirements 12.1**

### Examples to Test

The following specific examples should be validated through unit tests:

- Requirement 1.1: FILE_CATEGORIES contains at least 10 categories
- Requirement 1.3: Programming extensions (.py, .js, etc.) map to "Code"
- Requirement 1.4: Executable extensions (.exe, .msi, etc.) map to "Applications"
- Requirement 1.5: Font extensions (.ttf, .otf, etc.) map to "Fonts"
- Requirement 3.1: Raster image formats are in Images category
- Requirement 3.2: Vector formats (svg) are in Images category
- Requirement 3.3: Raw photo formats are in Images category
- Requirement 4.1: Common video formats are recognized
- Requirement 5.1: Common audio formats are recognized
- Requirements 6.1, 6.2, 6.3: Document format subcategories are recognized
- Requirement 7.1: Common archive formats are recognized
- Requirements 8.1, 8.2, 8.3: Code file subcategories are recognized
- Requirements 9.1, 9.2, 9.3: Executable subcategories are recognized
- Requirement 10.1: Ebook formats are recognized
- Requirement 11.1: Font formats are recognized
- Requirement 12.2: Miscellaneous category has appropriate name

## Error Handling

The existing error handling is minimal but adequate for this enhancement:

1. **Missing Downloads Folder**: System prints error message and returns gracefully
2. **File Conflicts**: System appends counter to filename to avoid overwriting
3. **Permission Errors**: Will raise exception (existing behavior maintained)

No additional error handling is required for the categorization enhancement since:
- Dictionary lookups are safe (default return value handles missing keys)
- File extension extraction via pathlib is robust
- Category folder creation is idempotent

## Testing Strategy

### Unit Testing

Unit tests will verify:
- Minimum category count (at least 10 categories)
- Specific extension mappings for each category
- Proper handling of case-insensitive extensions
- Default category for unrecognized extensions
- Folder naming conventions (no spaces in multi-word names)
- Specific format coverage (all listed formats in requirements)

Test framework: Python's built-in `unittest` or `pytest`

### Property-Based Testing

Property-based tests will verify universal behaviors across all inputs using the `hypothesis` library:

- **Property 1**: No extension appears in multiple categories (uniqueness)
- **Property 2**: All extensions within a category map to that category (consistency)
- **Property 3**: Multi-word category names follow naming convention (no spaces)
- **Property 4**: All unrecognized extensions map to same default category (consistency)

Each property-based test will:
- Run a minimum of 100 iterations
- Be tagged with format: `**Feature: downloads-organizer-enhancement, Property {number}: {property_text}**`
- Reference the corresponding correctness property from this design document

### Test Organization

```
tests/
  test_categorization.py       # Unit tests for specific examples
  test_properties.py           # Property-based tests
```

### Testing Approach

1. Write unit tests for specific extension mappings
2. Implement property-based tests for universal properties
3. Run tests after implementation
4. Verify all requirements are covered

## Implementation Notes

### Backward Compatibility

- Existing "Music" category will be renamed to "Audio" for clarity
- "Others" category will be renamed to "Miscellaneous" for professionalism
- All existing functionality remains unchanged

### Extension Coverage

The enhanced categorization will include:
- **Images**: 12+ formats (raster, vector, raw)
- **Videos**: 7+ formats
- **Audio**: 7+ formats (renamed from Music)
- **Documents**: 15+ formats (text, spreadsheet, presentation)
- **Archives**: 7+ formats
- **Code**: 25+ formats (languages, web, config)
- **Applications**: 8+ formats (Windows, macOS, Linux)
- **Ebooks**: 3+ formats
- **Fonts**: 4+ formats
- **Torrents**: 1 format (.torrent)
- **Disk_Images**: 2+ formats (.iso, .img)
- **3D_Models**: 5+ formats (.obj, .fbx, .stl, .blend, .dae)

### Performance Considerations

- Dictionary lookup remains O(1) for category determination
- Linear scan through categories for extension matching remains acceptable (small dataset)
- No performance degradation expected from expanded categories

## Future Enhancements

Potential future improvements (out of scope for this enhancement):
- User-configurable categories via config file
- Date-based sub-organization within categories
- Duplicate file detection
- Undo functionality
- Dry-run mode
- Logging to file
