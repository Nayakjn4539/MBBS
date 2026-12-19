---
status: pending
tags: []
subject: Gynaecology
topic: Embryology Of Female Reproductive Organs
up: 32
---

# Development of Ovaries

The development of the [[ovaries]] is a complex embryological process involving differentiation from an undifferentiated state determined by the genetic sex of the fetus.

#### 1. The Indifferent Gonad Stage
Before sexual differentiation occurs, the gonads appear identical in both sexes. This stage lasts until approximately the **6th week** of development.
*   **Formation of the Genital Ridge:**
    *   The gonads initially appear as a pair of longitudinal ridges known as the genital ridges (or gonadal ridges).
    *   These are formed by the proliferation of the **coelomic epithelium** and a condensation of the underlying **mesenchyme**.
    *   **Location:** They are situated on the medial aspect of the mesonephros (embryonic kidney).
*   **Migration of Primordial Germ Cells (PGCs):**
    *   The primordial germ cells do not arise in the gonad itself.
    *   **Origin:** They originate from the endoderm of the **yolk sac** near the allantois.
    *   **Migration:** Around the 4th to 6th week, they migrate along the dorsal mesentery of the hindgut to reach the genital ridges.
    *   **Clinical Significance:** If PGCs fail to reach the ridges, the gonads do not develop (gonadal agenesis).

> [!warning] Diagram Alert
> Cross-section of a 5-week embryo showing the migration of primordial germ cells from the yolk sac, along the dorsal mesentery, to the genital ridges medial to the mesonephros.
#### 2. Differentiation into the Ovary
Sexual differentiation of the gonad into an ovary occurs later than testicular differentiation. While the testis begins to differentiate around week 6-7 (driven by the **SRY gene** on the Y chromosome), the ovary remains "indifferent" longer, typically beginning identifiable differentiation around **week 8** or later.
*   **Genetic Regulation:**
    *   In the absence of the Y chromosome (and specifically the **SRY gene/TDF**), the indifferent gonad develops into an ovary by default (female pathway).
    *   Two **X chromosomes** are generally required for normal ovarian development. A 45,XO karyotype (Turner Syndrome) results in streak gonads due to accelerated atresia of germ cells.
*   **Fate of Primitive Sex Cords:**
    *   Unlike the male, where primitive sex cords proliferate deep into the medulla to form testis cords, in the female, these cords dissociate into irregular cell clusters.
    *   These clusters occupy the medullary part of the ovary and contain PGCs. They are later replaced by vascular stroma capable of steroidogenesis (forming the **ovarian medulla**).
*   **Formation of Cortical Cords:**
    *   The surface epithelium of the female gonad continues to proliferate.
    *   It gives rise to a second generation of cords, the **cortical cords**.
    *   These cords penetrate the underlying mesenchyme but remain close to the surface. This region becomes the **ovarian cortex**.
#### 3. Development of Germ Cells and Follicles
Once the PGCs arrive in the gonad, they differentiate into **oogonia**.
*   **Proliferation (Mitosis):**
    *   Oogonia undergo rapid mitotic division.
    *   **Peak Number:** The number of germ cells reaches a maximum of **6–7 million** by **20 weeks** of gestation.
    *   After this peak, cell death (atresia) begins.
*   **Meiosis and Arrest:**
    *   Some oogonia enlarge to form primary oocytes.
    *   They enter the first meiotic division but arrest in **Prophase I** (specifically the **Diplotene** stage).
    *   They remain in this arrested state until **puberty** (ovulation).
*   **Formation of Primordial Follicles:**
    *   By ~16 weeks, the cortical cords break up into isolated cell clusters.
    *   Each primary oocyte is individually surrounded by a layer of flat epithelial cells (derived from the surface epithelium/sex cords) called **follicular cells** (precursors to [[granulosa cells]]).
    *   This structure—a primary oocyte surrounded by a single layer of flat epithelial cells—is the [[primordial follicle]].
*   **Atresia:**
    *   A massive wave of atresia (degeneration) occurs before birth.
    *   **At Birth:** The total number of oocytes drops to approximately **1–2 million**.
    *   **At Puberty:** Only about **300,000–400,000** oocytes remain.

| Developmental Stage | Approximate Number of Germ Cells |
| :--- | :--- |
| **20 Weeks Gestation** | 6–7 million (Maximum) |
| **Birth** | 1–2 million |
| **Puberty** | 300,000–400,000 |

> [!warning] Diagram Alert
> Graph showing the changing number of germ cells/oocytes from gestation through birth to menopause, illustrating the peak at 20 weeks and subsequent decline due to atresia.

---

#### 4. Descent of the Ovary
Like the testes, the ovaries descend from their original position in the posterior abdominal wall, but to a lesser extent.

*   **Gubernaculum:** A ligamentous cord called the gubernaculum extends from the lower pole of the gonad to the labioscrotal swelling (future labia majora).
*   **Final Position:** The ovaries descend into the **true pelvis**.
*   **Adult Ligaments:** The gubernaculum in the female persists and becomes two structures:
    1.  **Ovarian Ligament:** Connects the ovary to the uterus.
    2.  **Round Ligament of the Uterus:** Extends from the uterus, through the inguinal canal, to the labia majora.

---

#### 5. Embryological Remnants
As the female reproductive system develops primarily from the **Paramesonephric (Mullerian) ducts**, the **Mesonephric (Wolffian) ducts** largely regress due to the lack of testosterone. However, remnants may persist:

*   **Epoophoron:** Remnant of the proximal mesonephric tubules; found in the mesosalpinx (broad ligament).
*   **Paroophoron:** Remnant of the distal mesonephric tubules; found in the broad ligament closer to the uterus.
*   **Gartner's Duct Cysts:** Remnants of the mesonephric duct found in the lateral wall of the vagina or cervix.

---

### Summary of Events

1.  **Genital Ridge** forms (Week 5).
2.  **PGCs migrate** from Yolk Sac (Week 6).
3.  **Absence of Y Chromosome (SRY)** leads to ovarian pathway.
4.  **Cortical Cords** form; Medullary cords regress.
5.  **Oogonia proliferate** (Peak 7 million at 20 weeks).
6.  **Meiosis Arrest** (Prophase I) forming Primary Oocytes.
7.  **Primordial Follicles** form (Oocyte + Granulosa cells).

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
