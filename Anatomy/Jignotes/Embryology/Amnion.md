---
status: pending
tags: []
subject: Anatomy
topic: Embryology
up: 178
---

# Amnion

### Definition and Overview
The **Amnion** is a membranous fetal sac that surrounds and protects the developing embryo and fetus. It forms the amniotic cavity, which is filled with [[amniotic fluid]]. It appears early in the second week of embryonic development and plays a vital role in providing a protective and nutritive environment for the growing fetus.

### Formation and Expansion of the Amnion
* **Initial Formation:** During the second week of development, a small space appears between the epiblast (which forms the floor of the cavity) and the overlying [[trophoblast]]. 
* **Amniogenic Cells:** The roof and lateral walls of this newly formed amniotic cavity are lined by amniogenic cells (derived from the trophoblast), while the floor is formed by the embryonic epiblast.
* **Embryonic Folding:** During the 4th week, as the embryo undergoes cephalocaudal and lateral folding, the amniotic cavity expands rapidly ventrally.
* **Obliteration of Extraembryonic Coelom:** The expanding amniotic cavity grows at the expense of the extraembryonic coelom (chorionic cavity). Eventually, the extraembryonic coelom is entirely obliterated, resulting in the fusion of the amnion with the [[chorion]] to form the **amniochorionic membrane**.
* **Structural Coverage:** The amnion progressively ensheaths the connecting stalk to form the outer epithelial covering of the [[umbilical cord]] and eventually covers the fetal surface of the [[placenta]].

> [!warning] Diagram Alert
> Line drawing showing the expansion of the amniotic cavity obliterating the extraembryonic coelom and fusing with the chorion, as well as the reflection of the amnion over the umbilical cord and fetal surface of the placenta

### Histology and Cellular Properties
The amnion is an avascular membrane consisting of two primary layers:
1. **Inner Epithelial Layer:** 
   * Composed of a single layer of **[[simple cuboidal epithelium]]**.
   * The cells possess a microvillous apical surface and a cortical web of intermediate filaments.
   * *Distinctive Feature:* The intercellular clefts lack tight junctional complexes, rendering the membrane selectively permeable to fluids.
   * These cells secrete extracellular matrix into the underlying basal lamina.
   * **Immunological & Pluripotent Properties:** Human amniotic epithelial cells are considered pluripotent. They lack the MHC antigen (meaning they do not elicit a maternal immune response) and secrete neurotrophic factors.
2. **Outer Mesenchymal Layer:** 
   * Composed of somatopleuric extraembryonic mesoderm.
   * It consists of an acellular compact stromal layer beneath the basal lamina that provides structural integrity. 

### Amniotic Fluid
The amniotic cavity is filled with a clear, watery fluid that increases in volume as pregnancy advances, reaching approximately 1 Liter at full term. 
* **Composition:** 98% water and 2% solids (inorganic salts, urea, proteins, and sugars).
* **Sources:** Derived from both maternal and fetal sources (fetal urine contributes significantly in later stages).

#### Functions of the Amniotic Fluid
* **Mechanical Support:** Acts as a shock absorber, protecting the delicate tissues of the fetus from external trauma.
* **Mobility:** Allows free movement of the fetus, promoting normal musculoskeletal development.
* **Prevents Adhesions:** Prevents the adhesion of the developing fetal skin to the amniotic membrane.
* **Temperature Regulation:** Helps maintain a stable core temperature for the fetus.

### Clinical Anatomy and Embryological Anomalies

| Clinical Condition | Pathophysiology & Embryological Basis |
| :--- | :--- |
| **[[Polyhydramnios]]** | An abnormal excess of amniotic fluid (> 2000 mL). It occurs when the fetus is unable to swallow the fluid. Highly associated with **esophageal atresia** and severe neural tube defects like **[[anencephaly]]** (absence of swallowing reflex). |
| **[[Oligohydramnios]]** | A pathological deficiency of amniotic fluid (< 400 mL). It occurs when the fetus is unable to excrete urine into the amniotic cavity, classically associated with **renal agenesis** or urinary tract obstructions. |
| **Amniotic Bands** | Tears in the amnion result in fibrous bands that float in the amniotic fluid. These bands can encircle fetal parts, notably the limbs, causing ring-like constrictions or even intrauterine amputation of digits/limbs. |
| **Amniocentesis** | A prenatal diagnostic procedure (typically performed between 15–20 weeks) where amniotic fluid is aspirated via the anterior abdominal wall. Used for cytogenetic analysis (trisomies), biochemical assays (e.g., alpha-fetoproteins for neural tube defects), and diagnosing metabolic disorders (e.g., Tay-Sachs disease). |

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
