---
status: pending
tags: []
subject: Radiology
topic: Mri
up: 57
---

# STIR Sequence

# STIR Sequence (Short Tau Inversion Recovery)

**Short Tau Inversion Recovery (STIR)** is a highly sensitive inversion recovery MRI pulse sequence primarily designed for **fat suppression**. By nullifying the signal from fat, it dramatically increases the conspicuity of fluid-rich pathologies, making them stand out against a dark background.

### Core Principles and Mechanism
* **The Null Point:** STIR utilizes a very short Inversion Time (TI), typically around 125 ms, which corresponds to the exact null point (zero signal) of fat. 
* **Pulse Timing:** It pairs this short TI with a long Repetition Time (TR), often around 2500 ms.
* **Additive Contrast:** The sequence displays additive T1 and T2 contrast along with fat suppression, making it exceptionally sensitive to pathological changes like edema.

*Easy to Remember Mnemonic:*
*Think of STIR as* **T2 minus Fat**. 
*Pathology (which is usually fluid or edema-rich) remains **bright white**, while the background fat becomes **pitch black**.*

### Major Clinical Applications
The STIR sequence is predominantly used in locations where fat is a confounding factor that limits image contrast, most notably in **musculoskeletal and body imaging**. 

* **Bone Marrow Edema:** It is the gold standard for identifying marrow edema in conditions such as stress fractures, avascular necrosis, early osteomyelitis, and Perthes disease.
* **Trauma and Sports Injuries:** Highly effective in demonstrating post-traumatic changes including bone bruises, muscle tears or contusions, tenosynovitis, and ligament/tendon tears.
* **Infection and Inflammation:** Fluid-rich inflammatory exudates become vividly bright against the suppressed dark fat.
* **Tumor Characterization:** Useful for characterizing soft-tissue tumors of fatty origin, such as lipomas, by confirming the suppression of the fat signal within the lesion.
* **Metallic Implants:** STIR is highly robust against magnetic field inhomogeneities and can be utilized across all magnet field strengths. It is the preferred fat-suppression technique over spectral presaturation when **susceptibility artifacts** are present, such as in patients with orthopedic prosthetic implants or postsurgical changes.
* **Artifact Reduction:** Effectively eliminates chemical shift artifacts.

### Crucial Limitations and Pitfalls
* **NEVER Use Post-Gadolinium:** Intravenous gadolinium contrast shortens the T1 relaxation time of the tissues it enters. Because STIR suppresses *all* tissues with a short T1 (not just fat), it will inadvertently suppress the signal from the gadolinium-enhancing pathology, rendering the contrast injection completely pointless. 
* **Reduced Specificity:** While highly sensitive, STIR has lower specificity for tissue characterization compared to standard T1 and T2-weighted images.
* **Non-Selective Suppression:** Because the suppression is based entirely on relaxation time values rather than chemical shift, STIR will suppress the signal of *any* tissue with a T1 similar to fat, such as certain proteinaceous fluids or subacute hemorrhage.

### Signal Characteristics in Bone and Marrow

| Tissue / Pathology | T1-Weighted Appearance | T2-Weighted Appearance | STIR Appearance |
| :--- | :--- | :--- | :--- |
| **Normal Cortex** | Low signal | Low signal | Low signal |
| **Normal Medulla (Fatty)** | Very bright | Less bright | **Low signal (Suppressed)** |
| **Edematous Cortex** | Low signal | Bright | **Very bright** |
| **Edematous Medulla** | Lowered signal | Bright | **Very bright** |

<br>
*Note: This signal pattern demonstrates how STIR flips the bright signal of normal fatty marrow to dark, while making edematous pathology intensely bright.*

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
