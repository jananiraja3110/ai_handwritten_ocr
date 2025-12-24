from spellchecker import SpellChecker

spell = SpellChecker()

def spell_correct_lines(lines):
    corrected_lines = []

    for line in lines:
        words = line.split()
        new_words = []

        for word in words:
            if word.isalpha() and len(word) > 2:
                corrected = spell.correction(word)
                new_words.append(corrected if corrected else word)
            else:
                new_words.append(word)

        corrected_lines.append(" ".join(new_words))

    return corrected_lines
