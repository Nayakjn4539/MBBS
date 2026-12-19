---
status: pending
tags: []
subject: Anatomy
topic: Vertebral Bones
up: 1065
---
# Second Cervical Vertebrae

### Second Cervical Vertebra (The Axis)

The second cervical vertebra, also known as the Axis vertebra, is an atypical cervical vertebra primarily identified by the presence of a strong, tooth-like process called the Dens (odontoid process) projecting superiorly from its body. It acts as a pivot upon which the first cervical vertebra (atlas) carrying the head rotates. 

> [!warning] Diagram Alert
> superior and lateral views of the axis vertebra showing the dens, articular facets, and bifid spine

#### Features of the Body and Dens

The body of the axis is structurally modified to support the dens and facilitate articulation with the atlas.
*   **Superior Surface:** The superior surface of the body is fused with the dens and is encroached upon on each side by the superior articular facets.
*   **Inferior Surface:** Features a prominent anterior margin that projects downwards.
*   **Anterior Surface:** Presents a median ridge, flanked by hollowed-out impressions on each side.
*   **Posterior Surface:** Provides attachment from below upwards to the posterior longitudinal ligament, the membrana tectoria, and the vertical limb of the Cruciate ligament.

**Articulations of the Dens:**
The dens serves as the axis of rotation for the skull and atlas.
*   **Anteriorly:** Articulates with an oval facet on the posterior surface of the anterior arch of the atlas.
*   **Posteriorly:** Articulates with the transverse ligament of the atlas, which holds it securely in place.

#### Vertebral Arch and Processes

*   **Pedicles:** The pedicles are relatively short and are concealed superiorly by the superior articular facets.
*   **Laminae:** The laminae are thick and provide attachment to the ligamenta flava.
*   **Transverse Processes:** These are small and pierced by the foramen transversarium. 
*   **Spinous Process (Spine):** The spine is large, very strong, and distinctly bifid. 

#### Ligamentous and Muscular Attachments

The axis vertebra serves as a crucial anchor point for several muscles and ligaments of the neck and suboccipital region.

**Table 1: Key Attachments on the Axis Vertebra**

| Structure | Attachments |
| :--- | :--- |
| **Transverse Process (Tip)** | • Levator scapulae <br> • Scalenus medius (anteriorly) <br> • Splenius cervicis (posteriorly) |
| **Transverse Process (Surfaces)** | • Intertransverse muscles (upper and lower surfaces) |
| **Spinous Process** | • Ligamentum nuchae <br> • Semispinalis cervicis <br> • Rectus capitis posterior major <br> • Inferior oblique <br> • Spinalis cervicis <br> • Interspinalis <br> • Multifidus |
| **Posterior Surface of Body** | • Posterior longitudinal ligament <br> • Membrana tectoria <br> • Vertical limb of the cruciate ligament |

> **Mnemonic for Muscles attached to the Spinous Process of Axis:**
> *“**M**any **R**estless **I**nfants **S**ing **S**ongs **I**n **N**ight”*
> **M**ultifidus, **R**ectus capitis posterior major, **I**nferior oblique, **S**emispinalis cervicis, **S**pinalis cervicis, **I**nterspinalis, Ligamentum **N**uchae.

#### Joints Formed by the Axis

*   **Median Atlantoaxial Joint:** Formed between the dens of the axis and the anterior arch of the atlas. It is a pivot type of joint that permits the 'No' (side-to-side) movement of the head.
*   **Lateral Atlantoaxial Joints:** Formed between the superior articular facets of the axis and the inferior articular facets of the atlas.

#### Clinical Anatomy

**1. Hangman's Fracture**
A [[Hangman's fracture]] is a bilateral fracture of the pedicles (pars interarticularis) of the axis vertebra. 
*   **Mechanism:** It occurs due to high-force impacts that cause rapid hyperextension of the neck coupled with a great axial load. Common causes include judicial hanging, falls in older adults, and high-speed motor vehicle accidents.
*   **Neurological Impact:** Interestingly, because the fracture expands the dimensions of the vertebral canal, the spinal cord does not usually get compressed immediately, which can sometimes spare the patient from instant neurologic deficit.

**2. Transverse Ligament Rupture and Dens Dislocation**
The transverse ligament of the atlas holds the dens in place. 
*   **Complication:** If this ligament ruptures (often due to trauma or judicial hanging), the freed dens is forcefully pushed backwards. 
*   **Outcome:** The displaced dens crushes the lowest part of the [[Medulla oblongata]], which houses the vital vasomotor and respiratory centers, resulting in instantaneous death.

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
