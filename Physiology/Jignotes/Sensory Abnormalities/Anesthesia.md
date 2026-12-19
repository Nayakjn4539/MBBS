---
status: pending
tags: []
subject: Physiology
topic: Sensory Abnormalities
up: 1208
---

# Anesthesia

### Overview of Anesthesia and Related Sensory Abnormalities

**Anesthesia** refers to the complete loss of all modalities of sensation in a particular area of the body. It is typically caused by lesions in the sensory pathways, peripheral nerves, or pharmacological blockade. It is distinct from **[[Analgesia]]**, which is defined strictly as the complete loss of pain sensation (often without the loss of other sensory modalities like touch or pressure).

### Dissociated Anesthesia

Dissociated Anesthesia is a highly specific, hallmark clinical manifestation of certain spinal cord and brainstem pathologies. 

*   **Definition:** A condition where the sensation of pain and temperature is lost, but the sensation of touch and tactile sensibility is preserved. 

#### Physiological Basis
The unique presentation of Dissociated Anesthesia relies entirely on the anatomical separation of different ascending sensory pathways within the spinal cord:
*   **Spared Touch Sensation:** The fibers of the dorsal column pathway (which carry fine touch, vibration, and proprioception) ascend ipsilaterally in the periphery of the spinal cord. Because they are located further away from the center of the cord, they are spared from centrally expanding lesions.
*   **Lost Pain and Temperature Sensation:** The fibers of the [[anterolateral system]] (such as the spinothalamic tract), which carry pain and temperature sensations, decussate (cross over) in front of the central canal via the anterior white commissure. Centrally located lesions in the grey matter destroy these crossing fibers, causing a bilateral loss of pain and temperature sensation at the affected levels.

> [!warning] Diagram Alert
> Cross-section of the spinal cord showing a centrally expanding lesion compressing the crossing fibers of the spinothalamic tract while sparing the dorsal columns

#### Causes of Dissociated Anesthesia
1. **[[Syringomyelia]]**: A fluid-filled cyst (syrinx) forms within the spinal cord, expanding outward from the central canal.
2. **Intramedullary tumors**: Tumors growing within the spinal cord tissue that compress the crossing sensory fibers.
3. **Brainstem lesions** (e.g., **Syringobulbia**): Slit-like fluid cavities in the brainstem.
4. **[[Thrombosis]]** of the **posterior inferior cerebellar artery** (PICA).

> **Mnemonic to remember the causes of Dissociated Anesthesia:**
> **PITS**
> **P** – **Posterior inferior cerebellar artery thrombosis**
> **I** – **Intramedullary tumors**
> **T** – **Tumors/Tract lesions** (Brainstem lesions like Syringobulbia)
> **S** – **Syringomyelia**

### Other Clinical Syndromes Presenting with Sensory Loss (Anesthesia/Analgesia)

Various lesions along the neuroaxis will cause distinctly patterned areas of anesthesia or sensory deficits:

*   **[[Brown-Séquard syndrome]] (Hemisection of the Spinal Cord):** Causes loss of proprioceptive sensations on the ipsilateral side (due to dorsal column damage) and loss of pain and temperature on the contralateral side (due to spinothalamic tract damage). 
*   **Brainstem Lesions (Medullary):** Lesions in the upper medulla can affect the descending trigeminal tract and the crossed lateral spinothalamic tract. This produces a "crossed sensory loss" characterized by anesthesia to pain and temperature on one side of the face and the opposite side of the body.
*   **[[Thalamic Syndrome]]:** Typically involves a loss or severe alteration of sensation on the contralateral side, sometimes converting innocuous stimuli to severe pain (features of allodynia and hyperpathia).

### Terminology Table for Sensory Abnormalities

| Sensory Abnormality | Definition |
| :--- | :--- |
| **Anesthesia** | Complete loss of all forms of sensation. |
| **Analgesia** | Complete loss of exclusively pain sensation. |
| **Dissociated Anesthesia** | Loss of pain/temperature with preserved touch/proprioception. |
| **Hypoalgesia** | Decreased sensitivity and raised threshold to painful stimuli. |
| **[[Hyperalgesia]]** | Increased sensitivity and lowered threshold to painful stimuli. |
| **Allodynia** | A state in which non-painful stimuli (like light touch) elicit pain. |
| **Astereognosis** | Inability to identify familiar objects by touch with eyes closed. |

### Pharmacological Local Anesthesia
While pathological conditions cause abnormal anesthesia, temporary, localized anesthesia can be induced for medical interventions via local anesthetics (e.g., [[lidocaine]], bupivacaine, [[cocaine]]).

*   **Mechanism of Action:** Blockade of voltage-gated Na+ channels on the nerve cell membrane, which prevents [[action potential]] generation and conduction in sensory nerve fibers.
*   **Differential Nerve Block:** Local anesthetics depress transmission in smaller, unmyelinated **group C fibers** (carrying slow pain and temperature) *before* they affect the larger, myelinated **group A fibers** (carrying touch and motor function).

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
