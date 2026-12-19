---
status: pending
tags: []
subject: Radiology
topic: Head And Neck
up: 157
---
# Normal Neck CT

**Technical Considerations for Neck CT**
Obtaining a high-quality neck CT requires specific technical adjustments to navigate the complex bony and soft tissue anatomy of the region.

*   **Patient Maneuvers:** Having the patient perform a modified Valsalva maneuver during the scan is highly beneficial. This distends the airways, allowing for a much clearer visualization of the internal structures and mucosal surfaces of the larynx.
*   **Collimation and Gantry Angulation:** While older scanners utilized gantry angulation (tilting toward the feet anteriorly to avoid the mandible or reduce shoulder streak artifacts), modern multislice CT achieves the best results using a straight gantry with thin-slice collimation, typically between 1.0 mm and 2.5 mm.
*   **Contrast Administration:** To minimize dense streak artifacts in the brachiocephalic vein, a lower iodine concentration of contrast (around 200 to 250 mg I/ml) should be utilized.
*   **Normal Vascular Variants:** It is completely normal to observe contrast refluxing into the small cervical veins or to see small air bubbles introduced via the intravenous cannula; these should not be confused with pathology.
*   **Radiation Dose:** A single CT scan of the neck delivers a skin entry radiation dose of approximately 20 to 40 mGy, meaning the scan must always be clinically justified.

***

**Anatomical Triangles of the Neck**
The neck is fundamentally divided by the sternocleidomastoid (SCM) muscle into two major triangles, which are further compartmentalized by smaller muscle bellies.

1.  **Anterior Triangle** (Anterior to the SCM): Divided horizontally by the hyoid bone into suprahyoid and infrahyoid regions.
    *   *Suprahyoid Compartment:* Subdivided by the anterior belly of the digastric muscle into the **submental** and **submandibular triangles**. This region houses the sublingual and submandibular salivary glands.
    *   *Infrahyoid Compartment:* Subdivided by the superior belly of the omohyoid muscle into the **anterior muscular triangle** and the **posterolateral carotid triangle**.
2.  **Posterior Triangle** (Posterior to the SCM): Divided by the inferior belly of the omohyoid muscle into the **inferior subclavian triangle** and the **superoposterior occipital triangle**.

***

**Deep Fascial Spaces of the Neck**
Fascial spaces are critical boundaries on CT imaging, as they naturally contain and guide the spread of infections and neoplasms.

| Fascial Space | Anatomical Boundaries & Features | Normal Contents & Imaging Characteristics |
|---|---|---|
| **Carotid Space** | Enclosed by the carotid sheath (derived from deep cervical fascia).<br> • Extends from the skull base down to the aortic arch. | • Carotid artery and Internal jugular vein.<br> • Vagus nerve (CN X) and Sympathetic chain.<br> • Deep cervical lymph nodes. |
| **Visceral Space** | Located medial to the carotid space and crosses the midline.<br> • Invested by the middle layer of deep cervical fascia.<br> • Extends from the hyoid bone downwards. | • Larynx, trachea, hypopharynx, and esophagus.<br> • Thyroid and parathyroid glands.<br> • Paratracheal lymph nodes and recurrent laryngeal nerves. |
| **Posterior Cervical Space** | Lies posterior to the carotid space within the posterior triangle. | • Fat (this is the most common site for a neck lipoma).<br> • Spinal accessory nerve (CN XI).<br> • Level V lymph nodes and distal brachial plexus. |
| **Retropharyngeal Space** | Lies posterior to the pharynx and anterior to the prevertebral muscles.<br> • Focal masses are usually found high up, medial to the carotid arteries. | • Below the level of the hyoid bone, this space normally contains **only fat** (primary tumors originating here are extremely rare). |

***

**Specific Visceral Anatomy on CT**

**The Thyroid Gland**
*   The thyroid gland stands out naturally on non-contrast CT. It appears hyperattenuating (brighter than surrounding muscles) due to its physiological accumulation of iodine.

**The Airway and Larynx**
The airway lumen undergoes predictable morphological changes on axial CT slices as you move cranially to caudally:
*   **Above the Hypopharynx:** The airway is bisected anteriorly by the crescent-shaped epiglottis.
*   **Valleculae:** Delineated clearly by the median and lateral glossoepiglottic folds.
*   **Sub-vallecular Level:** The airway assumes a distinct triangular shape.
*   **True Vocal Cords:** At this level, the airway forms a characteristic diamond shape when the vocal cords are fully abducted.

***

**Normal Cervical Lymph Nodes**
Accurate evaluation of lymph nodes requires differentiating normal physiological size from pathological enlargement.

*   **Size Variation by Level:** Normal nodes in the upper neck are typically larger than those in the lower neck, a physiological adaptation to a lifetime of recurrent benign throat infections.
*   **Size Criteria for Abnormality:** 
    *   Generally, a cervical lymph node is considered abnormal if its maximum short-axis diameter is **> 10 mm (1 cm)**.
    *   *Crucial Exception:* Lymph nodes located in the **jugulodigastric region** can normally measure up to **15 mm (1.5 cm)** in the short axis.
*   **Shape Characteristics:** Normal or reactive nodes tend to be oval or flat (short/long axis ratio < 0.5). However, be aware that normal submandibular and parotid nodes are frequently round.

***

**Prevertebral Soft Tissues**
Evaluating prevertebral soft tissue thickness is a fundamental safety check on CT scout images and lateral radiographs to rapidly identify hidden swelling or hematoma.

**Mnemonic:** *At C3, it’s a lucky 7. At C7, it’s blackjack 21.*
You can also visualize the Roman numerals **VII (7)** and **XXI (21)** holding up a Greek column (the spine).

*   **At the C3 level:** Soft tissue thickness must be **< 7 mm**.
*   **At the C7 level:** Soft tissue thickness must be **< 21 mm**.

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
