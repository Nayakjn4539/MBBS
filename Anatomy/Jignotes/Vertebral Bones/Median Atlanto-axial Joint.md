---
status: pending
tags: []
subject: Anatomy
topic: Vertebral Bones
up: 1071
---
### Median Atlanto-Axial Joint

**Type of Joint**
The median atlanto-axial joint is a median pivot type of synovial joint. It acts as a universal joint permitting specialized horizontal scanning movements of the head.

**Articular Surfaces and Joint Cavities**
The joint is structurally composed of two distinct synovial cavities surrounding the odontoid process (dens) of the axis vertebra:
*   **Anterior Articulation (Smaller cavity):** Formed between the oval facet on the posterior surface of the anterior arch of the atlas vertebra and the convex anterior facet of the dens. 
*   **Posterior Articulation (Larger cavity):** Formed between the posterior facet of the dens and the anterior surface of the transverse ligament of the atlas.

Each of these cavities is enclosed by a relatively loose, independent fibrous capsule.

> [!warning] Diagram Alert
> Sagittal section of the median atlanto-axial joint showing the dens, the anterior arch of the atlas, the transverse ligament, and the anterior and posterior synovial cavities

### Ligaments of the Joint

A robust complex of ligaments ensures the stability of the dens while allowing free rotation.

| Ligament | Attachments & Anatomical Features | Function / Significance |
| :--- | :--- | :--- |
| **Transverse ligament of the atlas** | A thick, strong band arching across the atlantal ring behind the dens. Attaches to small tubercles on the medial aspects of the lateral masses. | Retains the dens in position; divides the vertebral foramen into an anterior third (containing the dens) and posterior two-thirds (containing the spinal cord). |
| **Cruciform (Cruciate) ligament** | Formed by the transverse ligament plus two longitudinal bands. The superior band attaches to the basilar occipital bone; the inferior band attaches to the posterior body of the axis. | Stabilizes the dens vertically and horizontally. |
| **Apical ligament** | Extends from the apex of the dens to the anterior margin of the foramen magnum. | Represents a developmental remnant of the embryonic notochord. |
| **Alar ligaments** | Pass from the lateral sides of the dens to the medial sides of the occipital condyles. | Limit excessive rotation and flexion of the head. |
| **Membrana tectoria** | Broad upward continuation of the posterior longitudinal ligament. | Covers the dens and its deeper ligaments posteriorly, separating them from the spinal cord. |

***Mnemonic to remember the ligaments related to the dens:*** 
**"M**ac **A**lways **C**arries **A**pples"
*   **M**embrana tectoria
*   **A**lar ligaments
*   **C**ruciform ligament
*   **A**pical ligament

### Relations of the Joint

*   **Posterior (At Risk):** The spinal cord and its meninges are the most critical structures lying immediately posterior to the joint and transverse ligament.
*   **Anterior:** Longus capitis and longus colli muscles, prevertebral fascia, retropharyngeal space, buccopharyngeal fascia, and the superior constrictor of the pharynx. 

### Movements

The joint primarily permits **rotation** of the head. 
*   The skull and atlas rotate together as a single unit around the vertical axis of the dens (resembling a peg in a ring). 
*   This represents the physiological **"No"** movement of the head. 
*   This motion occurs simultaneously with gliding movements at the right and left lateral atlanto-axial joints.

### Clinical Anatomy

*   **Judicial Hanging (Hangman's Fracture):** Severe hyperextension paired with a great axial load (such as in judicial execution by hanging or high-impact motor accidents) causes a bilateral fracture of the pedicles of the axis. Simultaneously, the transverse ligament may rupture. The unbound dens is driven forcefully backwards, crushing the lowest part of the [[medulla oblongata]] which houses the vital vasomotor and respiratory centers. This trauma results in instantaneous death.
*   **Rheumatoid Arthritis & Pannus Formation:** Pathological inflammatory soft tissue (pannus) can develop around the joint in rheumatoid arthritis. This degrades the ligaments and bones, causing craniocervical instability and potentially life-threatening compression of the ventral cervicomedullary junction of the spinal cord.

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
