---
status: pending
tags: []
subject: Community medicine
topic: Environment And Health
up: 447
---

# Biological Effects of Radiation

The biological effects of radiation depend primarily on the dose, duration of exposure, and the type of tissue exposed. Highly sensitive cells include lymphocytes, bone marrow cells, and gonadal cells. The effects are broadly classified into two main categories: **Somatic Effects** and **Genetic Effects**.

> [!warning] Diagram Alert
> Flowchart classifying the biological effects of radiation into Somatic (Immediate and Delayed) and Genetic (Chromosome mutations and Point mutations)

## 1. Somatic Effects
Somatic effects become manifest *within the lifetime of the irradiated individual*. They are further sub-divided based on the onset of symptoms:

### A. Immediate (Acute/Short-Term) Effects
These occur following exposure to high doses of radiation over a short period. High doses tend to kill cells, causing severe organ damage.
*   **Radiation Sickness:** Characterized by loss of appetite, nausea, and vomiting occurring within an hour or two of exposure. 
*   **Acute Radiation Syndrome (ARS):** A whole-body response to massive doses of penetrating radiation (like X-rays or Gamma rays).
*   **Blood Dyscrasias:** Marked decrease in blood cells, especially lymphocytes and polymorphs.
*   **Cutaneous Lesions:** Burns, erythema, edema, blisters, dermatitis, and ulceration.

### B. Delayed (Chronic/Long-Term) Effects
These occur following exposure to low doses of radiation over an extended period, or as a delayed consequence of an acute high-dose exposure. 
*   **Leukemia:** A frequent result of repeated exposure (e.g., historically seen in radiologists).
*   **Carcinogenesis:** Induction of malignant diseases (e.g., skin, lung, and thyroid cancers). Lung cancer is particularly notable in uranium miners due to the inhalation of radioactive dust.
*   **Fetal Developmental Abnormalities:** Exposure during pregnancy can lead to microcephaly, spontaneous abortion, or stillbirth.
*   **Shortening of Life:** Statistically proven overall reduction in lifespan.

> **Mnemonic for Delayed Somatic Effects:**
> **L**azy **C**ats **F**requently **S**leep
> *   **L** = **L**eukemia
> *   **C** = **C**arcinogenesis
> *   **F** = **F**etal abnormalities
> *   **S** = **S**hortening of life

## 2. Genetic Effects
Genetic effects result from injury to the genetic material and do not manifest in the exposed individual but in their *remote offspring*. 
*   **Chromosome Mutations:** Structural damage to chromosomes, which is frequently associated with **sterility**.
*   **Point Mutations:** Alterations at the gene level. Because most radiation-induced mutations are *recessive*, they may not manifest immediately. In 95% of cases, severely mutated offspring die during gestation or soon after birth.

---

### Clinical Relevance: Radiation Dose-Response
The severity of acute somatic effects is directly proportional to the radiation dose absorbed (measured in rads/rems).

| Dose (rad/rem) | Clinical Signs and Symptoms |
| :--- | :--- |
| **< 5** | No immediate observable effects. |
| **5 – 50** | Slight blood changes ($\downarrow$ RBCs), mild lassitude, and softening of muscles. |
| **50 – 100** | **Mild radiation sickness:** Nausea, fatigue, vomiting, headache, temporary male sterility, and increased infection risk. |
| **100 – 200** | **Light radiation poisoning:** Decreased immunity, spontaneous abortion, stillbirth. |
| **200 – 300** | **Moderate radiation poisoning:** Loss of hair (epilation), massive leukopenia, permanent female sterility. |
| **300 – 500** | **Severe radiation poisoning:** Destruction of blood-forming organs. Uncontrolled bleeding in the mouth, under the skin, and kidneys. *Without intensive medical care, ~50% will die within 60 days*. |
| **600 – 1,000** | Complete bone marrow failure. Fatal in practically every case. |
| **1,100 – 2,000** | Gastrointestinal system is completely destroyed. Probability of death increases to 100% within 1 to 2 weeks. |
| **> 2,000** | Central nervous system failure. Brain and muscles can no longer control breathing and circulation. Death is a certainty. |

*(Note: 1 Sievert (Sv) = 100 rem; 1 Gray (Gy) = 100 rad.)*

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
