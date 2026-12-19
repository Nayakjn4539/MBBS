---
status: pending
tags: []
subject: Anatomy
topic: Embryology
up: 176
---

# Teratology

### Principles of Teratology

Teratology is the specialized branch of embryology that deals with abnormal embryonic and fetal development, specifically focusing on the causation, mechanisms, and patterns of congenital abnormalities or birth defects. The environmental agents (chemical, biological, or physical) that disrupt normal development and cause these abnormalities are known as teratogens. 

While embryonic development is primarily driven by genetic influences, environmental conditions exert a profound effect on the developing embryo and fetus, leading to [[multifactorial inheritance]] of anomalies.

### Critical Periods of Susceptibility

The timing of teratogenic exposure dictates the severity and type of the resulting congenital anomaly. 

*   **Pre-embryonic Period (Weeks 1-2):** Exposure to teratogens usually follows an "all-or-none" rule, resulting in either complete recovery (due to the totipotent nature of early cells) or death and miscarriage of the embryo.
*   **Embryonic Period (Weeks 3-8):** This is the **most critical period** for teratogenesis. During this window, [[organogenesis]] takes place, making tissues highly susceptible to severe morphological defects.
*   **Fetal Period (Months 3 to Term):** Teratogenic exposure typically causes physiological defects, minor morphological abnormalities, or growth restriction rather than major structural malformations.

**Organ-Specific Critical Windows:**
*   **15th to 18th Day (3rd week / [[Gastrulation]]):** Highly sensitive period for the [[primitive streak]] and its derivatives.
*   **3rd to 6th Week:** Highly susceptible period for the [[heart]]. 
*   **4th to 7th Week:** Susceptible period for the extremities / limb buds.
*   **7th to 9th Week:** Susceptible period for the [[external genitalia]].

> [!warning] Diagram Alert
> Timeline of embryonic development indicating the highly susceptible critical periods for major organs like the heart, limbs, and external genitalia

### Classification of Teratogens

Teratogens are broadly classified into infectious agents, physical agents, chemical agents/drugs, and maternal metabolic conditions. 

| Category | Teratogenic Agents | Associated Congenital Anomalies |
| :--- | :--- | :--- |
| **Drugs and Chemicals** | [[Thalidomide]] | Limb deficiencies (e.g., phocomelia, amelia), microtia |
| | Alcohol | Fetal alcohol syndrome, holoprosencephaly, hypertelorism |
| | Isotretinoin | Microtia (diminutive ear), facial defects |
| | Antiepileptic drugs | Neural tube defects, facial clefts |
| | Anticancer drugs | Various major structural malformations |
| **Infectious Agents** | [[Rubella virus]] | Cataracts, deafness, cardiac defects |
| | Papilloma virus | Various multi-system anomalies |
| **Physical Agents** | Ionizing radiation (X-rays, Iodine-131) | Microcephaly, mental retardation, skeletal defects |
| | [[Hyperthermia]] (Maternal fever, hot baths) | Mental retardation, cleft lip, cleft palate, limb deficiency, spina bifida, [[anencephaly]] |
| **Maternal Conditions** | Maternal diabetes | Caudal dysgenesis (sirenomelia), microtia, renal and vertebral anomalies |
| **Other Factors** | Excessive Oxygen | Retrolental fibroplasia |

> [!warning] Diagram Alert
> Flowchart classifying various teratogenic agents into drugs, physical agents, infectious agents, and maternal metabolic factors

### Notable Teratogenic Syndromes & Conditions

#### 1. Fetal Alcohol Syndrome & Holoprosencephaly
High doses of maternal alcohol consumption can lead to severe craniofacial and neurological malformations.
*   **Holoprosencephaly:** A structural malformation where the [[prosencephalon]] (forebrain) fails to separate properly. The two [[lateral ventricles]] fuse into a single cavity.
*   **Associated signs:** Closely placed eyes (hypertelorism), completely fused eyes (cyclops), absence of nose (arhinia), and a tubular appendage (proboscis).

#### 2. Caudal Dysgenesis (Sirenomelia)
Highly associated with maternal diabetes. 
*   **Pathology:** Deficiency of mesoderm in the caudal part of the embryo that normally contributes to the formation of the lower limbs, urogenital system, and lumbosacral vertebrae.
*   **Clinical Presentation:** The child is born with fused lower limbs (mermaid syndrome), imperforate anus, and severe renal/genital anomalies. 

#### 3. Neural Tube Defects (NTDs)
Induced by genetic factors, hyperthermia, and antiepileptic drugs, often preventable by maternal [[folic acid]] supplementation.
*   **Anencephaly:** Failure of closure of the anterior neuropore, leading to an exposed, degenerated brain mass and absence of the cranial vault.
*   **Spina Bifida:** Failure of the two halves of the neural arch to fuse, which can range from an asymptomatic bony defect (spina bifida occulta) to protrusion of meninges and neural tissue (meningomyelocele).

### Easy Mnemonic to Remember Major Teratogens
Use the mnemonic **T-E-R-A-T-O-G-E-N-S** to recall common teratogenic agents and factors:

*   **T**emperature (Hyperthermia)
*   **E**pileptic drugs (Antiepileptic drugs)
*   **R**adiation (Ionizing radiation / X-rays)
*   **A**lcohol (Fetal alcohol syndrome)
*   **T**halidomide (Limb defects)
*   **O**xygen excess (Retrolental fibroplasia)
*   **G**lucose imbalance (Maternal diabetes)
*   **E**xtra Vitamin A (Isotretinoin)
*   **N**eoplastic drugs (Anticancer drugs)
*   **S**ickening Viruses (Rubella virus, Papilloma virus)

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
