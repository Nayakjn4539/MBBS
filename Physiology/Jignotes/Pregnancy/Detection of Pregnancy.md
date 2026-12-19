---
status: pending
tags: []
subject: Physiology
topic: Pregnancy
up: 1061
---

# Detection of Pregnancy

### Physiological Basis of Pregnancy Tests

During pregnancy, Human chorionic gonadotrophin (HCG) is secreted by the `placental synctiotrophoblast.

- The `HCG level peaks between the 60th and 70th day of pregnancy, and the detection of this hormone in the maternal urine is used to confirm pregnancy.
- `HCG functions by stimulating the [[corpus luteum]] to produce [[estrogen]] and [[progesterone]] to maintain the pregnancy until the `placenta takes over this function around 10-12 weeks.

> [!warning] Diagram Alert
> Flowchart illustrating the secretion of HCG by the placental synctiotrophoblast and its stimulatory effect on the corpus luteum for hormonal maintenance

### Types of Pregnancy Tests

Pregnancy diagnostic tests can be broadly classified into the following five categories:

1.  Immunological tests
2.  Enzyme Linked Immunosorbent Assay ([[Enzyme-Linked Immunosorbent Assay|ELISA]])
3.  Radio Immuno Assay (`RIA)
4.  [[Ultrasonography]]
5.  Biological tests

_Mnemonic to remember pregnancy test types:_ **I** **E**xpect **R**eal **U**ltrasound **B**abies (**I**mmunological, **E**LISA, **R**IA, **U**ltrasound, **B**iological)

---

#### 1. Immunological Tests

The fundamental preparation for these tests involves injecting `HCG` into a rabbit to form [[antibodies]] against `HCG`, which yields the required `HCG antiserum.

- **Latex agglutination test**: Maternal urine containing `HCG` is mixed with the `HCG antiserum` to neutralize the `antibodies`. When HCG coated latex particles are subsequently added, the lack of `agglutination` indicates a positive pregnancy.
- **One Step Immunoassay Test (Strip Test)**: HCG Antibodies mixed with a specific dye are incorporated onto paper strips. When the strip is dipped into urine containing `HCG`, a purple colour band develops on the paper strip indicating pregnancy.

#### 2. Enzyme Linked Immunosorbent Assay (ELISA)

- `ELISA` is highly sensitive and can detect even a very small quantity of `HCG`.
- This sensitivity helps confirm pregnancy at a much earlier stage.

#### 3. Radio Immuno Assay (RIA)

- `Radio Immuno Assay` is a sensitive test that detects minute quantities of `HCG` to confirm early pregnancy.
- **False Positive Results**: High levels of `HCG` can also be seen in several non-normal pregnancy conditions, producing false positive results. These pathological conditions include:
  1.  [[Retained placenta]].
  2.  `Hydatid mole.
  3.  `Choriano epithelioma.
  4.  Teratoma testis.

_Mnemonic for RIA False Positives:_ **CHART** ➔ **C**horiano epithelioma, **H**ydatid mole, **A**bnormal (Retained) placenta, **R**etained placenta, **T**eratoma testis.

#### 4. Ultrasonography

- A Gestational ring can be successfully detected by `Ultrasonography` in the 5th week of pregnancy.
- Fetal `Cardiac pulsation is typically detected by the 7th to 9th week.

#### 5. Biological Tests

_Note: These tests are primarily of historical significance and are not done nowadays._

- **Procedure:** Morning urine samples (3-5 ml) are collected from mothers around the 60-70th day of [[amenorrhea]] and injected into the `peritoneal cavity or dorsal lymph sac of an animal (e.g., rat, rabbit, mice, frog).
- **Mechanism:** The strong luteinizing activity of `HCG` produces ovulatory changes in female animals. If urine containing `HCG` is infused into a male animal, it causes the release of `spermatozoa.

| Biological Test             | Animal Subject       | Time Required | Positive Response                                                |
| :-------------------------- | :------------------- | :------------ | :--------------------------------------------------------------- |
| **Aschein-Zondek test** | Immature female mice | 5 days        | Presence of hemorrhagic follicles and `luteinized follicles. |
| **[[Friedman test]]**       | Virgin female rabbit | 2 days        | Ovulatory changes in the `ovary.                                 |
| **[[Galli-Mainini test]]**  | Male frog (Rana)     | 3 hours       | Presence of `spermatozoa` in the animal's urine.                 |

_Mnemonic for Biological Tests:_ **A**nimals **F**orget **G**estations ➔ **A**schein-Zondek, **F**riedman, **G**alli-Mainini.

---

```dataviewjs
const current = dv.current();

if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);
    if (!isNaN(upValue)) {
        const subjectFolder = current.file.folder.split("/")[0];
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        const currentIndex = series.findIndex(p => p.file.path === current.file.path);
        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        let nav = "---\n**";
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }
        nav += "** &emsp; | &emsp; **";
        if (nextPage) {
            nav += `[[${nextPage.file.path}|${nextPage.up}. ${nextPage.file.name}]] →`;
        } else {
            nav += `End of Subject ⏺`;
        }
        nav += "**";
        dv.paragraph(nav);
    } else {
        dv.paragraph("ℹ️ *Enter a decimal or integer in the 'up' property to enable navigation.*");
    }
}
```
---
