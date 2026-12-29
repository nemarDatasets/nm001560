[![DOI](https://img.shields.io/badge/DOI-10.82901%2Fnemar.nm001560-blue)](https://doi.org/10.82901/nemar.nm001560)

# Replication Data for Gang Effects Study

This derivative contains 320 continuous FIF recordings of simultaneous MEG and EEG from 20 participants performing an auditory lexical decision task. Each participant completed 16 blocks.

## Source

David Gow (2024), *Replication Data for Gang Effects Study*, Harvard Dataverse, version 1.0.
[Dataset record](https://dataverse.harvard.edu/dataset.xhtml?persistentId=doi:10.7910/DVN/8FOV1J&version=1.0) · [DOI 10.7910/DVN/8FOV1J](https://doi.org/10.7910/DVN/8FOV1J). The source data are available under CC0-1.0.

Sorensen et al. (2024), [Neural representation of phonological wordform in temporal cortex](https://doi.org/10.3758/s13423-024-02511-6), describe the protocol and cite this deposit in their data availability statement.

## Scope and labels

The conversion covers the 320 electrophysiology recordings. The source MRI data, behavioral files and decoding code are outside this distribution. No separate trial timing tables are provided.

Each `sub-` directory groups 16 recordings with identical digitization metadata from one acquisition day. These 20 distinct groups match the participant and block counts reported in the paper. The scans tables omit acquisition timestamps, and the date in every recording header is replaced by the placeholder 2000-01-01. The `run-` numbers give chronological block order within each participant. The label `task-lexicaldecision` denotes the word versus nonword judgment. Participants listened to spoken stimuli and responded by keypress.

## Recording and processing

The study used a MEGIN Vectorview system with 306 MEG channels and 70 EEG channels referenced to a nose electrode. Each channel table also lists two EOG channels, one ECG channel and three trigger channels. The paper reports acquisition at 1,000 Hz with a 330 Hz low-pass filter. The deposited continuous signals retain the 1,000 Hz sampling rate. Their MEG channel metadata give cutoffs of 0.1 and 50 Hz, consistent with the paper's description of low-pass filtering before epoch extraction.

## Quality report

`derivatives/neuralreport/` holds an automated signal-quality report. Its basic check opens all 320 recordings and samples up to three short windows from each. Channels marked `bad` in the channel tables follow the bad-channel flags in the recording headers.

## Ethics

Sorensen et al., Methods, Participants

> Human participation was approved by the Human Subjects Review Board, and all procedures were conducted in compliance with the principles for ethical research established by the Declaration of Helsinki.

## Software and data standards

Appelhoff, S., Sanderson, M., Brooks, T., Vliet, M., Quentin, R., Holdgraf, C., Chaumon, M., Mikulan, E., Tavabi, K., Höchenberger, R., Welke, D., Brunner, C., Rockhill, A., Larson, E., Gramfort, A. and Jas, M. (2019). MNE-BIDS: Organizing electrophysiological data into the BIDS format and facilitating their analysis. Journal of Open Source Software 4: (1896). https://doi.org/10.21105/joss.01896

Niso, G., Gorgolewski, K. J., Bock, E., Brooks, T. L., Flandin, G., Gramfort, A., Henson, R. N., Jas, M., Litvak, V., Moreau, J., Oostenveld, R., Schoffelen, J., Tadel, F., Wexler, J., Baillet, S. (2018). MEG-BIDS, the brain imaging data structure extended to magnetoencephalography. Scientific Data, 5, 180110. https://doi.org/10.1038/sdata.2018.110

## Recording Parameters

Recordings are sampled at **1000 Hz** with **382 channels per recording**.
