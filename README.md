# Bihar polling station photographs

The station lists and photo submissions have different coverage. At revision
`aacb42a`, 38 district station tables span 243 assembly constituencies.
The 37 photo-link tables span 224 constituencies and omit district 8.
Of 90,570 submissions, 90,567 carry a 2020 timestamp, one a 2022 timestamp
and two a 2025 timestamp. Submission dates do not establish when a photograph
was taken or what a station looked like in 2025.

The two links per submission give 181,140 distinct Drive IDs. The repository
tracks 629 files from five constituencies, with 179 distinct byte sequences.
Reproduce the file and content counts from Git without downloading anything.

```sh
git ls-tree -r aacb42a photos | wc -l
git ls-tree -r aacb42a photos | awk '{print $3}' | sort -u | wc -l
```

Keep the original submission and photo role when matching a filename to a
link by Drive ID. Several stations can share a building, and an image can be
reused. Neither a file count nor a count of distinct images measures buildings.

`download_photos.py` counts link tasks. It skips existing nonempty paths
without checking the content. Run `python3 -B -m unittest` for offline retry
tests. The tests make no network requests.
