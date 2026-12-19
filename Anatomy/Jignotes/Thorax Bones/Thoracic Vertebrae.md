---
status: pending
tags: []
subject: Anatomy
topic: Thorax Bones
up: 433
---

# Thoracic Vertebrae

### General Features of Thoracic Vertebrae
The thoracic vertebrae are a group of 12 bones situated in the middle segment of the vertebral column. They are distinctly identified by the presence of costal facets on the sides of their vertebral bodies and transverse processes, which articulate with the [[ribs]] to form the posterior aspect of the thoracic cage.

*   **Total Number:** 12
*   **Defining Characteristics:** Presence of costal facets on the body and transverse processes, and a long, oblique spinous process.
*   **Classification:** 
    *   **[[Typical thoracic vertebrae]]**: T2 to T8
    *   **[[Atypical thoracic vertebrae]]**: T1, T9, T10, T11, and T12

> [!warning] Diagram Alert
> superior and lateral views of a typical thoracic vertebra showing the heart-shaped body, long oblique spine, and costal demifacets

---

### Typical Thoracic Vertebrae (T2–T8)
The vertebrae from T2 to T8 share common morphological features that distinguish them from other regions of the vertebral column.

*   **Vertebral Body**: 
    *   It is **heart-shaped**, with roughly equal side-to-side and anteroposterior measurements. 
    *   *Mnemonic:* **"Heart in the Thorax"** — Thoracic vertebral bodies are heart-shaped because your heart is located in your thorax!
    *   **Costal Demifacets**: Each side of the body bears two demifacets (half-facets):
        *   *Superior costal demifacet*: Larger, placed on the upper border near the pedicle. It articulates with the head of the numerically corresponding rib.
        *   *Inferior costal demifacet*: Smaller, placed on the lower border in front of the inferior vertebral notch. It articulates with the head of the next lower rib.
*   **Vertebral Foramen**: Small and circular.
*   **Spinous Process**: Long, oblique, and directed downwards and backwards.
*   **Transverse Processes**: These possess costotubercular facets that articulate with the tubercle of the corresponding rib to form the costotransverse joints.

---

### Atypical Thoracic Vertebrae (T1, T9, T10, T11, T12)
These vertebrae possess unique features that deviate from the standard typical structure.

| Vertebra | Distinctive Atypical Features |
| :--- | :--- |
| **T1 Vertebra** | • Resembles a cervical vertebra in body shape and possesses distinctive posterolateral "lipping" on the superior vertebral notch.<br>• Possesses a **complete circular superior costal facet** on the body for the 1st rib.<br>• Possesses a **small inferior demifacet** for the 2nd rib. |
| **T9 Vertebra** | • Usually has a **large semicircular superior demifacet**.<br>• The inferior demifacet is very small or frequently absent altogether. |
| **T10 Vertebra** | • Possesses a **single complete circular facet** on the body for the 10th rib, which often encroaches onto the pedicle.<br>• Possesses a facet on the transverse process. |
| **T11 Vertebra** | • Possesses a **single complete circular facet** on the body.<br>• **No facet on the transverse process** (does not articulate with the rib tubercle). |
| **T12 Vertebra** | • Possesses a **single complete circular facet** on the body, located closer to the lower border.<br>• **No facet on the transverse process**.<br>• The inferior articular processes are of the lumbar type (facing anterolaterally). |

---

### Articulations and Joints
A typical thoracic vertebra participates in multiple joint formations to provide structural stability and mobility to the thorax:

1.  **Intervertebral Joints**: 
    *   Between the body of one vertebra and the bodies of the vertebrae directly above and below it.
    *   These are **secondary cartilaginous joints** bridged by intervertebral discs.
2.  **Costovertebral Joints**: 
    *   Formed between the head of the rib and two adjacent vertebral bodies (via the superior and inferior costocapitular demifacets).
    *   These are **[[synovial joints]]**.
3.  **Costotransverse Joints**: 
    *   Formed between the costotubercular facet on the transverse process and the tubercle of the corresponding rib.
    *   These are **synovial joints**. 

---

### Ossification of Thoracic Vertebrae
The thoracic vertebrae undergo ossification in [[cartilage]]. The process involves:
*   **3 Primary Centers:** One for the centrum (body) and one for each half of the neural arch.
*   **5 Secondary Centers:** Appear at puberty and include centers for the tips of the transverse processes, the tip of the spinous process, and the upper and lower anular epiphyses of the body.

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
