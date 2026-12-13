# Recovery artifacts

Start with [RetroPie customizations](../docs/RETROPIE_CUSTOMIZATIONS.md) and the [restoration procedure](../docs/RESTORE.md).

| Artifact | Purpose |
|---|---|
| [Capture catalog](capture-catalog.json) | Verified private archive hashes and explicit uncaptured groups; staging-restore results |
| [Customization inventory](customization-inventory.json) | Reviewed theme revisions/local additions, add-on revisions, menu settings and both system-definition sources, captured 2026-12-13 |
| [Package versions](package-versions.txt) | Installed Debian package names, versions and architecture |
| [Python 3 package versions](python3-package-versions.txt) | Installed pip package names/versions; dependency inventory, not a wheel archive |
| [Manual package list](manual-packages.txt) | APT manual-install marks; these do not establish who installed a package |
| [Local changes](local-changes.patch) | McAirpos mappings/Python 2 wrappers and Skyscraper video-conversion settings compared with their installed Git HEADs |
| [Capture tool](../tools/capture_recovery.py) | Private, grouped read-only SSH archives; no restoration operations |
| [Verifier](../tools/verify_recovery.py) | Archive SHA-256 and per-member verification without extraction |

The combined patch contains changes from two independent repositories. Apply the McAirpos section only in its matching checkout and the video-converter section only in that checkout, after checking their recorded revisions; it is not a patch against this repository.

Full themes, private configurations, source/game packages, BIOS and media belong in private recovery storage. Locate that storage through the development host's private Zanycade investigation notes. Archive validity is established by a completed receipt plus verification, never by a `.partial` filename or directory name. File capture does not establish bootable recovery.
