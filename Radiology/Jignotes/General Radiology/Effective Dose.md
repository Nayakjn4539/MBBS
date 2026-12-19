---
status: pending
tags: []
subject: Radiology
topic: General Radiology
up: 12
---

# Effective Dose

# Effective Dose in General Radiology

## Definition and Core Concepts
The Effective Dose represents the overall biological impact of various types of ionizing radiation on the human body. It is uniquely designed to assign various tissues and organs a proportional risk of stochastic effects (such as radiation-induced cancer or genetic mutations) following irradiation, relative to the risk from uniform whole-body radiation of the same equivalent dose. This concept fundamentally accounts for the fact that different tissues have varying susceptibilities to radiation damage. 

**Key Units:** The Standard International (SI) unit for Effective Dose is the Sievert (Sv), though it is most commonly expressed in clinical practice as millisieverts (mSv).

## Formula and Calculation
To calculate the Effective Dose (E or HE), the Equivalent Dose (HT) delivered to a specific tissue is multiplied by the specific Tissue Weighting Factor (WT) for that tissue. When multiple organs are exposed, the total effective dose is the sum of these individual products.

* **General Formula:** E = Σ (WT × HT).
* **CT Specific Formula:** In the context of Computed Tomography (CT), the effective dose can also be calculated using the Dose Length Product (DLP) and a tissue-specific normalized effective dose factor (EDLP), expressed as: He = EDLP × DLP.

## Tissue Weighting Factors (WT)
The Tissue Weighting Factor reflects the relative risk of stochastic effects being induced in a specific organ when it is individually irradiated, compared to the total risk if the whole body received the same uniform dose. The sum of all tissue weighting factors in the human body equals 1.0.

*Mnemonic for Highly Sensitive Organs (WT = 0.12):*
**B L A C S**
**B**reast, **L**ungs, **A**ctive bone marrow, **C**olon, **S**tomach.
*(Think: **B**ad **L**ead **A**cts **C**ause **S**ickness to remember these highly radiosensitive tissues!)*

| Tissue Weighting Factor (WT) | Affected Tissues and Organs |
| :--- | :--- |
| **0.12** (High Sensitivity) | <br> • Active bone marrow <br> • Breast <br> • Colon <br> • Lungs <br> • Stomach |
| **0.05** (Moderate Sensitivity) | <br> • Bladder <br> • Esophagus <br> • Liver <br> • Thyroid <br> • Gonads |
| **0.10** (Remainder) | <br> • Remainder of the body tissues |
| **0.01** (Low Sensitivity) | <br> • Bone surfaces <br> • Brain <br> • Kidneys <br> • Salivary glands <br> • Skin |

*(Note: Historically, gonads had a much higher weighting factor of 0.2, but this was revised down to 0.05 in the newer ICRP 2005 guidelines.)*

## Radiation Protection and Dose Limits
The guiding philosophy of radiation protection relies on the **ALARA** approach, which stands for keeping radiation doses As Low As Reasonably Achievable to limit the probability of stochastic effects. The International Commission on Radiological Protection (ICRP) and other regulatory bodies dictate strict annual limits based on effective dose to ensure safety.

| Exposure Category | Prescribed Effective Dose Limits |
| :--- | :--- |
| **Occupational Workers** | <br> • **ICRP:** 20 mSv/year (averaged over 5 consecutive years). <br> • **NCRP:** Cumulative dose = Age in years × 10 mSv. <br> • **AERB:** 30 mSv in any single year (provided the cumulative dose is <100 mSv over 5 years). <br> • **Pregnant Workers:** Strictly <2 mSv to the surface of the lower abdomen (which is considered equivalent to 1 mSv to the fetus) for the declared term of pregnancy. |
| **General Public** | <br> • **ICRP & AERB:** 1 mSv/year. <br> • **NCRP:** 5 mSv over a 5-year period. |

## Effective Doses in Routine Clinical Modalities
Every radiological examination imparts a different effective dose depending on the equipment used and the anatomical region scanned. For perspective, a CT of the chest imparts an effective dose that is roughly equivalent to 400 standard chest radiographs.

| Modality / Examination | Typical Effective Dose (mSv) |
| :--- | :--- |
| **Conventional Radiography** | <br> • Chest (Single PA film): 0.02 <br> • Skull: 0.07 <br> • Hip: 0.3 <br> • Pelvis: 0.7 <br> • Thoracic Spine: 0.7 <br> • Abdomen: 1.0 <br> • Lumbar Spine: 1.3 |
| **Fluoroscopy & Contrast Studies** | <br> • Intravenous Urogram (IVU): 2.5 <br> • Barium Follow Through: 3.0 |
| **Computed Tomography (CT)** | <br> • CT Head: 2.3 <br> • CT Chest: 8.0 <br> • CT Abdomen or Pelvis: 10.0 |

## Pediatric Considerations in Effective Dose
Children possess a significantly higher risk of stochastic effects compared to adults, primarily because of their rapidly dividing cells and longer expected lifespans. 

* **Organ Size:** Children have smaller organ sizes, meaning that the same amount of delivered radiation energy results in a much higher absorbed and effective dose per unit of mass.
* **Head CT Variations:** The effective doses for head CT scans in infants and children are approximately 4 times higher than the corresponding doses in adults.
* **Body CT Variations:** For body CT scans, the effective dose delivered to infants and children is roughly double the dose delivered to an adult under similar scanning parameters.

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
