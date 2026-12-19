---
status: pending
tags: []
subject: Radiology
topic: General Radiology
up: 19
---

# Maximum Permissible Doses

# Maximum Permissible Doses (AERB Guidelines)

## Core Principles of Radiation Limits
The Atomic Energy Regulatory Board (AERB) provides radiation safety guidelines in India. These guidelines are fundamentally based on the International Commission on Radiological Protection (ICRP) recommendations but contain specific variations regarding occupational exposure limits. The primary goal of these limits is to entirely prevent deterministic effects (where severity depends on the dose, such as cataracts or skin burns) and to minimize the risk of stochastic effects (where the probability depends on the dose, such as cancer or genetic mutations).

To measure these limits, two specific dose definitions are used:
*   **Effective Dose:** Evaluates the overall health detriment by accounting for the radiosensitivity of various tissues across the entire body.
*   **Equivalent Dose:** Measures the biological impact on localized, specific organs or tissues (e.g., the skin or the lens of the eye).

## Annual Effective Dose Limits
AERB guidelines separate the limits for occupational radiation workers (like radiologists and radiographers) from the general public. This ensures that professionals can safely perform medical imaging without exceeding safe lifetime thresholds.

| Category | AERB Effective Dose Limit | Clinical Rationale & Notes |
| :--- | :--- | :--- |
| **Occupational Workers** | • 30 mSv in any single year<br>• Cumulative limit of 100 mSv over a 5-year block | AERB differs slightly from ICRP here. The ICRP recommends 20 mSv/year or up to 50 mSv in a single year, capped at 100 mSv over 5 years. AERB strictly limits the maximum in any single year to 30 mSv. |
| **General Public** | • 1 mSv per year | This limit ensures that incidental radiation exposures and background radiation do not pose a statistically significant risk to the average person. |

*Mnemonic for Occupational Effective Dose:* **100 in 5, 30 to stay alive!** (100 mSv in 5 years, maximum 30 mSv in any 1 year).

## Organ-Specific Equivalent Dose Limits
Certain tissues have rapidly dividing cells or high sensitivity to radiation, making them prone to deterministic damage. Separate equivalent dose limits exist to protect these specific body parts.

| Organ / Tissue | Occupational Worker Limit (per year) | General Public Limit (per year) | Explanations & Pathophysiology |
| :--- | :--- | :--- | :--- |
| **Lens of the Eye** | 150 mSv | 15 mSv | The lens contains highly sensitive cells that cannot clear damaged fibers. Excessive exposure leads to radiation-induced cataracts. Note: Lead glasses are used in interventional suites to respect this limit. |
| **Skin** | 500 mSv | 50 mSv | Prevents skin erythema and epilation (hair loss). The limit is averaged over 1 square centimeter of the most highly exposed area of the skin. |
| **Hands and Feet** | 500 mSv | 50 mSv | Extremities receive the highest amount of scattered radiation or direct beam exposure, especially during fluoroscopic and interventional procedures. |

*Mnemonic for Organ Limits:* **Eye 1-5-0, Skin & Limbs 5-0-0** (150 mSv for the eyes, 500 mSv for skin and extremities).

## Pregnancy and Radiation Exposure
The developing fetus is profoundly vulnerable to ionizing radiation, especially during the first trimester (the period of major organogenesis). Risks include lethality, severe malformations, and intrauterine growth retardation.

*   **Pregnant Occupational Workers:** Once a pregnancy is declared, the fetus is treated as a member of the general public. The equivalent dose to the surface of the woman's lower abdomen must not exceed **2 mSv** for the remainder of the pregnancy, which restricts the effective dose reaching the fetus to roughly 1 mSv. 
*   **Pregnant Patients:** Routine radiography of the abdomen or pelvis must be avoided unless absolutely critical. 
*   **The 10-Day Rule:** For females of reproductive age, non-urgent pelvic or abdominal ionizing imaging should only be performed during the first 10 days of the menstrual cycle. Since ovulation has not yet occurred, this completely prevents the accidental irradiation of an undiagnosed early pregnancy.

## Monitoring and Safety Practices
To ensure these limits are never breached, the **ALARA** principle (As Low As Reasonably Achievable) must be actively practiced by manipulating time, distance, and shielding.

*   **Thermoluminescent Dosimeter (TLD) Badge:** Used to track continuous occupational exposure. It is traditionally worn at chest level to estimate whole-body dose and is sent for reading every 3 months.
*   **Double Badge Technique in Pregnancy:** Pregnant radiation workers must wear a second TLD badge at waist level, underneath the lead apron, to accurately monitor the fetal dose.
*   **Protective Gear:** Lead aprons (typically 0.25 mm to 0.5 mm lead equivalence), thyroid shields, and leaded glass barriers are mandatory to reduce scatter radiation to organs that approach maximum permissible limits.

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
