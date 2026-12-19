---
status: pending
tags: []
subject: Anatomy
topic: Embryology
up: 263
---
# Development of Ovary

The development of the [[ovary]] begins during the indifferent stage of gonadal development, where male and female embryos appear morphologically identical. The gonads emerge from three distinct embryonic sources:
1. **[[Intermediate mesoderm]]**: Forms the ovarian stroma.
2. **Coelomic epithelium**: Proliferates to form the epithelial cords and follicular cells.
3. **Primordial germ cells**: Originate from the Epiblast(first formed and identified) in the second week of embryonic development. Later they are found near the yolk sac and migrate. #marrow 

### Indifferent Stage and Genital Ridge Formation
* During the 5th to 6th week, the coelomic epithelium on the medial side of the mesonephros thickens.
* The underlying mesoderm condenses, leading to the formation of a longitudinal elevation known as the genital ridge (or gonadal ridge).
* Epithelial cells proliferate and invade the underlying mesenchyme as solid cords, referred to as primary sex cords.
* Simultaneously, the primordial germ cells migrate along the dorsal mesentery of the hindgut to reach the genital ridge and intermix with the sex cords. Up to this point, gonadal development is identical in both sexes.

### Ovarian Differentiation
The differentiation into an ovary is largely defined by the absence of the Y chromosome and its associated SRY gene.
* **Fate of Sex Cords**: Unlike the testis, the primary sex cords in females do not extend deeply into the medulla. Instead, these medullary cords degenerate and fragment into small irregular cell masses.
* **Cortical Cords**: A second wave of cords, known as cortical cords, arises from the coelomic epithelium. The ovarian cortex becomes the predominant structure, while the medulla regresses.
* **Follicle Formation**: The cortical cords break up into isolated cell clusters. Each cluster surrounds a single primordial germ cell (which differentiates into an oocyte), forming a [[primordial follicle]]. The surrounding epithelial cells become the follicular cells.
* **Stromal Development**: The [[mesenchyme]] and developing blood vessels form the ovarian stroma, which eventually gives rise to the [[theca cells]] and interstitial gland cells.
* Unlike the testis, there is no thick fibrous [[tunica albuginea]] formed early on, allowing the germinal epithelium to continue contributing to the ovary even in postnatal life.

### Molecular Regulation of Ovarian Development
* The genetic complement for normal ovarian development is XX chromosomes.
* **WNT4 gene**: The master gene responsible for determining and differentiating the ovary.
* **DAX1**: Upregulated by WNT4, this acts as an "anti-testis gene" by inhibiting SOX9 (which normally drives testicular development).
* **TAF1**: Regulated by WNT4, this gene also assists in the differentiation of the ovary.

*Mnemonic to remember the master gene*: **WNT** = **W**omen **N**eed **T**his (WNT4 for ovarian development).

### Descent of the Ovary
The ovary originates in the lumbar region on the posterior abdominal wall and must descend into the true pelvis.
* **Gubernaculum**: A fibrous, mesenchymal band forms, extending from the lower pole of the ovary to the labium majus.
* As it traverses the mesonephric fold, it attaches to the developing [[uterus]] near the entrance of the uterine tube.
* This attachment restricts the descent of the ovary, preventing it from migrating completely through the [[inguinal canal]] into the labia.
* **Remnants of the Gubernaculum**:
    1. **Ovarian ligament** (Proper ligament of the ovary): The cranial portion connecting the ovary to the uterus.
    2. **Round ligament of uterus**: The caudal portion connecting the uterus to the labium majus.
* *Note*: Female descent is not hormonally regulated by androgens, and there is no inguinoscrotal migratory phase as seen in males.

### Summary of Embryonic Sources and Adult Derivatives

| Embryonic Source | Ovarian Derivative |
| :--- | :--- |
| **Primordial germ cells** | Oogonia / Oocytes |
| **Coelomic epithelium** | Germinal epithelium, Follicular cells (Granulosa cells) |
| **Intermediate mesoderm** | Ovarian stroma, Theca cells, Interstitial gland cells |
| **Gubernaculum** | Ovarian ligament, Round ligament of uterus |

> [!warning] Diagram Alert
> Flowchart illustrating the differentiation of the indifferent gonad into an ovary, showing the migration of primordial germ cells, formation of cortical cords, and ultimate assembly of a primordial follicle.

### Congenital Anomalies of the Ovary
* **Agenesis**: The ovary may be absent on one or both sides.
* **Duplication**: Formation of a supernumerary ovary.
* **Ectopic Ovary**: The ovary may descend improperly, occasionally dropping into the inguinal canal or even into the labium majus.
* **Ectopic Tissue**: Adrenal tissue or thyroid tissue may rarely be found within the ovary.
* **Ovarian teratoma (Dermoid Cyst)**: Because the ovary harbors totipotent germ cells, stray cells can differentiate into haphazard tissues (bone, cartilage, hair, teeth), forming a tumor known as a teratoma.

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
