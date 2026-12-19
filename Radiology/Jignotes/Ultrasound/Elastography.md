---
status: pending
tags: []
subject: Radiology
topic: Ultrasound
up: 40
---

# Elastography

# Elastography in Ultrasound

## Core Principle and Mechanism

Elastography is a recent advancement in ultrasonography designed to evaluate the elasticity, stiffness, or hardness of tissues. It operates on the principle of applying a distorting force, known as stress, to a tissue to move it by a few millimeters. The ultrasound system then generates an image of the tissue's response, known as strain, by comparing the tissue before and after the stress is applied. 

The technical sequence of generating an elastogram involves the following steps:
*   A baseline set of digital radiofrequency (RF) echo data is obtained from the targeted region of interest.
*   The tissue is then compressed, usually by the ultrasound transducer, and a second set of RF echo data is rapidly acquired. 
*   The ultrasound machine cross-correlates these two data sets to detect minute changes in the arrival time of pulses from equivalent tissue volumes. 
*   The tissue strain is specifically detected by tracking the speckle pattern as it changes during this probe-induced distortion.
*   This correlation allows the machine to calculate an estimation of local tissue strain, mapping out the overall tissue stiffness.

## Types of Ultrasound Elastography

There are two primary methods used to apply the necessary stress to the tissues:
1.  **Strain Elastography:** This method involves the manual application of pressure directly using the ultrasound transducer.
2.  **Shear Wave Elastography:** In this advanced method, the pressure is applied automatically and uniformly through the ultrasound beam itself, removing operator dependence for the compression.

## Interpretation of Elastography Images

Elastography provides diagnostic information that mimics clinical palpation but is significantly more sensitive, particularly for deep-seated anatomical structures that cannot be felt by hand. 

*   **Hard Tissues (e.g., Malignancies):** Malignant masses inherently possess greater stiffness compared to benign masses. On standard elastography color maps, these hard, stiff malignancies typically appear dark.
*   **Soft Tissues (e.g., Normal parenchyma):** Normal, pliable soft tissues generally appear light.

## Key Clinical Applications

| Organ System | Clinical Application & Explanation |
| --- | --- |
| **Liver** | - Assessment of the degree of hepatic fibrosis without needing an invasive biopsy <br> - Differentiating benign focal liver lesions from malignant ones. |
| **Breast** | - Enhances the differentiation between benign and malignant breast masses <br> - Malignant masses show increased stiffness compared to surrounding normal tissue or benign cysts. |
| **Prostate** | - Used to distinguish benign prostatic lesions from malignant prostate cancer based on altered tissue stiffness. |

## Exam Memory Aid

To easily remember the core concepts and applications of elastography, use the mnemonic **STIFF LBP** (Stiff Lower Back Pain, playfully repurposed here):

*   **STIFF**ness is what the ultrasound measures (via Strain or Shear wave).
*   **L**iver (Assesses fibrosis and focal lesions).
*   **B**reast (Differentiates hard malignancies from soft benign lumps).
*   **P**rostate (Detects stiff prostate cancers).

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
