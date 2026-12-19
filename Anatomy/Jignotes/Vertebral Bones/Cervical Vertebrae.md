---
status: pending
tags: []
subject: Anatomy
topic: Vertebral Bones
up: 1063
---
# Cervical Vertebrae

### Overview and Identification
There are **7 cervical vertebrae** (C1–C7) in the human spine. The defining, cardinal feature that distinguishes them from thoracic and lumbar vertebrae is the presence of a **foramen transversarium** in each transverse process. 

They are classified into two categories based on their anatomical features:
*   **Typical Cervical Vertebrae:** C3, C4, C5, and C6.
*   **Atypical Cervical Vertebrae:** C1 (Atlas), C2 (Axis), and C7 (Vertebra Prominens).

> [!warning] Diagram Alert
> superior and lateral views of typical cervical vertebra, atlas, and axis highlighting their distinct features

---

### Typical Cervical Vertebrae (C3–C6)
The typical cervical vertebrae share the following standardized anatomical features,,,:

*   **Vertebral Body:** 
    *   Small in size and broader from side-to-side than from anteroposteriorly.
    *   *Superior surface:* Concave transversely, featuring upward-projecting lips on each side.
    *   *Inferior surface:* Saddle-shaped (convex side-to-side and concave anteroposteriorly). The anterior border projects downwards, occasionally hiding the intervertebral disc.
*   **Vertebral Foramen:** Larger than the body and triangular in shape, accommodating the cervical enlargement of the spinal cord.
*   **Vertebral Arch:**
    *   *Pedicles:* Directed backwards and laterally.
    *   *Laminae:* Relatively long, narrow, and thinner superiorly than inferiorly.
*   **Articular Processes:** Form distinct lateral articular pillars. 
    *   *Superior articular facets:* Flat, directed backwards and upwards.
    *   *Inferior articular facets:* Flat, directed forwards and downwards.
*   **Transverse Processes:** 
    *   Each is pierced by the foramen transversarium.
    *   Features anterior and posterior roots that terminate in corresponding anterior and posterior tubercles, which are joined by a costotransverse bar. 
    *   *Note:* The anterior tubercle of C6 is noticeably large and is called the **carotid tubercle**, as the common carotid artery can be manually compressed against it.
*   **Spinous Process (Spine):** Short and classically bifid at the tip.

---

### Atypical Cervical Vertebrae
The atypical vertebrae have unique structural adaptations suited for specific functions, particularly articulation with the skull and rotational movement.

#### 1. First Cervical Vertebra (Atlas)
Named for the Greek Titan who supported the heavens, the atlas uniquely supports the globe of the head.
*   **Key Missing Features:** It completely lacks a body and a spinous process, presenting as a ring of bone.
*   **Structure:** Composed of an anterior arch, a posterior arch, and two lateral masses.
*   **Anterior Arch:** Features an anterior tubercle and a smooth posterior facet that articulates with the dens of the axis.
*   **Posterior Arch:** Features a posterior tubercle (the evolutionary remnant of a spinous process) and grooves on its superior surface for the [[vertebral artery]] and the first cervical nerve.
*   **Lateral Masses:** 
    *   *Superior facets:* Kidney-shaped and concave; articulate with the occipital condyles of the skull (atlanto-occipital joint for "yes" nodding movement).
    *   *Inferior facets:* Circular and flat; articulate with the axis below.

#### 2. Second Cervical Vertebra (Axis)
The axis acts as the pivot upon which the atlas and the skull rotate.
*   **Dens (Odontoid Process):** A strong, peg-like vertical projection rising from the superior surface of the body. It represents the "stolen" body of the atlas. It articulates anteriorly with the anterior arch of the atlas and is secured posteriorly by the transverse ligament of the atlas.
*   **Superior Articular Facets:** Large and flat; uniquely, they overhang the foramen transversarium.
*   **Spinous Process:** Very large, thick, strong, and deeply bifid.

#### 3. Seventh Cervical Vertebra (Vertebra Prominens)
Acts as a transitional vertebra bridging the cervical and thoracic regions.
*   **Spinous Process:** Exceptionally long, robust, and *non-bifid*. It ends in a prominent tubercle that is easily palpable at the lower end of the nuchal furrow on the back of the neck.
*   **Transverse Process:** Large in size, but its foramen transversarium is comparatively small. It rarely transmits the vertebral artery; it generally only transmits the accessory vertebral vein.

---

### Clinical Anatomy

| Condition | Anatomical & Clinical Significance |
| :--- | :--- |
| **Cervical Rib** | Occurs due to the overdevelopment/elongation of the costal element of the 7th cervical vertebra (C7). It can cause thoracic outlet syndrome by compressing the lower trunk of the brachial plexus and the subclavian artery, leading to tingling/wasting in the hand and diminished radial pulse. |
| **Hangman's Fracture** | A bilateral fracture through the pedicles (pars interarticularis) of the axis (C2). This devastating injury is caused by violent hyperextension coupled with heavy axial loading, such as in judicial hanging or motor vehicle accidents. |
| **Osteophyte Formation** | Arthritic degenerative changes in the joints between the articular processes or uncovertebral joints can produce bony outgrowths (osteophytes). These can protrude into the intervertebral foramina, compressing emerging cervical spinal nerves and causing radiating pain. |

---

### Mnemonic
To remember the defining characteristics of cervical vertebrae, use:
**C**ervical **V**ertebrae **F**eature **B**ifid **S**pines & **F**oramen **T**ransversaria!
*(**C**ervical **V**ertebrae = **F**oramen transversaria, **B**ifid **S**pines [except C1/C7], **F**lat/horizontal **T**ransverse processes)*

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
