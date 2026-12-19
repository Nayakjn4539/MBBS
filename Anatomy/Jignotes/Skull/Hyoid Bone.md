---
status: pending
tags: []
subject: Anatomy
topic: Skull
up: 1051
---
# Hyoid Bone

### Features and Location
The Hyoid bone is an independent, U-shaped bone situated in the anterior midline of the neck. It does not articulate directly with any other bone in the body. 
*   **Vertebral Level:** At rest, it lies at the level of the third cervical vertebra (C3).
*   **Position:** It is suspended horizontally between the chin and the thyroid cartilage. 
*   **Palpation:** The bone can be gripped and moved from side to side between the finger and thumb just above the thyroid cartilage.

### Parts of the Hyoid Bone
The bone is anatomically divided into three primary components:
1. **Body:** The central, quadrilateral-shaped portion of the bone. It presents anterior and posterior surfaces, as well as upper and lower borders.
2. **Greater cornua (Horns):** These project backwards and curve posterolaterally from the lateral ends of the body. They are flattened horizontally, taper posteriorly, and end in a small tubercle. In early life, they are connected to the body by cartilage, but after middle age, they usually unite via ossification.
3. **Lesser cornua (Horns):** Small, conical bony pieces that project upwards from the junction of the body and the greater cornua. They are connected to the body by fibrous tissue, and occasionally attach to the greater cornua via synovial joints.

> [!warning] Diagram Alert
> anterior and lateral views of the hyoid bone showing structural parts and muscle attachments

### Muscular and Ligamentous Attachments
The hyoid serves as a crucial anchor point for the muscles of the neck, tongue, and pharynx, aiding in speech, mastication, and deglutition (swallowing). 

| Category | Attached Structures |
| :--- | :--- |
| **Suprahyoid Muscles** | Mylohyoid, Geniohyoid, Stylohyoid, Digastric (fibrous sling for the intermediate tendon), |
| **Infrahyoid Muscles** | Sternohyoid, Omohyoid, Thyrohyoid |
| **Tongue & Pharynx Muscles** | Hyoglossus, Genioglossus, Chondroglossus, Middle constrictor of the pharynx |
| **Ligaments & Membranes** | Stylohyoid ligament (attaches to the apex of the lesser cornu), Thyrohyoid membrane (attaches to the upper border), Hyo-epiglottic ligament,, |

### Embryological Development
The hyoid bone is a derivative of the embryonic [[Pharyngeal arches]]:
*   **Second Pharyngeal Arch:** Gives rise to the lesser cornua and the upper part of the body of the hyoid.
*   **Third Pharyngeal Arch:** Gives rise to the greater cornua and the lower part of the body of the hyoid.

### Medicolegal and Clinical Importance
The hyoid bone holds immense significance in forensic medicine and pathology:
*   **Manual Strangulation (Throttling):** In cases of manual strangulation, the grasping hand violently squeezes the ends of the 'U' towards each other. This displaces the bone inwards, resulting in a classic inward compression fracture. Finding a fractured hyoid at autopsy strongly indicates murder by throttling.
*   **Hanging:** During judicial or suicidal hanging, the sudden force causes an anteroposterior compression fracture, frequently displaying an outward displacement of the bone fragments.

### Mnemonics for Hyoid Muscles
To remember the muscles attached to the hyoid bone:

*   **Suprahyoid Muscles:** "**M**y **G**eneral **S**ays **D**ig!"
    *   **M**ylohyoid
    *   **G**eniohyoid
    *   **S**tylohyoid
    *   **D**igastric 

*   **Infrahyoid Muscles:** "**TIE**" a bowtie under the hyoid.
    *   **T**hyrohyoid
    *   (Internal/Intermediate) - Skip
    *   **O**mohyoid
    *   **S**ternohyoid
    *(Note: Sternothyroid is an infrahyoid muscle, but it attaches to the thyroid cartilage, NOT the hyoid!)*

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
