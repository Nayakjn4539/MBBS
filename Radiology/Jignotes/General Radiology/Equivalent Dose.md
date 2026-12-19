---
status: pending
tags: []
subject: Radiology
topic: General Radiology
up: 11
---

# Equivalent Dose

**Definition and Core Concept**
Equivalent dose is a dosimetric quantity used in radiology and radiation physics to represent the *biological impact* or effectiveness of various types of ionizing radiation on human tissue. 

While the *Absorbed Dose* measures the physical amount of energy deposited per unit mass of tissue, the Equivalent Dose accounts for the fact that different types of radiation (e.g., X-rays vs. Alpha particles) produce different levels of biological damage even when the absorbed dose is identical. 

**Formula for Equivalent Dose**
Equivalent Dose is calculated by multiplying the absorbed dose by a specific modifying factor related to the radiation type. 

**H = D × wR** (or **HT = D × WR**)

*   **H (or HT)** = Equivalent Dose.
*   **D** = Absorbed Dose (measured in Gray or Rad).
*   **wR (or WR)** = Radiation Weighting Factor (formerly known as the Quality Factor).

### Units of Measurement
Understanding the units is crucial for exams and clinical practice. The unit *Rem* was traditionally used but has now been largely replaced by the *Sievert* in the Systeme Internationale (SI).

| Quantity | SI Unit | Conventional Unit | Conversion & Notes |
| --- | --- | --- | --- |
| **Absorbed Dose** | Gray (Gy) | Rad | 1 Gy = 100 Rad <br> 1 Gy = 1 J/kg. |
| **Equivalent Dose** | Sievert (Sv) | Rem (Radiation Equivalent Man) | 1 Sv = 100 Rem <br> 1 mSv = 100 mrem <br> 1 Sv = 1 J/kg. |

**💡 Funny & Easy Mnemonic:** 
**S**ievert **S**cales **S**everity! (Equivalent dose uses **S**ieverts to **S**cale the biological **S**everity of the radiation type).
To remember the conversion: **S**ievert has a **V**, think **V**ery large! (1 Sv is a massive 100 Rem). 

### Radiation Weighting Factor (wR) / Quality Factor
The Radiation Weighting Factor (wR) dictates how damaging a specific particle or photon is based on its Linear Energy Transfer (LET). High LET radiation (like Alpha particles) causes significantly more biological damage (like irreparable double-strand DNA breaks) than low LET radiation (like X-rays). 

| Radiation Type | Radiation Weighting Factor (wR) / Quality Factor |
| --- | --- |
| **Photons** (X-rays, Gamma rays) <br> **Electrons** (Beta particles) | **1**. |
| **Protons** | **5 to 10**. |
| **Neutrons** | **5 to 20** <br> *(Highly dependent on energy: peaks at 20 for 100 keV–2 MeV)*. |
| **Alpha particles** & multiple charged particles | **20**. |

**💡 Mnemonic for Weighting Factors:** 
**X**-rays are **1**nferior, **A**lphas are **20**rrible! 
*(X-rays have a factor of 1, Alpha particles have a factor of 20, making them 20 times more biologically destructive for the same absorbed energy).*

### Clinical Significance in General Radiology
*   **1 to 1 Ratio for X-Rays:** Because diagnostic radiology relies primarily on X-rays, the radiation weighting factor is exactly 1. Therefore, in routine X-ray and CT imaging, the Absorbed Dose (in Gray) is numerically equal to the Equivalent Dose (in Sievert).
*   **Stepping Stone to Effective Dose:** Equivalent Dose standardizes the *type of radiation*. To understand the actual risk to the patient, radiologists must go one step further and calculate the **Effective Dose**. The Effective Dose takes the Equivalent Dose and multiplies it by the *Tissue Weighting Factor (WT)* to account for the varying radiosensitivity of different organs (e.g., gonads vs. skin).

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
