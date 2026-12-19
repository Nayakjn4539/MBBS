---
status: pending
tags: []
subject: Obstetrics
topic: Antenatal Assessment Of Fetal Wellbeing
up: 75
---

# Biochemical Assessment of foetal Wellbeing

### Maternal Serum Screening (Non-Invasive)

#### Maternal Serum Alpha-Fetoprotein (MSAFP)
[[Alpha Fetoprotein|Alpha-Fetoprotein]] (AFP) is the most abundant protein in the fetal serum throughout fetal development. It is synthesized early in gestation by the fetal yolk sac and later by the fetal gastrointestinal tract and fetal liver. The protein transfers from the fetus to the [[amniotic fluid]] through fetal urination and crosses the placenta into the maternal circulation.

*   **Timing:** Optimal screening is performed between 15–18 weeks of gestation.
*   **Normal Values:** The normal concentration in liquor amnii at the 16th week is approximately 20 mg/liter.
*   **Diagnostic Cutoff:** A value of 2.5 MOM (Multiples of the Median), adjusted for maternal age, is used as the standard cutoff point. At this elevated level, the test can detect 85% of all open [[Neural Tube Defects]].

**Conditions Associated with Abnormal MSAFP Levels:**

| Elevated MSAFP | Decreased MSAFP |
| :--- | :--- |
| Underestimated gestational age | Overestimated gestational age |
| Multifetal pregnancy (proportional to the number of fetuses) | Overweight mother |
| Open Neural Tube Defects (e.g., [[anencephaly]], [[Neural Tube defects\|spina bifida]]) | Chromosomal trisomies (e.g., [[Down syndrome]] or Trisomy 18) |
| Abdominal wall defects (omphalocele, gastroschisis) | Gestational trophoblastic diseases (e.g., [[hydatidiform mole]]) |
| Fetal death or spontaneous abortion |  |
| Rare fetal anomalies (see mnemonic below) |  |

**Mnemonics for Remembering AFP Variations:**

*   **CLEAN OS** (Causes of extremely elevated AFP beyond common reasons):
    *   **C** - Cystic hygroma
    *   **L** - Liver necrosis
    *   **E** - Exstrophy of cloaca
    *   **A** - Atresia of oesophagus / intestinal atresia
    *   **N** - Congenital nephrosis (and other renal anomalies like polycystic kidney or absent kidney)
    *   **O** - [[Osteogenesis imperfecta]]
    *   **S** - Sacrococcygeal teratoma

*   **GOAT** (Causes of decreased AFP):
    *   **G** - Gestational trophoblastic diseases
    *   **O** - Overestimated gestational age / Overweight mother
    *   **A** - [[Abortion]] (Spontaneous)
    *   **T** - [[Chromosomal Abnormalities|Trisomy 21]] or Trisomy 18

#### Multi-Marker Screening Tests
To improve the detection rate of fetal anomalies, notably aneuploidy like Down syndrome, multiple biochemical markers are measured together:
*   **Triple Test:** Includes the assessment of Maternal Serum Alpha-Fetoprotein (MSAFP), unconjugated estriol (uE3), and [[human chorionic gonadotropin]] (hCG).
*   **Quadruple Test:** Includes all markers of the Triple Test with the addition of Inhibin A. 

---

### Amniotic Fluid Analysis (Invasive)

When maternal serum screening indicates an abnormality, amniocentesis is often utilized to sample the amniotic fluid for direct biochemical and cytological assessment. 

#### Open Neural Tube Defect Markers
*   **Amniotic Fluid Alpha-Fetoprotein (AFAFP):** Markedly elevated in the presence of a fetus with an open Neural Tube Defect.
*   **Acetylcholinesterase:** This enzyme has superior diagnostic value compared to AFP for open Neural Tube Defects. If amniotic fluid AFP levels are raised but Acetylcholinesterase is normal, the elevation is likely due to fetal blood contamination. If both are elevated, it is highly indicative of a Neural Tube Defect.
*   **Pseudocholinesterase (Butyl cholinesterase):** Measured alongside Acetylcholinesterase to differentiate between a Neural Tube Defect and an abdominal wall defect.

| Biochemical Marker | Neural Tube Defect | Abdominal Wall Defect |
| :--- | :--- | :--- |
| **Amniotic Fluid Alpha-Fetoprotein** | Elevated | Elevated |
| **Acetylcholinesterase** | Elevated | Normal / Low |
| **Pseudocholinesterase** | Low | Elevated |

> [!warning] Diagram Alert
> flowchart showing the diagnostic pathway from elevated maternal serum AFP to amniocentesis, differentiating neural tube defects from abdominal wall defects based on acetylcholinesterase and pseudocholinesterase levels

#### Specific Metabolic Disorder Markers
*   **17-hydroxyprogesterone:** The concentration of this hormone is significantly raised in the amniotic fluid in cases of fetal [[Congenital Adrenal Hyperplasia]].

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
