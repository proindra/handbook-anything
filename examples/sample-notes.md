# Example: learning database normalization

Original sample input: A student table repeats course titles. First normal form requires atomic values. Second normal form removes partial dependencies on a candidate key; third normal form addresses transitive dependencies subject to its formal conditions.

Suggested handbook organization:
1. Why repeated data causes update anomalies.
2. First normal form and atomic values.
3. Second normal form and composite-key dependencies.
4. Third normal form and transitive dependencies.

Revision map: redundancy → update anomalies; composite key → partial dependency → 2NF; non-key dependency chain → check 3NF. Include a worked table decomposition and verify it against the formal normal-form definitions. This is a planning example, not a rendered PDF.
