---
status: pending
tags: []
subject: Gynaecology
topic: Ovarian Tumours
up: 292
---


# Arrhenoblastoma (Sertoli-Leydig Cell Tumor)

### Introduction and Classification
Arrhenoblastoma, widely known today as **Sertoli-Leydig cell tumor**, is a rare ovarian neoplasm belonging to the category of **Sex cord-stromal tumors**. These are functioning tumors, functionally characterized by the secretion of **[[androgens]]** (male sex hormones), leading to clinical features of virilization in the female patient.

*   **Origin:** Derived from the specialized stroma of the gonad (Sex cords). They recapitulate the cells of the male testis ([[Sertoli cells]] and [[Leydig cells]]).
*   **Epidemiology:**
    *   Rare: Constitute < 0.5% of all ovarian tumors.
    *   **Age:** Predominantly affects young women of reproductive age (20–40 years).
    *   **Laterality:** Almost always **Unilateral** (>95%).

### Pathology
**Gross Appearance:**
*   Usually moderate in size (solid tumors).
*   Surface is smooth and lobulated.
*   **Cut Section:** Solid, yellow to orange in color (due to high lipid content in Leydig cells). May show areas of cystic degeneration or hemorrhage.
*   Encapsulated.

**Microscopic Appearance:**
The histology resembles the development of the embryonic testis.
1.  **Well-differentiated (Type I):** Tubular structures lined by Sertoli cells with interstitial Leydig cells. Benign.
2.  **Intermediate differentiation (Type II):** Immature tubules and cords.
3.  **Poorly differentiated (Type III or Sarcomatoid):** Sarcomatous stroma with scattered Leydig cells. High malignant potential.
4.  **Heterologous elements:** May contain cartilage, skeletal muscle, or mucinous epithelium (rare).

*   **Key Histological Feature:** Presence of **Reinke crystals** in the Leydig cells (cytoplasmic inclusions), though not found in all cases.

> [!warning] Diagram Alert
> Histology slide showing tubules lined by Sertoli cells and clusters of Leydig cells in the stroma

### Clinical Features
The clinical presentation typically follows a sequential pattern due to excessive androgen production (Testosterone and Androstenedione).

#### 1. Defeminization (Loss of Female Characteristics)
This is usually the first phase of symptoms.
*   **[[Amenorrhea]]** (Secondary): Usually the first symptom due to suppression of the pituitary-ovarian axis.
*   Breast atrophy.
*   Loss of subcutaneous fat contour.

#### 2. Masculinization / Virilization (Acquisition of Male Characteristics)
If the tumor is untreated, defeminization is followed by signs of androgen excess.
*   **[[Hirsutism]]**: Excessive hair growth on face, chest, and abdomen (male pattern).
*   **Clitoromegaly**: Enlargement of the clitoris.
*   **Deepening of voice** (Hoarseness): Hypertrophy of the larynx.
*   **Acne**.
*   **Temporal balding** (Male pattern baldness).
*   Prominence of the Adam's apple.

#### 3. General Tumor Symptoms
*   Abdominal mass/discomfort.
*   Pain (if torsion or rupture occurs, though less common in solid tumors).

### Hormonal Profile and Diagnosis
**Hormonal Assay:**
*   **Serum [[Testosterone]]:** Markedly elevated (> 200 ng/dL).
*   **Serum [[Androstenedione]]:** Elevated.
*   **Urine 17-ketosteroids:** Elevated (but less specific than serum markers).
*   **FSH and LH:** Low/Suppressed (due to negative feedback from high sex steroids).
*   **Tumor Marker:** **[[Alpha Fetoprotein|Alpha-fetoprotein]] (AFP)** may be elevated if the tumor contains heterologous elements or is poorly differentiated (less common). **[[Inhibin]]** is a marker for sex cord-stromal tumors.

**Imaging:**
*   **Transvaginal Ultrasound (TVS):** Typically shows a solid, echogenic ovarian mass.
*   **MRI Pelvis:** To delineate the extent of the tumor and staging.

### Differential Diagnosis
Must be differentiated from other causes of virilization:
1.  **[[Polycystic Ovarian Syndrome#Polycystic Ovarian Syndrome|Polycystic Ovarian Syndrome]] (PCOS):** Mild hirsutism, no frank virilization (clitoromegaly is rare), bilateral polycystic ovaries.
2.  **Adrenal tumors**: High DHEAS levels.
3.  **[[Cushing Syndrome|Cushing's syndrome]]**.
4.  **Hilus cell tumor**: Another virilizing ovarian tumor (pure Leydig cell tumor).
5.  **Gynandroblastoma**: Mixed tumor containing both granulosa (female) and Sertoli-Leydig (male) elements.

### Treatment
Treatment depends on the stage of the tumor, the age of the patient, and the desire for future fertility.

| Patient Profile | Recommended Surgery |
| :--- | :--- |
| **Young women / Fertility Desired** | **Unilateral Salpingo-oophorectomy (USO)**. <br> (Since the tumor is almost always unilateral). |
| **Older women / Family Completed** | **[[Total Abdominal Hysterectomy]] (TAH) + Bilateral Salpingo-oophorectomy (BSO)**. |
| **Advanced Stage / Malignant** | **Cytoreductive Surgery + Adjuvant [[Germ cell tumours of ovary#Chemotherapy\|Chemotherapy]]**. <br> (Standard regimen: **BEP** - Bleomycin, Etoposide, Cisplatin). |

### Prognosis and Follow-up
*   **Malignancy:** Overall, the malignant potential is low (< 20%). Well-differentiated tumors are benign. Poorly differentiated tumors have higher malignant potential.
*   **Recurrence:** Can occur. Follow-up is essential.
*   **Reversibility of Symptoms:**
    *   *Reversible:* Amenorrhea (menses usually return approx. 1 month after surgery), acne.
    *   *Irreversible:* Deepening of voice, clitoromegaly (may require plastic surgery), and hirsutism (stops progressing but established hair requires removal).

### Mnemonic
**Features of Arrhenoblastoma: "A-MEN"**
*   **A** - **A**ndrogen secreting / **A**menorrhea / **A**cne
*   **M** - **M**asculinization / **M**ale pattern baldness
*   **E** - **E**nlarged Clitoris
*   **N** - **N**o breasts (Atrophy) / **N**o fat (loss of female contour)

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
