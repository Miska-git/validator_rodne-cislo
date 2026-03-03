import unittest
from validator_Model import RodneCisloValidator

class TestRodneCisloValidator(unittest.TestCase):

    def setUp(self):
        self.Validator = RodneCisloValidator()

    def test_01_validne_RC(self):
        rc = "0161157227" # Happy path - vsetky podmienky pre validne RC pred aj po 1954 su splnene
        vysledok = self.Validator.validovanie(rc)
        self.assertTrue(vysledok, "Aby test presiel - RC by malo byť platne.")

    def test_02A_nevalidny_datum_den(self):
        rc = "0161007227"  # dd nie je 1-31
        vysledok = self.Validator.validovanie(rc)
        self.assertFalse(vysledok, "Aby test presiel - RC musí byť neplatné.")

    def test02B_nevalidny_mesiac(self):
        rc = "0100157227"  # mm nie je 1-12
        vysledok = self.Validator.validovanie(rc)
        self.assertFalse(vysledok, "Aby test presiel - Mesiac musi byť neplatny.")

    def test_03_nevalidna_dlzka(self):
        rc = "01611572"  # nie je 9 alebo 10 znakov - v zavislosti od roku yy
        vysledok = self.Validator.validovanie(rc)
        self.assertFalse(vysledok, "Aby test presiel - dlzka RC musí byť neplatna.")

    def test_04_nevalidna_delitelnost_11(self):
        rc = "0100157228"
        vysledok = self.Validator.validovanie(rc)
        self.assertFalse(vysledok, "Aby test presiel - RC nesmie byt delitelne 11 ak je pre rok po 1954.")

    def test_05_validne_zenske_RC(self):
        rc = "0161157227"  # MM=51 -> žena
        vysledok = self.Validator.validovanie(rc)
        self.assertTrue(vysledok, "Aby test presiel - RC by malo byť platné (ženské, po 1954).")

    def test_06_nevalidne_znaky_v_RC(self):
        rc = "AA/61157227"
        vysledok = self.Validator.validovanie(rc)
        self.assertFalse(vysledok, "Aby test presiel - RC musi obsahovat neciselne znaky.")

if __name__ == "__main__":
    unittest.main()