---
status: pending
tags: []
subject: Anatomy
topic: Neck
up: 1107
---
# Geniohyoid Muscle

The **geniohyoid muscle** is a short, narrow, and paired muscle located in the anterior portion of the neck. It belongs to the group of Suprahyoid muscles and is situated deep in the floor of the mouth, playing a vital role in swallowing and jaw movement. 

#### Anatomical Profile
The fundamental anatomical features of the geniohyoid muscle are outlined in the table below:

| Feature | Anatomical Description |
| :--- | :--- |
| **Origin** | Inferior mental spine (genial tubercle) of the [[Mandible]] |
| **Insertion** | Anterior surface of the body of the [[Hyoid bone]] |
| **Direction of Fibers** | Muscle fibers run backwards and downwards from the chin to the hyoid |
| **Nerve Supply** | First cervical nerve (C1) fibers, which hitchhike and travel along the [[Hypoglossal nerve]] (Cranial Nerve XII) |
| **Actions** | **Elevates** and draws the hyoid bone forward during swallowing; **Depresses** the mandible (opens the mouth) when the hyoid bone is fixed by infrahyoid muscles |

#### Muscular Planes of the Submandibular Region
The muscles in the suprahyoid region and the floor of the mouth are arranged in four distinct anatomical layers or planes. The geniohyoid muscle is a key component of the third layer:
1. **First layer:** Digastric and stylohyoid muscles
2. **Second layer:** Mylohyoid muscle
3. **Third layer:** **Geniohyoid** and hyoglossus muscles
4. **Fourth layer:** Genioglossus muscle

#### Key Anatomical Relations
Understanding the structures adjacent to the geniohyoid helps in spatial orientation of the oral cavity and upper neck:
*   **Superiorly (Deep):** The genioglossus muscle lies immediately superior to it, separating it from the tongue proper.
*   **Inferiorly (Superficial):** It rests upon the superior (inner) surface of the medial part of the mylohyoid muscle. 
*   **Medially:** The right and left geniohyoid muscles lie closely apposed to one another in the midline.

> [!warning] Diagram Alert
> sagittal section of the floor of the mouth and neck showing the layered arrangement of genioglossus superiorly, geniohyoid in the middle, and mylohyoid inferiorly

#### Clinical and Functional Significance
*   **Deglutition (Swallowing):** In the first stage of swallowing, the geniohyoid contracts to pull the hyoid bone anteriorly and superiorly. This action widens the pharynx to receive food and assists in propelling the food bolus downward into the esophagus while protecting the airway.
*   **Mastication:** When the infrahyoid muscles actively fix the hyoid bone in place, the geniohyoid assists the lateral pterygoid and anterior belly of the digastric in forcefully depressing the mandible against resistance.

#### Mnemonic
To easily remember the unique nerve supply of the Geniohyoid and Thyrohyoid muscles (which are uniquely supplied by C1 spinal nerve fibers via the Hypoglossal nerve instead of directly by a cranial nerve or the ansa cervicalis):

**"C1 takes a Ride on the Hypoglossal Express to reach the Geniuses and the Thyroids."**
*   **C1** = 1st Cervical nerve root
*   **Hypoglossal Express** = Travels via Hypoglossal nerve (CN XII)
*   **Geniuses** = Geniohyoid
*   **Thyroids** = Thyrohyoid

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
