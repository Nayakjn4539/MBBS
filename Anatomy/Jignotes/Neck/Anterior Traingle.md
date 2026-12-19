---
status: pending
tags: []
subject: Anatomy
topic: Neck
up: 1094
---
# Anterior Traingle

### Boundaries of the Anterior Triangle

The anterior triangle of the neck is a prominent anatomical space located on the front of the neck. It is defined by the following boundaries:
*   **Anteriorly:** The anterior median line of the neck.
*   **Posteriorly:** The anterior border of the Sternocleidomastoid muscle.
*   **Superiorly (Base):** The base of the mandible and a line joining the angle of the mandible to the mastoid process.
*   **Apex:** Directed downwards, located at the manubrium sterni in the lower part of the neck.

> [!warning] Diagram Alert
> A schematic drawing showing the anterior and posterior triangles of the neck, highlighting the sternocleidomastoid muscle, mandible, and midline as key boundaries

---

### Subdivisions of the Anterior Triangle

The anterior triangle is further subdivided into four smaller triangles by the crossing of two muscles: the digastric muscle and the superior belly of the omohyoid muscle. 

These four subdivisions are:
1.  **Submental Triangle** 
2.  **Digastric (Submandibular) Triangle**
3.  **Carotid Triangle**
4.  **Muscular Triangle**

---

### 1. Submental Triangle

The submental triangle is a single, median triangle situated centrally under the chin.

| Feature | Description |
| :--- | :--- |
| **Sides** | Anterior bellies of the right and left digastric muscles. |
| **Base** | Body of the [[Hyoid bone]]. |
| **Apex** | The chin (symphysis menti). |
| **Floor** | Formed by the right and left mylohyoid muscles and their median raphe. |
| **Contents** | Submental lymph nodes, submental artery, and the commencement of the anterior jugular veins. |

---

### 2. Digastric (Submandibular) Triangle

Located below the base of the mandible, this triangle is a paired structure on either side of the neck.

| Feature | Description |
| :--- | :--- |
| **Anteroinferior Boundary** | Anterior belly of the digastric muscle. |
| **Posteroinferior Boundary** | Posterior belly of the digastric muscle and the stylohyoid muscle. |
| **Superior Boundary (Base)** | Base of the mandible and a line joining the angle of the mandible to the mastoid process. |
| **Floor** | Mylohyoid muscle (anteriorly), hyoglossus muscle (posteriorly), and a small part of the middle constrictor of the pharynx. |

**Contents of the Digastric Triangle:**
*   *Anterior Part:* Superficial part of the submandibular salivary gland, facial vein (superficial), submandibular lymph nodes, facial artery (deep), submental artery, mylohyoid nerve and vessels, and the hypoglossal nerve.
*   *Posterior Part:* Lower part of the parotid gland, [[External carotid artery]] (before it enters the parotid gland), internal carotid artery, internal jugular vein, vagus nerve, styloglossus, stylopharyngeus, and the glossopharyngeal nerve.

---

### 3. Carotid Triangle

This triangle is of major clinical and surgical importance because it contains the major vascular structures of the neck.

| Feature | Description |
| :--- | :--- |
| **Anterosuperior Boundary** | Posterior belly of the digastric muscle and the stylohyoid muscle. |
| **Anteroinferior Boundary** | Superior belly of the omohyoid muscle. |
| **Posterior Boundary** | Anterior border of the sternocleidomastoid muscle. |
| **Floor** | Parts of the middle pharyngeal constrictor, inferior pharyngeal constrictor, and thyrohyoid membrane. |

**Contents of the Carotid Triangle:**
*   **Arteries:** Common carotid artery (with carotid sinus and body), internal carotid artery, and the external carotid artery along with its major branches.
*   **Veins:** Internal jugular vein and its tributaries.
*   **Nerves:** Vagus nerve (CN X), superior laryngeal nerve, hypoglossal nerve (CN XII), sympathetic trunk, and the [[Ansa cervicalis]].

> **Mnemonic for the branches of the External Carotid Artery:**
> ***S**ome **A**natomists **L**ike **F**reaking **O**ut **P**oor **M**edical **S**tudents*
> *   **S**uperior thyroid
> *   **A**scending pharyngeal
> *   **L**ingual
> *   **F**acial
> *   **O**ccipital
> *   **P**osterior auricular
> *   **M**axillary
> *   **S**uperficial temporal

---

### 4. Muscular Triangle

The muscular triangle is positioned in the lower anterior part of the neck and primarily contains the strap muscles and midline viscera.

| Feature | Description |
| :--- | :--- |
| **Anterior Boundary** | Anterior median line of the neck from the hyoid bone to the sternum. |
| **Posterosuperior Boundary** | Superior belly of the omohyoid muscle. |
| **Posteroinferior Boundary** | Lower part of the anterior border of the sternocleidomastoid muscle. |
| **Contents** | Infrahyoid muscles (sternohyoid, sternothyroid, thyrohyoid, omohyoid). Deep structures include the thyroid gland, parathyroid glands, trachea, and esophagus. |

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
