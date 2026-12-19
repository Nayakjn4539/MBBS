---
status: pending
tags: []
subject: Pathology
topic: The Female Genital Tract
up: 833
---

# Hydatidiform Mole - Partial

# Partial Hydatidiform Mole

A [[Hydatidiform Mole - Partial#Partial Hydatidiform Mole|partial hydatidiform mole]] is a type of [[gestational trophoblastic disease]] resulting from an abnormal fertilization event. It is characterized by the presence of both normal and cystically dilated chorionic villi, along with the presence of fetal tissue.

### Etiology and Pathogenesis
The fundamental defect in a partial mole is genetic, resulting from the fertilization of a normal ovum by two spermatozoa (dispermy) or by a single diploid sperm. 
*   **Karyotype:** The resulting cells have a **triploid karyotype** (69 chromosomes), most commonly **69,XXY** or **69,XXX** (and rarely 69,XYY). 
*   Unlike a complete hydatidiform mole, paternal and maternal DNA are both present.
*   Because maternal genetic material is present, early fetal development occurs, but it is ultimately lethal due to the chromosomal imbalance.

> [!warning] Diagram Alert
> Pathogenesis and fertilization mechanism of partial hydatidiform mole showing one normal ovum fertilized by two sperms resulting in a triploid cell

### Clinical Features
*   **Presentation:** Patients typically present with signs of a missed abortion or incomplete abortion, including vaginal bleeding. 
*   **Uterus Size:** The uterus is generally **small for gestational age** or normal for dates (in contrast to a complete mole where the uterus is often larger than expected).
*   **[[human chorionic gonadotropin]] (hCG) Levels:** Elevated, but generally lower than the markedly high levels seen in a complete mole.

### Gross Morphology
*   **[[Placenta Functions|Placenta]]:** Shows a mixture of normal-appearing placental tissue and scattered, cystic, grape-like swollen chorionic villi.
*   **Fetus:** A macerated fetus (often with multiple malformations) or distinct fetal parts are characteristically present.

### Microscopic Pathology
*   **Chorionic Villi:** Show a dimorphic (mixed) population. Some villi are normal or fibrotic, while others exhibit focal hydropic change (edematous swelling) with central cavitation.
*   **Blood Vessels:** Functional fetal [[blood vessels]] are frequently present within the villi, often containing nucleated fetal red blood cells.
*   **Trophoblastic Proliferation:** Trophoblastic hyperplasia is focal, patchy, and slight. It typically involves only the syncytiotrophoblast. 
*   **Cellular Atypia:** Cytologic atypia is minimal or completely absent.

### Prognosis and Complications
*   **Persistence:** There is a low risk (approximately 5-7%) of persistent gestational trophoblastic disease requiring [[Chemotherapy of Multi-bacillary Leprosy|chemotherapy]].
*   **Malignancy:** The risk of developing [[choriocarcinoma]] is extremely rare to almost nonexistent (unlike complete moles, which carry about a 2% risk).

---

### Comparison Table: Partial vs. Complete Hydatidiform Mole

| Feature | Partial Hydatidiform Mole | Complete Hydatidiform Mole |
| :--- | :--- | :--- |
| **Karyotype** | Triploid (69,XXY or 69,XXX) | Diploid (46,XX or 46,XY), entirely paternal |
| **Fertilization** | 1 normal ovum + 2 spermatozoa | Empty ovum + 1 (duplicated) or 2 spermatozoa |
| **Fetal Parts** | Present | Absent |
| **Uterus Size** | Small for dates | Large for dates (usually) |
| **Villous Edema** | Focal (some villi normal, some hydropic) | Diffuse (all villi hydropic) |
| **Trophoblastic Proliferation** | Focal and slight | Diffuse and marked |
| **Atypia** | Minimal/Absent | Often present and marked |
| **Risk of Choriocarcinoma** | Rare / almost never | ~ 2% |
| **Clinical Presentation** | Missed abortion | Molar pregnancy |

---

### Mnemonic
To easily recall the features of a Partial Mole, remember **PART**:
*   **P**arts of fetus are present
*   **A**bnormal/swollen villi are patchy (mixed with normal villi)
*   **R**are malignant transformation (almost zero risk of choriocarcinoma)
*   **T**riploid karyotype (69 chromosomes)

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
