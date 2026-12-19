---
status: pending
tags: []
subject: Physiology
topic: Motor System
up: 1229
---
# Dejerine Area

*Please note: The information provided below regarding Dejerine's anatomical and clinical contributions relies on external medical knowledge to fully address your query. You may want to independently verify this information.*

### Dejerine Syndrome (Medial Medullary Syndrome)
The most prominent association of the name "Dejerine" within the motor system is **Dejerine Syndrome**, a classic brainstem stroke syndrome affecting critical descending motor pathways. 

#### Pathophysiology and Vascular Supply
*   **Etiology:** Occlusion of the anterior spinal artery or the paramedian branches of the vertebral artery.
*   **Location:** Infarction occurs in the medial portion of the medulla oblongata.

#### Motor and Sensory Deficits
The syndrome classically presents with a triad of deficits due to the involvement of three specific medial structures:

| Damaged Structure | Function | Clinical Deficit (Motor/Sensory) |
| :--- | :--- | :--- |
| **Medullary Pyramid** | Contains the descending corticospinal tract before decussation. | Contralateral spastic hemiparesis or [[hemiplegia]] (Upper Motor Neuron lesion signs below the neck). |
| **Hypoglossal Nucleus (CN XII)** | Provides motor innervation to the intrinsic and extrinsic muscles of the tongue. | Ipsilateral flaccid paralysis of the tongue. Tongue deviates *towards* the side of the lesion. |
| **Medial Lemniscus** | Ascending sensory tract (dorsal column pathway). | Contralateral loss of conscious proprioception, vibration, and fine touch. |

> [!warning] Diagram Alert
> cross section of the medulla oblongata showing the structures involved in dejerine syndrome

> **Mnemonic:** Remember the **"3 M's of the Medial Medulla"** to easily recall the structures involved in Dejerine Syndrome:
> *   **M**otor pathway (Corticospinal tract) $\rightarrow$ Contralateral weakness
> *   **M**edial Lemniscus $\rightarrow$ Contralateral proprioception/vibration loss
> *   **M**otor nucleus of XII ([[Hypoglossal nerve]]) $\rightarrow$ Ipsilateral tongue weakness

---

### Deiters Nucleus (Lateral Vestibular Nucleus) - A Common Confusion
In the context of the motor system, students frequently confuse "Dejerine" with **Deiters' Nucleus**, which is highly relevant to motor control.

*   **Anatomy:** Located at the pontomedullary junction.
*   **Motor Function:** It gives rise to the **[[lateral vestibulospinal tract]]**, an important descending motor pathway of the extrapyramidal system.
*   **Mechanism:** It strongly facilitates ipsilateral [[alpha motor neurons]] and [[gamma motor neurons]] that supply extensor (antigravity) muscles to maintain posture.
*   **Clinical Correlation:** If a severe lesion severs the brainstem below the red nucleus but above the vestibular nuclei (midcollicular lesion), cortical inhibition is lost. The unopposed extensor drive from Deiters' nucleus results in **[[decerebrate rigidity]]** (abnormal extension of all four limbs).

---

### The True "Area of Dejerine" (Language & Cognition)
If referring strictly to a cortical "area," Dejerine is anatomically associated with language rather than the primary motor system.
*   **Location:** The angular gyrus (Brodmann area 39) in the parietal lobe and the splenium of the [[corpus callosum]].
*   **Function:** Integration of visual and linguistic information.
*   **Clinical Correlation:** Lesions here cause **Alexia without Agraphia** (Dejerine's syndrome of reading), where a patient retains intact motor function to write but loses the cognitive ability to read what they have just written.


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
