# Example design brief

## Task

Add a way to create a new Lentivector record directly from a Sheetbase sheet.

## Brief

**User:** Scientist editing a sheet  
**Job:** Enter experimental data and create missing domain records without leaving the sheet  
**Object:** Lentivector record represented by a row  
**Context:** User is already editing a sheet containing Lentivector-backed columns  
**Desired outcome:** New valid record exists and the current sheet row is linked to it  
**Primary action:** Add/commit row  
**Consequence:** Creates a Lentivector record using the active schema  
**Success signal:** Row leaves draft state, receives a persistent record identity, and validation clears  
**Non-goals:** Full schema editing; bulk import redesign  
**Permissions:** Only roles allowed to create Lentivector records see/enable commit  
**Reversibility:** Follow the product's record deletion/archival policy; do not imply undo if unsupported  
**Reachable states:** draft, incomplete, validation error, saving, saved, permission-limited, save failure  
**Open decisions:** Whether record creation happens per-row or as an explicit commit action for multiple draft rows

## Composition

Use the existing Sheet workbench.

Do not open a separate record-creation page for the normal happy path.

Keep schema guidance and advanced provenance in the inspector rather than expanding every row vertically.
