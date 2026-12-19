---
status: pending
tags: []
subject: Anatomy
topic: Neck
up: 1109
---
# Styloglossus Muscle

The **styloglossus** is one of the four extrinsic muscles of the [[Tongue]]. It is a slender, paired muscle that connects the styloid process to the tongue, playing a crucial role in the precise movements required for swallowing and articulation. It is also a key component of the Styloid apparatus.

#### Muscle Attachments, Nerve Supply, and Action

| Feature | Description |
| :--- | :--- |
| **Origin** | Anterior surface of the Styloid process (near its apex) and the adjacent stylohyoid ligament |
| **Insertion** | Side of the tongue, interdigitating with the inferior longitudinal muscle and the [[Hyoglossus muscle]] |
| **Nerve Supply** | Motor innervation by the [[Hypoglossal nerve]] (Cranial Nerve XII) |
| **Action** | Elevates and retracts the tongue |

#### Anatomical Relations
The styloglossus has important neurovascular and muscular relationships as it courses through the neck and submandibular region:
*   **Course:** It passes downwards and forwards from the styloid process to reach the side of the tongue.
*   **Arterial Relations:** As it descends, it passes *between* the internal and external carotid arteries. 
*   **Muscular Relations:** 
    *   It forms a **superficial relation** to the hyoglossus muscle.
    *   It lies deep to the lower part of the parotid gland.
*   **Glandular/Nervous Relations:** It runs closely with the glossopharyngeal nerve (CN IX) and is a superior relation to the submandibular ganglion.

> [!warning] Diagram Alert
> lateral view of the neck and oral cavity demonstrating the origin of the styloglossus from the styloid process descending to its insertion on the lateral aspect of the tongue

#### Embryology
Like all muscles of the tongue (except the palatoglossus), the styloglossus develops from the **occipital myotomes**. The myoblasts migrate forward into the developing tongue, dragging their nerve supply—the hypoglossal nerve (CN XII)—along with them. 

#### Clinical Anatomy
*   **Hypoglossal Nerve Lesion:** Because the styloglossus is supplied by the hypoglossal nerve, injury to this nerve (e.g., during neck surgeries like carotid endarterectomy or tumor resections) will lead to paralysis of the styloglossus on the ipsilateral side. When the patient protrudes their tongue, it will deviate *towards* the side of the lesion due to the unopposed action of the contralateral genioglossus muscle.
*   **Block Dissection of the Neck:** The muscle and its nerve supply must be carefully identified and protected (unless infiltrated by malignancy) during radical neck dissections for tongue carcinoma. 

#### Mnemonic for Styloglossus Action
To remember the action of the **S**tyloglossus:
*   **S**tyloglossus **S**weeps the tongue **S**uperiorly and backward! (Elevation and Retraction).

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
