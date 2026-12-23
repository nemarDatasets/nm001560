# The 320 block labels are 20 participants x 16 blocks

**Claim.** Each `sub-*` label of nm001560 is one block, not a participant. Labels sub-(16k+1) to sub-(16k+16) share one digitisation and one acquisition date, and no two groups share either: 20 groups of 16 blocks, matching the paper's 20 participants and 16 blocks. `participants.tsv` `participant` numbers the groups 1-20 in label order.

**Source.**
- nm001560 `main` b688ebe1a3ec8a3a845f1fdd0415d45448375643: every `sub-*/meg/*_coordsystem.json` (`HeadCoilCoordinates`, `AnatomicalLandmarkCoordinates`: nasion, preauricular points and the 4 HPI coils), every `sub-*/sub-*_scans.tsv` (`acq_time`) and the git-annex key of every `.fif`. No annexed content was read. Read at PR commit 0bb0b80 (`participants.tsv` with the new column; the PR changes no other file read here).
- Sorensen et al. 2024, Psychon Bull Rev, https://doi.org/10.3758/s13423-024-02511-6 (open access, PMC11680662), Methods: "Twenty subjects (14 female) ... participated"; "Stimuli were presented in 16 blocks"; "Prior to the testing, the locations of anatomical landmarks (nasion, and left and right preauricular points), four head-position indicator (HPI) coils, the EEG electrodes, and over 100 additional surface points on the scalp were digitized".
- Harvard Dataverse 10.7910/DVN/8FOV1J (the deposit named in `SourceDatasets`) answered HTTP 403 on 2026-12-23 and was not read; the authors' participant numbers are therefore not known.

**Method** (`2026-12-23_participant-mapping.py`, pandas).
- Digitisation of a label: its `HeadCoilCoordinates` and `AnatomicalLandmarkCoordinates`, compared exactly (canonical JSON). Acquisition date: the date part of `acq_time`.
- Labels grouped by digitisation; for each group, the number of acquisition dates, and for each date the number of digitisations; whether each group is 16 consecutive labels; `participants.tsv` `participant` vs the group number.
- Only counts and label ranges are printed (no coordinates, dates or signal values).

**Result** (script output):

```
nm001560 HEAD: 0bb0b80798f85e4972f171c30e41f5c8ecab0573 | origin/main: b688ebe1a3ec8a3a845f1fdd0415d45448375643
labels 320, distinct .fif annex keys 320, distinct acquisition times 320
distinct digitisations 20, distinct acquisition dates 20
digitisations spanning one date: 20/20; dates with one digitisation: 20/20
groups of 16 consecutive labels sub-(16k+1)..sub-(16k+16): 20/20
participants.tsv participant = digitisation group (numbered in label order): 320/320

| participant | labels | blocks | acquisition dates | digitisations | acquisition times |
|---|---|---|---|---|---|
| 1 | sub-001..sub-016 | 16 | 1 | 1 | 16 |
| 2 | sub-017..sub-032 | 16 | 1 | 1 | 16 |
| 3 | sub-033..sub-048 | 16 | 1 | 1 | 16 |
| 4 | sub-049..sub-064 | 16 | 1 | 1 | 16 |
| 5 | sub-065..sub-080 | 16 | 1 | 1 | 16 |
| 6 | sub-081..sub-096 | 16 | 1 | 1 | 16 |
| 7 | sub-097..sub-112 | 16 | 1 | 1 | 16 |
| 8 | sub-113..sub-128 | 16 | 1 | 1 | 16 |
| 9 | sub-129..sub-144 | 16 | 1 | 1 | 16 |
| 10 | sub-145..sub-160 | 16 | 1 | 1 | 16 |
| 11 | sub-161..sub-176 | 16 | 1 | 1 | 16 |
| 12 | sub-177..sub-192 | 16 | 1 | 1 | 16 |
| 13 | sub-193..sub-208 | 16 | 1 | 1 | 16 |
| 14 | sub-209..sub-224 | 16 | 1 | 1 | 16 |
| 15 | sub-225..sub-240 | 16 | 1 | 1 | 16 |
| 16 | sub-241..sub-256 | 16 | 1 | 1 | 16 |
| 17 | sub-257..sub-272 | 16 | 1 | 1 | 16 |
| 18 | sub-273..sub-288 | 16 | 1 | 1 | 16 |
| 19 | sub-289..sub-304 | 16 | 1 | 1 | 16 |
| 20 | sub-305..sub-320 | 16 | 1 | 1 | 16 |
```

**Coverage.** 320 of 320 labels: 320 `coordsystem.json`, 320 `scans.tsv`, 320 `.fif` annex keys.
