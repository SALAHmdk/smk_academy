package com.smktech.livareo.domain.parsing

import com.google.common.truth.Truth.assertThat
import com.smktech.livareo.domain.model.Priority
import com.smktech.livareo.domain.model.SequenceConstraint
import com.smktech.livareo.domain.model.TimeWindowKind
import org.junit.Test
import java.io.ByteArrayInputStream

class FrenchTextTest {
    @Test fun numberWords() {
        assertThat(FrenchText.wordsToNumber("vingt-cinq")).isEqualTo(25)
        assertThat(FrenchText.wordsToNumber("quatre-vingt-dix-sept")).isEqualTo(97)
        assertThat(FrenchText.wordsToNumber("quatre-vingts")).isEqualTo(80)
        assertThat(FrenchText.wordsToNumber("soixante et onze")).isEqualTo(71)
        assertThat(FrenchText.wordsToNumber("cent douze")).isEqualTo(112)
        assertThat(FrenchText.wordsToNumber("deux mille vingt-six")).isEqualTo(2026)
    }

    @Test fun canonicalExpandsAbbreviations() {
        assertThat(FrenchText.canonical("12 Av. de la République")).isEqualTo(FrenchText.canonical("12 avenue de la republique"))
        assertThat(FrenchText.stripAccents("Élysée")).isEqualTo("Elysee")
    }
}

class VoiceCommandParserTest {
    private fun stop(text: String): StopDraft {
        val c = VoiceCommandParser.parse(text)
        assertThat(c).isInstanceOf(VoiceCommand.AddStop::class.java)
        return (c as VoiceCommand.AddStop).draft
    }

    @Test fun specExample() {
        val d = stop("Ajoute 25 rue de la République à Montreuil, livraison avant 11 heures, deux colis.")
        assertThat(d.houseNumber).isEqualTo("25")
        assertThat(d.street!!.lowercase()).contains("république")
        assertThat(d.city).isEqualTo("Montreuil")
        assertThat(d.windowKind).isEqualTo(TimeWindowKind.BEFORE)
        assertThat(d.windowEndMin).isEqualTo(11 * 60)
        assertThat(d.parcelCount).isEqualTo(2)
    }

    @Test fun windowsAndPriorities() {
        val d = stop("Ajoute 8 avenue Jean Jaurès 93100 Montreuil entre 14 heures et 16 heures trente, urgent")
        assertThat(d.postcode).isEqualTo("93100")
        assertThat(d.windowStartMin).isEqualTo(14 * 60)
        assertThat(d.windowEndMin).isEqualTo(16 * 60 + 30)
        assertThat(d.priority).isEqualTo(Priority.URGENT)

        val soft = stop("Ajoute 3 rue Victor Hugo à Paris, après 15 heures de préférence")
        assertThat(soft.windowStartMin).isEqualTo(15 * 60)
        assertThat(soft.windowHard).isFalse()
    }

    @Test fun accessDetailsAndSequence() {
        val d = stop("Ajoute douze rue des Lilas à Lyon, bâtiment B, troisième étage, code 4521, à livrer en dernier")
        assertThat(d.houseNumber).isEqualTo("12")
        assertThat(d.building).isEqualTo("B")
        assertThat(d.floor).isEqualTo("3")
        assertThat(d.accessCode).isEqualTo("4521")
        assertThat(d.sequence).isEqualTo(SequenceConstraint.LAST)
    }

    @Test fun commands() {
        assertThat(VoiceCommandParser.parse("prochaine livraison")).isEqualTo(VoiceCommand.NextDelivery)
        assertThat(VoiceCommandParser.parse("Combien de livraisons restantes ?")).isEqualTo(VoiceCommand.RemainingCount)
        assertThat(VoiceCommandParser.parse("répète l'adresse")).isEqualTo(VoiceCommand.RepeatAddress)
        assertThat(VoiceCommandParser.parse("réoptimise la tournée")).isEqualTo(VoiceCommand.Reoptimize)
        assertThat(VoiceCommandParser.parse("bonjour")).isInstanceOf(VoiceCommand.Unknown::class.java)
    }

    @Test fun neverInventsMissingCity() {
        val d = stop("Ajoute 25 rue de la Gare")
        assertThat(d.city).isNull()
        assertThat(d.postcode).isNull()
        assertThat(d.addressQuery).ignoringCase().isEqualTo("25 rue de la Gare")
    }
}

class AddressExtractorTest {
    private val label = """
        EXPÉDITEUR : Boutique Exemple
        10 rue du Commerce
        75015 PARIS
        DESTINATAIRE
        Mme Claire Martin
        42 bis avenue des Tilleuls
        69003 LYON
        Tél : 06 12 34 56 78
        Réf : FR123456789FR
    """.trimIndent()

    @Test fun separatesSenderAndRecipient() {
        val found = AddressExtractor.extract(label)
        val recipient = found.single { !it.isSender }
        assertThat(recipient.draft.postcode).isEqualTo("69003")
        assertThat(recipient.draft.city!!.uppercase()).isEqualTo("LYON")
        assertThat(recipient.draft.houseNumber!!.lowercase()).startsWith("42")
        assertThat(recipient.draft.phone!!.filter { it.isDigit() }).isEqualTo("0612345678")
        assertThat(recipient.draft.parcelRef).isEqualTo("FR123456789FR")
        assertThat(found.any { it.isSender && it.draft.postcode == "75015" }).isTrue()
    }

