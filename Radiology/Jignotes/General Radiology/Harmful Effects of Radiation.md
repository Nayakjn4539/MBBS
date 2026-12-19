---
status: pending
tags: []
subject: Radiology
topic: General Radiology
up: 14
---

# Harmful Effects of Radiation

The harmful effects of radiation at the cellular and systemic levels form a core pillar of General Radiology. Radiation energy induces tissue injury primarily through ionization, leading to varied clinical manifestations based on the dose, duration, and tissue sensitivity. 

## Basic Mechanisms of Cellular Damage
Ionizing radiation inflicts damage on human tissues via two distinct mechanisms:
*   **Direct Mechanism:** The radiation beam directly interacts with cellular genetic material, leading to double-stranded DNA breaks. 
*   **Indirect Mechanism (Most Common):** The radiation beam splits water molecules into reactive free radicals, predominantly the hydroxyl (OH) radical and superoxide radicals. Since the human body consists of approximately 70% water, this indirect action is responsible for the majority of radiation-induced cellular damage. These free radicals initiate chain reactions that damage DNA, RNA, and cytoskeletal proteins, culminating in cell death or mutation.

## Factors Determining Tissue Radiosensitivity
Tissue vulnerability to radiation is governed by the **Law of Radiobiology (Law of Bergonie and Tribondeau)**, which states that tissues with maximum undifferentiated cells and active mitosis are the most radiosensitive. 
*   **Highly Sensitive Tissues:** Bone marrow (especially lymphocytes) > Gastrointestinal tract > CNS and Musculoskeletal system.
*   **Cell Cycle Sensitivity:** Cells are most vulnerable to radiation injury at the G2-M phase junction and most radioresistant during the S phase.

**Mnemonic for Radiosensitivity (WELMS):**
*   **W**ilms tumor
*   **E**wing's sarcoma
*   **L**ymphoma
*   **M**yeloma
*   **S**eminoma

## Types of Radiation Effects
Radiation effects are broadly classified into two major categories: **Deterministic** and **Stochastic**.

| Feature | Deterministic Effects | Stochastic Effects |
| --- | --- | --- |
| **Basic Concept** | Severity of the effect increases with increasing absorbed dose. | Probability of occurrence increases with dose, but severity does not. |
| **Threshold Dose** | Yes, a definite dose threshold exists below which the effect does not occur. | No threshold dose exists (follows an *All-or-None* phenomenon). |
| **Relationship** | Non-linear relationship with a threshold dose. | Linear relationship with no threshold dose. |
| **Onset** | Acute to subacute presentation. | Chronic or delayed presentation. |
| **Classic Examples** | Skin erythema (most common overall side effect), epilation, cataract formation, sterility, organ atrophy. | Carcinogenesis (cancer induction), genetic mutations, chromosomal aberrations. |

**Easy-to-Remember Mnemonic:** 
*   **D**eterministic = **D**ose **D**etermines severity, **D**efinite threshold. 
*   **S**tochastic = **S**trikes randomly (cancer/genes), **S**everity stays the same, probability shifts.

## Acute Radiation Syndromes (ARS)
Whole-body exposure to high doses of radiation over a short time frame induces Acute Radiation Syndromes. ARS manifests in four sequential stages: **Prodromal** (minutes to hours), **Latent** (hours to days), **Manifest Illness** (days to weeks), and **Recovery or Death** (weeks to years). 

Depending on the dose received, the manifest illness presents as one of three distinct syndromes:

| Syndrome | Dose Range | Time of Death | Key Clinical Manifestations |
| --- | --- | --- | --- |
| **Hematopoietic Syndrome** | 2 to 8 Gray | Weeks to months | Chills, fatigue, petechial hemorrhage, severe pancytopenia, and overwhelming infection due to bone marrow depletion. |
| **Gastrointestinal Syndrome** | 5 to 12 Gray | Days | Severe nausea, vomiting, prolonged diarrhea, mucosal denudation, severe dehydration, and sepsis. |
| **Cerebrovascular Syndrome** | 20 to 100 Gray | 24 to 48 hours | Rapid neurologic failure, altered sensorium, seizures, cardiovascular collapse, and cerebral edema. |

## Fetal Radiation Risks
The fetus is highly susceptible to radiation, and the type of damage heavily depends on the gestational age at the time of exposure.
*   **Pre-implantation (Days 0–14):** This is the most sensitive stage for lethal effects, often resulting in prenatal death.
*   **Major Organogenesis (Days 15–50):** Exposure during this period carries the highest risk of severe congenital malformations and neuropathology.
*   **Fetal Period (Days 50–280):** Associated with growth retardation and a significantly increased risk of late-onset carcinogenesis, notably childhood leukemia.

**Clinical Golden Rule:** 
*   **The 10-Day Rule:** To prevent accidental irradiation of an undiagnosed pregnancy, any elective radiological modality utilizing ionizing radiation in a female of reproductive age must be performed within the first 10 days of her menstrual cycle.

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
