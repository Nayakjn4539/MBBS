---
status: pending
tags: []
subject: Anatomy
topic: Vertebral Bones
up: 1066
---
# Seventh Cervical Vertebrae

### Seventh Cervical Vertebra (C7) / Vertebra Prominens

The seventh cervical vertebra (C7) is an atypical cervical vertebra primarily distinguished by its remarkably long and prominent spinous process. It is widely recognized as the vertebra prominens because its spine is easily palpable through the skin at the lower end of the nuchal furrow on the back of the neck. 

#### Anatomical Features

**Spinous Process**
*   Unlike typical cervical vertebrae (C3-C6), the spinous process of C7 is long, thick, and almost horizontal.
*   It is **not bifid**.
*   It ends in a prominent tubercle that provides a strong point of attachment for the lower end of the ligamentum nuchae and various postvertebral muscles.

**Transverse Process and Foramina**
*   The transverse processes are thick and prominent, situated behind and lateral to the Foramen transversarium.
*   **Contents of Foramen Transversarium:** In C7, the foramen transversarium is small and sometimes divided by a bony spicule. Crucially, it **transmits the vertebral veins but NOT the vertebral artery** (which typically enters the transverse foramen at C6). 

**Costal Elements and Tubercles**
*   The costal lamella (anterior root of the transverse process) is relatively thin and may be partially deficient.
*   It features a shallow groove on its superior surface that accommodates the anterior ramus of the seventh cervical spinal nerve.
*   The **anterior tubercle** is very small and inconspicuous.
*   The **posterior tubercle** is large and prominent.
*   The suprapleural membrane (Sibson's fascia) attaches to the anterior transverse process elements of C7.

> [!warning] Diagram Alert
> superior and lateral views of the seventh cervical vertebra highlighting the exceptionally long spinous process and the relative size of the foramen transversarium

#### Comparison: Typical Cervical Vertebra vs. C7 (Atypical)

| Feature | Typical Cervical Vertebra (C3-C6) | Seventh Cervical Vertebra (C7) |
| :--- | :--- | :--- |
| **Spinous Process** | Short and bifid | Long, prominent, and non-bifid |
| **Foramen Transversarium** | Large; transmits vertebral artery and vein | Small; transmits **only** vertebral veins |
| **Anterior Tubercle** | Distinct (very large at C6 - Carotid tubercle) | Small and inconspicuous |

*Mnemonic to remember the foramen contents of C7:* 
**"Seven stays Vein"** – The **7**th cervical vertebra transmits only the vertebral **Veins** (the artery skips it!).

#### Clinical Anatomy

**Cervical Rib**
*   **Embryological Basis:** The costal element of the seventh cervical vertebra normally remains small. However, it may abnormally enlarge and ossify from separate centers to form a cervical rib.
*   **Attachment:** This anomalous extra rib generally attaches to the first rib near the insertion point of the scalenus anterior muscle.
*   **Pathological Impact:** A cervical rib greatly reduces the space in the thoracic outlet. It displaces the lower trunk of the brachial plexus and the subclavian artery upwards.
*   **Clinical Presentation (Thoracic Outlet Syndrome):** Patients present with neurological and vascular symptoms, including tingling and pain radiating along the inner border of the forearm and hand (C8/T1 dermatome distribution). Over time, this compression can result in weakness, wasting, and paralysis of the intrinsic muscles of the palm.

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
