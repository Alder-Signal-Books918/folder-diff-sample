# Folder Diff Sample

A free Python utility for a quick check after copying a folder. It reports missing paths, extra paths, and files whose byte counts differ. It only reads the folders. Requires Python 3.10 or later and uses the standard library.

To run the bundled example, download and extract [folder-diff-sample.zip](folder-diff-sample.zip), then open a terminal in the extracted `folder-diff-sample` directory.

```sh
python folder_diff.py example/source example/copy
```

The example reports `missing.txt` in the source only, `extra.txt` in the copy only, and different sizes for `report.txt`. Exit status 0 means the paths and sizes match, 1 means differences were found, and 2 means the scan failed. Symbolic links are skipped.

Files of equal size can contain different bytes. Use the full toolkit's SHA-256 Folder Compare utility when you need to verify file contents.

## From Alder Signal Books

- [IT Operations Toolkit](https://alder-signal-books.itch.io/it-operations-toolkit) includes SHA-256 folder comparison, checksum verification, log filtering, and a scheduled-job heartbeat checker.
- [IPv4 Subnetting Practice Workbook](https://payhip.com/b/wqm93) covers practice with IPv4 network addressing.
- [First-Line IT Troubleshooting](https://payhip.com/b/4xcp6) includes fictional help-desk cases and worked answers.

You may run and modify this free sample for your own work.

## Kindle editions

- [IPv4 Subnetting Practice Workbook](https://www.amazon.com/dp/B0HTKBRWDS)
- [First-Line IT Troubleshooting](https://www.amazon.com/dp/B0HTKBK2FZ)

Browse both workbooks on the [Kevin Mefford Books page](https://payhip.com/AlderSignalBooks/blog/news/kevin-mefford-books-alder-signal-books).

[Kevin Mefford Books catalog on GitHub Pages](https://alder-signal-books918.github.io/folder-diff-sample/)

## Choose a paid tool

- [Folder Compare ($9)](https://payhip.com/b/xKzCi) compares file contents by SHA-256.
- [Log Window ($9)](https://payhip.com/b/RbN0u) extracts timestamped log lines.
- [Checksum Audit ($9)](https://payhip.com/b/BQV4p) verifies file transfers with a saved manifest.
- [Local IT Utilities Bundle ($19)](https://payhip.com/b/opfXL) includes those three tools.
- [IT Operations Toolkit ($39)](https://payhip.com/b/dkg2B) adds scheduled-job heartbeat monitoring and an incident runbook.
