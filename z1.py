class Knjiga:
  def __init__(self, naslov, autor, broj_stranica, procitane_stranice = 0) -> None:
    self.naslov = naslov
    self.autor = autor
    self.broj_stranica = broj_stranica
    self.procitane_stranice = procitane_stranice

  def prikaz_info(self):
    print(f"Knjiga se zove {self.naslov}, napisao/la ju je {self.autor}.\nIma {self.broj_stranica} od kojih je pročitano {self.procitane_stranice}")

  def citaj(self, stranice):
    if stranice <= 0:
      return

    self.procitane_stranice += stranice

    if self.procitane_stranice > self.broj_stranica:
      self.procitane_stranice = self.broj_stranica

  def preostalo_stranica(self):
    ostatak = self.broj_stranica - self.procitane_stranice
    print(f"Ostalo je još {ostatak}")

knjiga = Knjiga("Secret of Secrets", "Dan Brown", 654)

knjiga.prikaz_info()

knjiga.citaj(325)

knjiga.prikaz_info()

knjiga.preostalo_stranica()