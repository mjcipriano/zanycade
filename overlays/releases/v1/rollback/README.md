# Release v1 rollback records

`receipt.json` records each override's original path, existence, mode and before/after hashes. Files `0`, `1` and `2` preserve its original bytes in that order. **Entry 1 did not exist before installation:** its empty snapshot does not mean that an empty override should be restored. The installer restores that state by removing the newly created file, after checking for later changes.

The live cabinet backup directory is recorded in the receipt. Use `tools/install_overlay_release.py --restore BACKUP_DIRECTORY` on the cabinet for an authorized rollback. Restoration leaves the original bezel art and versioned release images in place. Physical testing of v1 is pending.
