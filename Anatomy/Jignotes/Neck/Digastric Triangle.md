---
status: pending
tags: []
subject: Anatomy
topic: Neck
up: 1096
---
# Digastric Triangle

### Boundaries of the Digastric Triangle

The digastric triangle is a subdivision of the anterior triangle of the neck. It is bounded by the muscles of the suprahyoid region and the lower jaw. 

| Boundary | Anatomical Structure |
| :--- | :--- |
| **Anteroinferior** | Anterior belly of the digastric muscle. |
| **Posteroinferior** | Posterior belly of the digastric muscle and the stylohyoid muscle. |
| **Superior (Base)** | Base of the mandible and an imaginary line joining the angle of the mandible to the mastoid process. |

### Roof of the Triangle

The roof covering the digastric triangle is formed by three distinct anatomical layers from superficial to deep:
1. **Skin**.
2. **Superficial Fascia**, which contains:
   * The platysma muscle.
   * The cervical branch of the facial nerve.
   * The ascending branch of the transverse (anterior) cutaneous nerve of the neck.
3. **Deep Cervical Fascia**, specifically the investing layer, which splits to enclose the submandibular salivary gland.

### Floor of the Triangle

The muscular floor of the digastric triangle is formed by three muscles arrayed from anterior to posterior.

*   The [[mylohyoid muscle]] forms the anterior portion of the floor.
*   The hyoglossus muscle forms the posterior portion of the floor.
*   A small part of the middle constrictor muscle of the pharynx also appears in the deepest part of the floor.

*Mnemonic for the Floor of the Digastric Triangle:*
**"My Hyena Moans"**
*   **My** = **My**lohyoid (Anterior)
*   **Hy**ena = **Hy**oglossus (Posterior)
*   **Moans** = **M**iddle constrictor (Small part)

> [!warning] Diagram Alert
> boundaries and muscular floor of the digastric triangle showing mylohyoid and hyoglossus muscles

### Contents of the Digastric Triangle

The contents of the digastric triangle are highly clinically relevant and are divided into anterior and posterior compartments based on their relationship to the internal structures.

#### Anterior Part of the Triangle
These structures are located superficial to the mylohyoid muscle:
*   **Glandular:** The superficial part of the submandibular salivary gland.
*   **Venous and Lymphatic:** The facial vein and the submandibular lymph nodes lie superficial to the submandibular gland.
*   **Arterial:** The facial artery courses deep to the submandibular gland. The submental artery is also present in this region.
*   **Neural:** The mylohyoid nerve (along with its matching vessels) and the [[hypoglossal nerve]].

#### Posterior Part of the Triangle
The structures in the posterior part are layered from superficial to deepest. 

| Layer | Contents |
| :--- | :--- |
| **Superficial Structures** | Lower part of the parotid gland.<br>The [[external carotid artery]] (before it enters the parotid gland). |
| **Deep Structures** *(Passing between external and internal carotid arteries)* | Styloglossus muscle.<br>Stylopharyngeus muscle.<br>Glossopharyngeal nerve (Cranial Nerve IX).<br>Pharyngeal branch of the vagus nerve (Cranial Nerve X).<br>Styloid process.<br>A part of the parotid gland. |
| **Deepest Structures** | Internal carotid artery.<br>Internal jugular vein.<br>Vagus nerve. |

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
