# Measurement protocol and caveats

## Functional size (COSMIC ISO/IEC 19761)
The FP inventory and data groups follow Course 2, pages 54–55 (slides 107–108). One Entry, eXit, Read or Write movement counts as one CFP. Read and Write are counted only where persistent data is read/written. The workbook records the proposed movements per FP; the movement mapping is a manual interpretation of the abbreviated FP names and the course data groups and must be confirmed against the instructor's complete FUR.

## Internal size (course extension)
The course defines a CMP as one data attribute manipulated in a code node and asks for CFG-based counting across instruction, decision and loop structures. The CMP min/max values in the workbook are preliminary ChatGPT estimates, not verified CFG measurements. Generate and inspect CFGs for each Python/React implementation and recount the manipulated attributes at each node before submission.

## Analysability (ISO/IEC 25023)
- SLC = number of required log events actually recorded / number of required log events.
- DFS = number of required diagnostic functions implemented / number of diagnostic functions required.
- DFE = number of implemented diagnostic functions useful for root-cause analysis / number of diagnostic functions implemented.
The code provides a shared event logger for success, failure and unexpected-error paths. The workbook's SLC entries are based on this implementation pattern. DFS/DFE values are static code-review estimates based on the diagnostic checks present in each FP; they should be validated with tests. The course's CMP/CFP adaptations are separate experimental indicators, not unchanged ISO/IEC 25023 measures; blank adapted columns are intentionally not fabricated.

## Code smells / ISO/IEC 5055
The code-smell count and density fields are left blank because a fixed-version static-analysis run and manual review have not been performed in this environment. The course explicitly warns that generic linter alerts are not automatically ISO/IEC 5055 weaknesses. After analysis, calculate:
- density per KLOC = smell occurrences / LOC * 1000
- density per CFP = smell occurrences / CFP
- density per CMP = smell occurrences / CMP
Record tool version, configuration, enabled rules and false-positive review.
