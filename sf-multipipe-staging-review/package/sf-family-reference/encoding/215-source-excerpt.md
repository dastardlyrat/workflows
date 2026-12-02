# Editor, transcription and encoding

Sanitized derivative of a supplied secondary reconstruction, lines 215–253. This is secondary reconstruction, not independently verified primary authority.

```text
8. Editor, transcription and encoding family
Source: DATE_WITHHELD, with recovered material dated DATE_WITHHELD.
Identifier	Status	Recovered purpose
sf-NewEditor	Superseded	Earlier editor designation
sf-BaseEditor	User-established	Base editor architecture
sf-NullEditor	User-established	Structural null encoding
sf-NullTranscribe	Recovered	Associated transcription mechanism
sf-CodePage16	Recovered	Associated encoding architecture

The explicit renaming was:
sf-NewEditor -> sf-BaseEditor


Two distinct encoding systems
The recovered conversations differentiate whitespace encoding from structural null encoding.
Whitespace encoding

Extensible registry of whitespace identities and run encodings.


Structural null encoding

Evenly sized, comparatively large null blocks encoding file type and structure.



Additional recovered technical material:
Property	Recovered value
Whitespace registry	25 identifiers in the v0.2 proposal
Registry growth	Append-only
P5 stride	32
Future expansion	P6/P7 profiles proposed
Structural null blocks	256-bit through 4K
Typed atoms	64-bit
File boundary regions	64 KiB

The original units associated with the upper 4K structural-null block size require verification. I have not normalized them into bits or bytes.

The complete relationships between sf-NullTranscribe, sf-CodePage16, the typed atoms and the editor architecture remain incompletely recovered.
```
