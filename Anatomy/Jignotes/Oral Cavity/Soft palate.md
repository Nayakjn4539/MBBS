---
status: pending
tags: []
subject: Anatomy
topic: Oral Cavity
up: 1164
---
# Soft palate

The soft palate is a highly mobile, muscular fold suspended from the posterior border of the hard palate. It functions as a dynamic valve that separates the nasopharynx from the oropharynx, acting as the crucial crossroad between the food and air passages during deglutition and speech.

### Gross Anatomy
The soft palate consists of two surfaces and two borders:
*   **Anterior (Oral) Surface:** Concave in shape, facing the oral cavity, and marked by a median raphe.
*   **Posterior (Nasal) Surface:** Convex in shape and continuous superiorly with the floor of the nasal cavity.
*   **Superior Border:** Attached to the posterior border of the hard palate and blends on each side with the lateral wall of the pharynx.
*   **Inferior Border:** A free margin that bounds the pharyngeal isthmus. From its midpoint hangs a conical projection known as the uvula. 

Extending inferiorly and laterally from the base of the uvula are two prominent mucosal folds:
1.  **Palatoglossal arch (Anterior pillar of fauces):** Runs downwards, laterally, and forwards to the side of the tongue. It contains the palatoglossus muscle and forms the lateral boundary of the oropharyngeal isthmus.
2.  **Palatopharyngeal arch (Posterior pillar of fauces):** Runs downwards, laterally, and backwards to the lateral wall of the pharynx. It contains the palatopharyngeus muscle. The palatine tonsils are lodged in the triangular fossa between these two arches.

> [!warning] Diagram Alert
> sagittal section of the oral cavity and pharynx highlighting the soft palate uvula and pillars of fauces

### Composition
The structural basis of the soft palate comprises several layers and components:
*   **Epithelium:** Covered by stratified squamous non-keratinized epithelium on its oral surface and ciliated columnar epithelium on its nasal surface.
*   **Palatine aponeurosis:** This is the flattened tendon of the tensor veli palatini muscle. It forms the strong, fibrous skeletal basis of the soft palate.
*   **Musculature:** Five pairs of muscles attach to or form the soft palate.
*   **Glands and Receptors:** The submucosa contains numerous mucous glands (palatine glands) and scattered taste buds.

### Muscles of the Soft Palate

| Muscle | Origin | Insertion | Action |
| :--- | :--- | :--- | :--- |
| **Tensor veli palatini** | Scaphoid fossa of sphenoid bone, lateral side of cartilaginous auditory tube | Palatine aponeurosis | Tenses the soft palate and opens the auditory tube to equalize air pressure |
| **Levator veli palatini** | Inferior surface of petrous temporal bone, medial lamina of auditory tube | Upper surface of palatine aponeurosis | Elevates the soft palate and closes the pharyngeal isthmus during swallowing |
| **Musculus uvulae** | Posterior nasal spine, palatine aponeurosis | Mucous membrane of the uvula | Pulls up and shortens the uvula |
| **Palatoglossus** | Oral surface of palatine aponeurosis | Side of the tongue | Pulls up the root of the tongue, approximates palatoglossal arches (closes oropharyngeal isthmus) |
| **Palatopharyngeus** | Posterior border of hard palate, palatine aponeurosis | Posterior border of thyroid cartilage lamina, wall of the pharynx | Elevates the wall of the pharynx and shortens it during swallowing |

### Innervation
*   **Motor Supply:** All muscles of the soft palate are supplied by the cranial root of the accessory nerve (XI) via the vagus nerve (X) through the pharyngeal plexus.
    *   *Exception:* The **tensor veli palatini** is supplied by the nerve to the medial pterygoid, a branch of the mandibular nerve (V3).
*   **Sensory Supply:** 
    *   General sensation is carried by the lesser palatine nerves (branches of the maxillary nerve, V2). 
    *   The glossopharyngeal nerve (IX) also supplies sensory fibers to the area around the palatoglossal arches.
*   **Secretomotor Supply:** Postganglionic parasympathetic fibers from the pterygopalatine ganglion innervate the palatine glands.
*   **Taste:** Carried by the lesser palatine nerves to the greater petrosal nerve (branch of facial nerve, VII).

> **Mnemonic for Motor Supply of Soft Palate Muscles:**
> "The **T**ensor is supplied by the **T**rigeminal (V3)."
> *(All other muscles are supplied by the Pharyngeal Plexus / Vagus)*

### Blood and Lymphatic Supply
*   **Arterial Supply:** 
    *   Greater palatine branch of the maxillary artery.
    *   Ascending palatine branch of the facial artery.
    *   Palatine branch of the ascending pharyngeal artery.
*   **Venous Drainage:** Blood drains into the pterygoid and tonsillar venous plexuses.
*   **Lymphatic Drainage:** Drains primarily into the upper deep cervical and retropharyngeal lymph nodes.

### Embryology and Clinical Anatomy
*   **Development:** The soft palate develops from the posterior unossified extensions of the palatal processes (secondary palate) derived from the maxillary processes, which fuse in the midline.
*   **Cleft palate:** A congenital anomaly caused by the failure of the palatine processes to fuse. It can vary in severity from a simple bifid uvula (cleft of the uvula only) to a complete cleft of the soft and hard palate.
*   **Paralysis of the Soft Palate:** Unilateral or bilateral paralysis (often due to vagus nerve lesions) compromises the seal between the oropharynx and nasopharynx. Clinically, this presents as:
    *   Deviation of the uvula *away* from the paralyzed side (pulled by the intact contralateral muscles).
    *   Nasal regurgitation of liquids during swallowing.
    *   A characteristic nasal twang in the voice.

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
