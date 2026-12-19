---
status: pending
tags: []
subject: Anatomy
topic: Thorax Bones
up: 438
---

# Costochondral Joint

The costochondral joint is a structural articulation located within the thoracic cage that connects the bony ribs to their respective cartilaginous extensions. 

#### Classification and Joint Type
*   **Structural Classification:** It is classified as a primary cartilaginous joint or synchondrosis.
*   **Functional Classification:** It is a synarthrotic joint, meaning that **no movements** are permitted at this articulation. 

#### Anatomical Structure and Articulating Surfaces
*   **Formation:** Each rib is continuous anteriorly with its respective costal cartilage to form this joint.
*   **Interlocking Mechanism:** If artificially separated, the lateral end of the costal cartilage is distinctly rounded, and it fits perfectly into a reciprocal cup-like depression situated at the anterior end of the bony rib.
*   **Connective Tissue Integration:** The joint is heavily reinforced by the direct continuity of the investing connective tissue layers. The [[periosteum]] (covering the bone) and the [[perichondrium]] (covering the cartilage) are completely continuous across the costochondral junction, anchoring the two structures seamlessly.

> [!warning] Diagram Alert
> detailed structure of a costochondral joint showing the interlocking rounded cartilage within the rib depression and the continuity of the periosteum with the perichondrium

#### Summary of the Costochondral Joint

| Feature | Description |
| :--- | :--- |
| **Joint Type** | Primary cartilaginous joint (Synchondrosis) |
| **Bones Involved** | Anterior extremity of the rib and the lateral extremity of the costal cartilage |
| **Movement** | Immobile / Synarthrosis (No movement permitted) |
| **Supporting Tissue** | Continuous periosteum and perichondrium |

#### Clinical Anatomy: Costochondritis and Tietze's Syndrome
*   **Pathology:** Inflammation at these junctions is a well-recognized clinical condition known as costochondritis. When accompanied by localized swelling, it is often referred to as Tietze's syndrome.
*   **Presentation:** It presents as acute or chronic pain and marked tenderness over the costochondral joints or sternocostal joints. 
*   **Neurological Involvement:** The pain frequently involves the cutaneous intercostal nerve branches supplying the overlying area.
*   **Epidemiology:** It is a highly common etiology for chest pain. Studies indicate it accounts for approximately 30% of patients presenting to the emergency department with non-cardiac chest pain.

***

**Mnemonic to Remember Costochondral Joint Characteristics:**
**"C**ostochondral is a **C**onstant **C**onnection**"**
*   **C**ostochondral = **C**artilaginous (Primary)
*   **C**onstant = No movement (immobile)
*   **C**onnection = Continuity of the periosteum and perichondrium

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