    @Test fun fixesOcrDigitsButFlagsThem() {
        val found = AddressExtractor.extract("5 rue Pasteur\n92l00 BOULOGNE")
        val d = found.single().draft
        assertThat(d.postcode).isEqualTo("92100")
        assertThat(d.uncertainties).isNotEmpty()
    }

    @Test fun multipleAddressesInList() {
        val found = AddressExtractor.extract("1 rue A\n75001 Paris\n\n2 boulevard B\n13001 Marseille\n\n3 place C\n33000 Bordeaux")
        assertThat(found.map { it.draft.postcode }).containsExactly("75001", "13001", "33000").inOrder()
    }

    @Test fun noAddressNoInvention() {
        assertThat(AddressExtractor.extract("Fragile - manipuler avec soin\nPoids 2 kg")).isEmpty()
    }
}

class TabularTest {
    @Test fun csvSemicolonQuotesAndBom() {
        val text = "\uFEFFNom;Adresse;Code postal;Ville;Colis\n\"Dupont; SARL\";\"12 rue \"\"Haute\"\"\";75001;Paris;2\nMartin;3 rue Basse;69001;Lyon;1\n"
        val t = CsvParser.parse(text)
        assertThat(t.headers).containsExactly("Nom", "Adresse", "Code postal", "Ville", "Colis").inOrder()
        assertThat(t.rows).hasSize(2)
        assertThat(t.rows[0][0]).isEqualTo("Dupont; SARL")
        assertThat(t.rows[0][1]).isEqualTo("12 rue \"Haute\"")
        val again = CsvParser.parse(CsvParser.write(t))
        assertThat(again.rows).isEqualTo(t.rows)
    }

    @Test fun csvCommaDetected() {
        assertThat(CsvParser.detectDelimiter("a,b,c\n1,2,3")).isEqualTo(',')
        assertThat(CsvParser.detectDelimiter("a;b;c\n1;2;3")).isEqualTo(';')
    }

    @Test fun xlsxRoundTrip() {
        val t = Table(listOf("Nom", "Adresse", "Colis"), listOf(listOf("Élodie & Cie", "5 rue <Test>", "3"), listOf("Bob", "", "1")))
        val back = Xlsx.read(ByteArrayInputStream(Xlsx.toBytes(t)))
        assertThat(back.headers).isEqualTo(t.headers)
        assertThat(back.rows[0]).isEqualTo(t.rows[0])
        assertThat(back.rows[1][0]).isEqualTo("Bob")
    }

    @Test fun guessesColumns() {
        val g = ImportField.guess(listOf("Client", "Adresse", "CP", "Ville", "Téléphone", "Nb colis", "Heure limite", "Divers"))
        assertThat(g).containsExactly(
            ImportField.NAME, ImportField.ADDRESS, ImportField.POSTCODE, ImportField.CITY, ImportField.PHONE,
            ImportField.PARCEL_COUNT, ImportField.WINDOW_END, ImportField.IGNORE,
        ).inOrder()
    }

    @Test fun templateIsLabelledFictitious() {
        assertThat(ImportTemplate.table.rows.flatten().joinToString(" ")).contains("EXEMPLE FICTIF")
    }
}

class DuplicatesTest {
    @Test fun sameParcelRefIsFlagged() {
        val g = DuplicateDetector.detect(listOf(
            DuplicateCandidate("a", "Martin", "1 rue A Paris", "XY1"),
            DuplicateCandidate("b", "Martin", "1 rue A Paris", "xy1"),
        ))
        assertThat(g.single().kind).isEqualTo(DuplicateKind.SAME_PARCEL)
    }

    @Test fun distinctParcelsSameAddressAreKept() {
        val g = DuplicateDetector.detect(listOf(
            DuplicateCandidate("a", "Martin", "1 rue A Paris", "P1"),
            DuplicateCandidate("b", "Durand", "1 Rue A, Paris", "P2"),
        ))
        assertThat(g.single().kind).isEqualTo(DuplicateKind.SAME_ADDRESS)
        assertThat(g.single().ids).containsExactly("a", "b")
    }

    @Test fun sameNameSameAddressWithoutRefIsProbable() {
        val g = DuplicateDetector.detect(listOf(
            DuplicateCandidate("a", "Martin", "1 rue A Paris", null),
            DuplicateCandidate("b", "MARTIN", "1 rue A Paris", null),
            DuplicateCandidate("c", "Autre", "9 rue Z Paris", null),
        ))
        assertThat(g.map { it.kind }).contains(DuplicateKind.PROBABLE)
        assertThat(g.flatMap { it.ids }).doesNotContain("c")
    }
}

class AccentedLabelTest {
    @Test fun accentedStreetTypeIsDetected() {
        val d = AddressExtractor.extract("DESTINATAIRE\nM. Paul Exemple\n7 Allée des Érables\n44000 NANTES").single().draft
        assertThat(d.houseNumber).isEqualTo("7")
        assertThat(d.street!!).contains("rables")
    }
}
