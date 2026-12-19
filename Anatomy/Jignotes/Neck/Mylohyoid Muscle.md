---
status: pending
tags: []
subject: Anatomy
topic: Neck
up: 1106
---
# Mylohyoid Muscle

The mylohyoid muscle is a flat, paired, triangular muscle situated in the neck that plays a critical role in forming the structural foundation of the mouth. Anatomically, it is classified under the suprahyoid muscles and constitutes the second muscular layer of this region (the first layer being the digastric and stylohyoid muscles). 

#### Attachments, Innervation, and Action

The fundamental characteristics of the mylohyoid muscle are summarized in the table below:

| Feature | Description |
| :--- | :--- |
| **Origin** | Arises from the mylohyoid line on the inner surface of the mandible. |
| **Insertion** | The posterior fibers insert into the body of the [[Hyoid bone]], while the middle and anterior fibers join their contralateral counterpart at the midline fibrous raphe. |
| **Nerve Supply** | Nerve to mylohyoid, a branch of the inferior alveolar nerve (from the Mandibular nerve V3). |
| **Action** | Elevates the Floor of the oral cavity during the first stage of swallowing, elevates the hyoid bone, and can depress the mandible when the hyoid bone is fixed. |

#### Embryological Derivation
Developmentally, the mylohyoid muscle arises from the mesoderm of the first Pharyngeal arch (mandibular arch). Consistent with its embryological origin, it is innervated by the post-trematic nerve of the first arch, which is the mandibular division of the trigeminal nerve. 

#### Topography and Clinical Significance 

**1. Formation of the Floor of the Mouth**
The right and left mylohyoid muscles, uniting at the median raphe, collectively form a muscular sling or diaphragm that defines the inferior limit of the floor of the oral cavity. 

**2. Relation to the Triangles of the Neck**
*   **Submental Triangle:** The floor of the submental triangle is directly formed by the two mylohyoid muscles and their median raphe.
*   **Digastric Triangle:** The anterior part of the floor of the digastric triangle is formed by the mylohyoid muscle, whereas the posterior part is formed by the hyoglossus.

**3. Division of the Submandibular Gland**
A major anatomical landmark feature of the mylohyoid muscle is that its posterior free border physically divides the [[Submandibular gland]] into a larger superficial part and a smaller deep part. 

#### Detailed Anatomical Relations
The mylohyoid is strategically located, acting as a partition between the neck and the oral cavity. Its relations are divided into superficial (inferior) and deep (superior) structures.

*   **Superficial (Inferior) Relations:**
    *   Anterior belly of the digastric muscle.
    *   Superficial part of the submandibular salivary gland.
    *   Mylohyoid nerve and vessels.
    *   Submental branch of the facial artery.

*   **Deep (Superior) Relations:**
    *   Hyoglossus and genioglossus muscles.
    *   Sublingual salivary gland.
    *   Lingual nerve and submandibular ganglion.
    *   Deep part of the submandibular salivary gland and the submandibular duct (Wharton's duct).
    *   Hypoglossal nerve (CN XII) and venae comitantes hypoglossi.

> [!warning] Diagram Alert
> coronal section of the floor of the mouth showing the mylohyoid muscle forming a sling, dividing the submandibular gland, and its superficial and deep relations

***

**Mnemonic for Nerves Related to the Mandible (including the Mylohyoid):**
To remember the nerves intimately related to the mandible, use **M3LIA**:
*   **M**asseteric nerve
*   **M**ental nerve
*   **M**ylohyoid nerve (Nerve to mylohyoid)
*   **L**ingual nerve
*   **I**nferior alveolar nerve
*   **A**uriculotemporal nerve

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
