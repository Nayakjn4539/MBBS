---
status: pending
tags: []
subject: Anesthesia
topic: Airway Management
up: 13
---

# Sternomental Distance

# Sternomental Distance (SMD) in Airway Management

## Definition and Objective
The *Sternomental Distance (SMD)* is a fundamental clinical metric utilized during the pre-anesthetic airway assessment to evaluate a patient's anatomical suitability for direct laryngoscopy and endotracheal intubation. It measures the straight-line distance from the upper border of the manubrium sterni (the sternal notch) to the mentum (the tip of the chin). This measurement allows the anesthesiologist to accurately estimate both the mobility of the cervical spine and the physical compliance of the submandibular space.

## Technique of Accurate Measurement
To obtain a reliable sternomental distance, the patient must be positioned strictly according to assessment guidelines:
* **Patient Position**: The patient should be seated comfortably or positioned supine on the examination bed.
* **Head Posture**: The head and neck must be *fully extended* backward at the atlanto-occipital joint to stretch the anterior neck structures.
* **Mouth Position**: The mouth must remain completely *closed* during the measurement process.
* **Execution**: Using a measuring tape or ruler, record the exact distance from the tip of the mentum to the superior notch of the manubrium sterni.

## Clinical Significance and Interpretive Values
The sternomental distance acts as an objective predictor of a potentially difficult airway. A shortened distance indicates that the alignment of the oral, pharyngeal, and laryngeal axes will be mechanically restricted, making the anterior displacement of soft tissues and the visualization of the glottic opening via direct laryngoscopy highly challenging. 

| Measurement Parameter | Clinical Interpretation | Clinical Implications |
| :--- | :--- | :--- |
| **Greater than 12.5 to 13.5 cm** | Normal SMD | Predicts an **easy** or uncomplicated direct laryngoscopy and intubation. <br><ul><li>Indicates adequate cervical extension.</li><li>Suggests sufficient submandibular space to physically displace the tongue and soft tissues with the laryngoscope blade.</li></ul> |
| **Less than 12.5 cm** | Abnormal / Shortened SMD | Predicts a **difficult** laryngoscopy and endotracheal intubation. <br><ul><li>Signals inadequate neck extension, often less than 35 degrees.</li><li>Restricted space prevents the alignment of the airway axes.</li></ul> |

*Note: The exact clinical cut-off for identifying a difficult airway is universally recognized as a sternomental distance of less than 12.5 cm when the head is fully extended and the mouth is closed.*

## Pathophysiology of a Shortened SMD
When a patient presents with an SMD of less than 12.5 cm, it typically reflects underlying anatomical constraints or pathological restrictions:
1. **Limited Atlanto-Occipital Extension**: Conditions such as cervical arthritis, prior cervical spinal fusion, or ankylosing spondylitis severely restrict the ability to place the head in the optimal "sniffing" position. Without this extension, the oral and pharyngeal axes cannot align.
2. **Decreased Submandibular Compliance**: The physical space where the tongue and pharyngeal tissues must be displaced during laryngoscopy is drastically reduced. 
3. **Associated Findings**: A shortened SMD rarely exists in isolation; it often coexists with other signs of a difficult airway, such as a short and thick neck, a receding mandible (micrognathia), a large tongue, and a limited thyromental distance.

## Memory Aid (Mnemonic)
To easily recall the significance of the Sternomental Distance and its specific numerical cut-off, use the mnemonic **SMD 12.5**:

* **S**hort
* **M**easurements
* **D**emand **12.5** cm

*Explanation*: If the measurement is "short" (under 12.5 cm), it "demands" that you prepare your difficult airway cart! Always ensure you have alternative difficult airway equipment readily available, such as a video laryngoscope, a supraglottic airway device (like an LMA), or a flexible fiberoptic bronchoscope, before inducing anesthesia.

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
