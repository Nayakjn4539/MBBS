---
status: pending
tags: []
subject: Anatomy
topic: Neuroanatomy
up: 957
---
# Medial Longitudinal Fasciculus

### Location and Course
The Medial longitudinal fasciculus forms a small tract of nerve fibers situated on each side of the midline throughout the brainstem. It consists of both ascending and descending fibers. Its anatomical relations vary slightly depending on the level of the brainstem:
*   **In the Medulla Oblongata:** It lies posterior to the [[medial lemniscus]] and directly anterior to the hypoglossal nucleus. 
*   **In the Pons:** It is positioned posterior to the medial lemniscus and sits just above the floor of the fourth ventricle on either side of the midline. 
*   **In the Midbrain:** It courses in close relation to the trochlear nucleus and the oculomotor nucleus within the central gray matter. 

> [!warning] Diagram Alert
> cross sections of the midbrain, pons, and medulla showing the central location of the medial longitudinal fasciculus relative to the medial lemniscus and cranial nerve nuclei

### Anatomical Connections
The primary components of this fasciculus form a highly integrated neural network. 
*   **Origin of Fibers:** The majority of the fibers within the bundle arise directly from the [[vestibular nuclei]].
*   **Cranial Nerve Nuclei Integration:** The tract heavily interconnects the nuclei of cranial nerves III (Oculomotor), IV (Trochlear), VI (Abducens), VIII (Vestibulocochlear), and the spinal root of cranial nerve XI (Accessory).
*   **Spinal Cord Connections:** The fibers descend to connect with the anterior horn cells of the spinal cord, specifically those that supply the musculature of the neck.

### Functions
The precise interconnections of the fasciculus allow for highly coordinated motor responses:
*   **Eye and Neck Coordination:** It integrates the movements of the eyes and the neck. 
*   **Vestibular Reflexes:** It coordinates movements of the head and neck in response to sensory stimulation originating from the vestibulocochlear nerve (Cranial Nerve VIII).
*   **Posture and Balance:** By linking visual, vestibular, and motor outputs, it plays a vital role in maintaining the overall equilibrium of the body.

### Clinical Anatomy
Pathology or injury affecting this medial tract manifests uniquely due to its specific functional connections. 
*   **Internuclear ophthalmoplegia:** A hallmark clinical sign of damage to the medial longitudinal fasciculus is internuclear ophthalmoplegia. This presents as a lateral gaze palsy where there is impaired adduction of the eye on the side of the lesion, often accompanied by nystagmus in the abducting contralateral eye. 

### Anatomical Summary Table

| Feature | Description |
| :--- | :--- |
| **Location** | Paramedian, on each side of the midline. |
| **Major Tracts Connected** | Cranial Nerves III, IV, VI, VIII, XI. |
| **Primary Origin** | Vestibular nuclei. |
| **Key Function** | Integrating eye, head, and neck movements; maintaining equilibrium. |
| **Associated Clinical Lesion** | Internuclear ophthalmoplegia. |

**Mnemonic for MLF Connections:**
**"3, 4, 6, 8, 11"** 
*   **3, 4, 6** make the eyes fix (extraocular muscles).
*   **8** relates to your weight (vestibular balance).
*   **11** points to heaven (neck movement via spinal accessory nerve). 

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
