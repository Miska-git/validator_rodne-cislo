class RodneCisloValidator:

    def validovanie(self, rodne_cislo):
        rc = rodne_cislo.strip()

        # kontrola na ciselny vstup
        if not rc.isdigit():
            return False

        # kontrola na pocet znakov (9 alebo 10)
        if len(rc) not in (9, 10):
            return False

        yy = int(rc[0:2])
        mm = int(rc[2:4])
        dd = int(rc[4:6])

        # uprava mesiaca (žena +50 alebo +70 , muž +20)
        if 51 <= mm <= 62:
            mm -= 50
        elif 71 <= mm <= 82:
            mm -= 70
        elif 21 <= mm <= 32:
            mm -= 20

        # kontrola dna (1-31) a mesiaca (1-12)
        if mm not in range(1, 13):
            return False
        if dd not in range(1, 32):
            return False

        # kontrola dlzky podla roku
        # pred 1954 - 9-miestne
        if len(rc) == 9:
            rok = 1900 + yy
            if rok >= 1954:
                return False
            return True

        # len(rc) == 10
        # 10-miestne: rok určime cutoffom (>=54 => 19YY, inak 20YY)
        rok = 1900 + yy if yy >= 54 else 2000 + yy
        if rok < 1954:
            return False

        # kontrola - po 1954 musí byť deliteľné 11
        return int(rc) % 11 == 0