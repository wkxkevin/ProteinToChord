from Bio.Data.IUPACData import protein_letters_1to3
from music21 import harmony, stream, meter, tempo

# Chord names updated to music21 format:
#   Bb -> B-  |  Eb -> E-  |  Fmaj6 -> F6  |  Ebm7b5 -> E-m7b5
AMINO_ACID_CHORDS = {
    "Ala": "Amaj7",
    "Arg": "Cmin7",
    "Asn": "B-maj7",
    "Asp": "Dmaj7",
    "Cys": "Amaj",
    "Glu": "Gmaj7",
    "Gln": "F6",
    "Gly": "Edim",
    "His": "F#sus2",
    "Ile": "A#dim7",
    "Leu": "Adim7",
    "Lys": "Bmaj7",
    "Met": "Ddom7",
    "Phe": "Bsus4",
    "Pro": "E-m7b5",
    "Ser": "Gmin6",
    "Thr": "Emaj",
    "Trp": "Daug",
    "Tyr": "Bsus2",
    "Val": "A#aug7",
}

# --- Translate DNA ---
protein = open("protein.txt").read().strip().upper().replace("\n", "")
chords = [AMINO_ACID_CHORDS[protein_letters_1to3[aa]] for aa in protein]

print(f"Protein ({len(protein)} amino acids): {[protein_letters_1to3[aa] for aa in protein]}")
print(f"Chords: {chords}")

# --- Build MusicXML score ---
score = stream.Score()
part = stream.Part()
part.append(meter.TimeSignature('4/4'))
part.append(tempo.MetronomeMark(number=80))

# Pack chords into measures of 4
for i in range(0, len(chords), 4):
    measure = stream.Measure(number=i // 4 + 1)
    for chord_name in chords[i:i+4]:
        cs = harmony.ChordSymbol(chord_name)
        cs.writeAsChord = True       # write as actual notes, not just a symbol
        cs.duration.quarterLength = 1.0
        measure.append(cs)
    part.append(measure)

score.append(part)
score.write('musicxml', fp='output.xml')
print("Saved to output.xml — open with MuseScore!")