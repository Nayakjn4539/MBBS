---
status: pending
tags: []
subject: Anatomy
topic: Abdomen Bones
up: 537
---

# Typical Lumbar Vertebrae

### General Features and Identification
There are five lumbar vertebrae in the human body, out of which the first four (L1-L4) are considered typical, and the fifth (L5) is atypical. A typical lumbar vertebra is easily identified by its massive size and the absence of certain features found in other regions of the vertebral column. 

*   **Absence of Costal Facets:** Unlike thoracic vertebrae, lumbar vertebrae lack articular facets for ribs on their bodies and transverse processes.
*   **Absence of foramen transversarium:** Unlike cervical vertebrae, they do not possess a foramen in their transverse processes. 

> [!warning] Diagram Alert
> typical lumbar vertebra superior and lateral views showing the kidney-shaped body, triangular vertebral foramen, and mammillary processes

### Osteological Features of a Typical Lumbar Vertebra
#### 1. Vertebral Body
*   **Shape and Size:** The body is massive and kidney-shaped or bean-shaped. It is wider from side-to-side than from before backwards. 
*   **Height:** The height of the body is slightly greater anteriorly than it is posteriorly. This structural difference directly contributes to the normal forward convexity of the lower spine, known as lumbar lordosis.

#### 2. Vertebral Foramen
*   The vertebral foramen is triangular in shape.
*   It is larger than the circular foramen of the thoracic vertebrae but smaller than that of the cervical vertebrae.

#### 3. Vertebral Arch
*   **Pedicles:** These are short and strong, projecting directly backwards from the upper part of the vertebral body. Because of this high attachment, the inferior vertebral notches are much deeper and more conspicuous than the superior vertebral notches.
*   **Laminae:** The laminae are short, thick, and broad. They are directed backwards and medially to complete the vertebral foramen posteriorly. Overlapping between the laminae of adjoining lumbar vertebrae is minimal.

#### 4. Processes
*   **Spinous Process (Spine):** It forms a vertical, quadrilateral plate that is directed almost straight backwards and only slightly downwards. Its posterior and inferior borders are markedly thickened.
*   **Transverse Processes:** These are thin, tapering, and directed laterally and slightly backwards. In the upper lumbar vertebrae, they arise from the junction of the pedicles and laminae.
*   **Accessory Process:** A small, rough elevation situated at the posteroinferior aspect of the root of each transverse process. 
*   **Superior Articular Processes:** These lie farther apart than the inferior articular processes. Each process bears a concave articular facet that faces medially and backwards. The posterior border of each superior articular process is marked by a prominent rough elevation called the mammillary process.
*   **Inferior Articular Processes:** These lie closer to each other. They bear convex articular facets that face laterally and forwards to articulate with the superior articular processes of the vertebra below.

### Joints Formed by Lumbar Vertebrae
Typical lumbar vertebrae participate in two main types of articulations with adjacent vertebrae:
1.  **Joints between the vertebral bodies:** These are secondary cartilaginous joints (symphyses) formed by the intervening intervertebral discs. 
2.  **Joints between the articular processes (Facet joints):** These are synovial joints of the plane variety formed between the inferior articular facets of the vertebra above and the superior articular facets of the vertebra below.

### Ossification
The typical lumbar vertebrae ossify from both primary and secondary centers:
*   **Primary Centers:** Three primary centers appear (one for the centrum/body and two for each half of the neural arch).
*   **Secondary Centers:** Seven secondary centers appear at puberty and fuse by 25 years of age.
    *   Two for the upper and lower annular epiphyses (peripheral parts of the body's upper and lower surfaces).
    *   Two for the tips of the transverse processes.
    *   Two for the mammillary processes.
    *   One for the tip of the bifid/spinous process.

### Comparison: Typical Lumbar vs. Typical Thoracic Vertebra

| Feature | Typical Lumbar Vertebra | Typical Thoracic Vertebra |
| :--- | :--- | :--- |
| **Vertebral Body** | Large, kidney/bean-shaped | Medium, heart-shaped |
| **Costal Facets** | Absent | Present on body and transverse processes |
| **Vertebral Foramen**| Triangular and larger | Small and circular |
| **Spinous Process** | Broad, vertical quadrilateral plate, projects backwards | Long, slender, oblique, projects downwards |
| **Articular Facets** | Superior faces medially/backwards; Inferior faces laterally/forwards | Superior faces backwards; Inferior faces forwards |
| **Special Processes**| Mammillary and accessory processes present | Absent |

**Mnemonic to Remember Vertebral Body Shapes:**
*Thoracic is Heart, Lumbar is Bean* 
(Since your heart is in your thorax, the thoracic body is heart-shaped. Since your kidneys/beans are in the lumbar area, the lumbar body is kidney/bean-shaped).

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
