---
status: pending
tags: []
subject: Anatomy
topic: Neuroanatomy
up: 967
---
# Nucleus Ambiguus

### Location and Morphological Features

The **Nucleus Ambiguus** is a complex, elongated group of large motor neurons located deep within the medullary reticular formation. 

*   **Cranial Extent:** Rostrally, it extends as far as the upper limit of the dorsal nucleus of the vagus nerve. It is separated from the facial nerve nucleus by a small collection of cells known as the *retrofacial nucleus*.
*   **Caudal Extent:** Caudally, it lies in line with, but is not continuous with, the nucleus of the spinal accessory nerve.
*   **Topographical Representation:** The neurons within the nucleus are arranged in distinct cellular subgroups that correspond to specific target structures:
    1.  **Rostral Area:** Innervates the esophagus and the musculature of the soft palate.
    2.  **Intermediate Area:** Innervates the constrictor muscles of the pharynx.
    3.  **Caudal Area:** Innervates the individual intrinsic muscles of the larynx.

> [!warning] Diagram Alert
> cross-section of the medulla oblongata showing the deep location of the nucleus ambiguus within the reticular formation relative to the inferior olivary nucleus and cranial nerve rootlets

### Functional Column and Innervation

The nucleus ambiguus belongs to the **Special Visceral Efferent (SVE)** (also known as Branchial Efferent) functional column. This column is responsible for supplying voluntary skeletal muscles derived from the embryonic pharyngeal (branchial) arches.

It gives origin to the motor fibers of three specific cranial nerves:
*   **[[Glossopharyngeal nerve]] (CN IX):** Fibers from the nucleus ambiguus travel via CN IX to exclusively innervate the *stylopharyngeus muscle*.
*   **[[Vagus nerve]] (CN X):** Provides motor innervation to the muscles of the soft palate, pharynx, and larynx.
*   **Cranial part of the [[Accessory nerve]] (CN XI):** These fibers initially emerge as part of CN XI but quickly join the vagus nerve to be distributed to the muscles of the soft palate, pharynx, and larynx. 

*Note: The medullary fibers of the nucleus ambiguus join the vagus nerve, whereas the separate spinal fibers of the accessory nerve traverse the jugular foramen to ultimately supply the sternocleidomastoid and trapezius muscles*.

### Central Connections

*   **Afferent Fibers:** The nucleus ambiguus receives *corticonuclear (corticobulbar) fibers* from both cerebral hemispheres. However, there is a **contralateral preponderance**, meaning the input from the opposite cerebral hemisphere is dominant. 
*   **Reflex Pathways:** It is reciprocally connected to many other brainstem nuclei to coordinate complex reflexes involving swallowing, coughing, and phonation.

### Summary of Efferent Distribution

| Cranial Nerve | Functional Component | Target Musculature |
| :--- | :--- | :--- |
| **CN IX** | SVE / Branchial Efferent | Stylopharyngeus muscle |
| **CN X** | SVE / Branchial Efferent | Muscles of the pharynx, larynx, and soft palate |
| **CN XI (Cranial root)** | SVE / Branchial Efferent | Muscles of the pharynx, larynx, and soft palate (via the vagus nerve) |

*Mnemonic:* To remember the cranial nerves originating from the Nucleus Ambiguus, use the phrase **"9, 10, 11 are Ambiguous"** (referring to cranial nerves IX, X, and XI).

### Clinical Anatomy & Pathologies

**Lateral medullary syndrome (Wallenberg's Syndrome)**
*   **Etiology:** Typically caused by a vascular lesion, such as thrombosis of the posterior inferior cerebellar artery (PICA) or vertebral artery, leading to ischemia of the lateral part of the medulla oblongata.
*   **Clinical Presentation related to Nucleus Ambiguus:** Damage to the nucleus ambiguus in this syndrome results in ipsilateral paralysis of the muscles of the soft palate, pharynx, and larynx.
*   **Signs & Symptoms:** 
    *   **Dysphagia:** Difficulty swallowing due to pharyngeal paralysis.
    *   **Dysarthria:** Slurred speech due to lack of coordination of the palatal and pharyngeal muscles.
    *   **Hoarseness of voice:** Paralysis of the intrinsic laryngeal muscles (vocal cord paralysis).
    *   **Loss of Gag Reflex:** Absent motor limb of the reflex.
    *   On examination, the uvula deviates *away* from the side of the lesion when the patient says "ah".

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
