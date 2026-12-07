/**
 * 
 * The calories of the following meals have been calculated. Others have not been
 * checked and may be inaccurate. The aim is to calculate the rest at some point.
 * 
 * All aamu_ilta meals
 * Kalaton salaatti
 * Tortillat
 * Kanaton keitto
 * Täytetyt paprikat
 * Ruisburgeri ja porkkanat
 * Rahkaohukaiset, vanukas ja marjat
 *
 * To be calculated:
 *
 * Kasviscurry
 * Uunisalaatti
 * Wokki
 * Nuudelit
 * Kalaton keitto
 * Makkarakeitto
 * Sitruunaiset linssit ja muusi
 * 
 */

const MEAL_OPTIONS = {
  aamu_ilta: [
    { nimi: "Ruisleivät kasviksilla ja jogurtti marjoilla", kcal: 335, favorite: true },
    { nimi: "Kaurapuikula kasviksilla ja jogurtti marjoilla", kcal: 410 },
    { nimi: "Proteiinipannukakut banaanilla, marjoilla ja vanukkaalla", kcal: 315 },
    { nimi: "Sämpylä kasviksilla ja jogurtti marjoilla", kcal: 520 }
  ],

  lounas_illallinen: [
    { nimi: "Kasviscurry", kcal: 400 },
    { nimi: "Kalaton salaatti", kcal: 275, favorite: true },
    { nimi: "Uunisalaatti", kcal: 345 },
    { nimi: "Tortillat", kcal: 440, favorite: true },
    { nimi: "Wokki", kcal: 335, favorite: true },
    { nimi: "Nuudelit", kcal: 400 },
    { nimi: "Kanaton keitto", kcal: 355, favorite: true },
    { nimi: "Kalaton keitto", kcal: 380 },
    { nimi: "Makkarakeitto", kcal: 225 },
    { nimi: "Täytetyt paprikat", kcal: 375 },
    { nimi: "Sitruunaiset linssit ja muusi", kcal: 275 },
    { nimi: "Ruisburgeri ja porkkanat", kcal: 560 },
    { nimi: "Rahkaohukaiset, vanukas ja marjat", kcal: 440, favorite: true },
    { nimi: "Makkarat, muusi ja herneet", kcal: 345 }
  ]
};
