---
status: pending
tags: []
subject: Anatomy
topic: Thorax Bones
up: 435
---

# Atypical Thoracic Vertebrae

### General Overview of [[Thoracic Vertebrae]]

The human skeleton contains 12 Thoracic Vertebrae, out of which the 2nd to 8th are considered typical, and the remaining five—the 1st, 9th, 10th, 11th, and 12th—are classified as **atypical thoracic vertebrae**. These vertebrae are uniquely identified by the presence and variation of costal facets on the sides of their vertebral bodies. 

> [!warning] Diagram Alert
> Lateral view of the first, ninth, tenth, eleventh, and twelfth thoracic vertebrae highlighting their unique costal facets on the vertebral bodies and transverse processes

### Detailed Features of Atypical Thoracic Vertebrae

#### First Thoracic Vertebra (T1)
*   **Vertebral Body:** Closely resembles a cervical vertebra in its shape.
*   **Notch Lipping:** Displays a distinctive posterolateral 'lipping' that forms the anterior border of the superior vertebral notch.
*   **Costal Facets:** Features a complete circular superior costal facet above for articulation with the head of the first rib, and a small semilunar inferior costal facet (demifacet) below for the second rib.

#### Ninth Thoracic Vertebra (T9)
*   **Costal Facets:** Typically features only a large semicircular facet above (superior demifacet) on each side of the body.

#### Tenth Thoracic Vertebra (T10)
*   **Costal Facets:** Contains a single, complete circular facet directly on the body for articulation with the tenth rib.

#### Eleventh Thoracic Vertebra (T11)
*   **Costal Facets:** Displays a complete circular facet on the body, which uniquely encroaches onto the pedicle.
*   **Transverse Process:** Uniquely lacks an articular facet on the transverse process.

#### Twelfth Thoracic Vertebra (T12)
*   **Costal Facets:** Similar to T11, it has a complete circular facet on the body that encroaches onto the pedicle.
*   **Transverse Process:** No facet is present on the transverse process.
*   **Articular Processes:** The inferior articular processes transition to a lumbar type.

### Summary of Atypical Features

| Vertebra | Superior Costal Facet | Inferior Costal Facet | Transverse Process Facet | Special Features |
| :--- | :--- | :--- | :--- | :--- |
| **T1** | Complete circular facet | Small semilunar demifacet | Present | Body resembles cervical vertebra; posterolateral lipping present |
| **T9** | Large semicircular demifacet | Absent | Present | - |
| **T10** | Complete circular facet | Absent | Present | - |
| **T11** | Complete circular facet (encroaches on pedicle) | Absent | Absent | - |
| **T12** | Complete circular facet (encroaches on pedicle) | Absent | Absent | Inferior articular processes are of lumbar type |

***Mnemonic for Atypical Thoracic Vertebrae:***
*"**1** **9**-year-old caught **10** to **12** atypical bugs!"*
Helps easily recall the atypical numbers: **1, 9, 10, 11, 12**.

### Ossification
The atypical thoracic vertebrae follow the standard thoracic pattern of ossification, developing in [[cartilage]] from **3 primary centers** and **5 secondary centers**.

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
