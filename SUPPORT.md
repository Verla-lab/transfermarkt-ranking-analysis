# Troubleshooting

Run commands from the extracted repository root with Python 3.12. No install step.
Choose a new output path. If interrupted during file writing, discard the incomplete directory.
Compare your keys against examples/input.json. This is a normalized schema, not an official feed.
Only use a complete, reviewed snapshot; never relabel a blocked capture as complete.
Use a single EUR ranking beginning at 1. Confirm ties across the page boundary; a top-N label means rank, not a row limit. Invalid ranks, conflicting identifiers, absent valuations and mixed currencies stop the report.
