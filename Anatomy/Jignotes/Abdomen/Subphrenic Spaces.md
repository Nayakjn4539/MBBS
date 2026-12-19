---
status: pending
tags: []
subject: Anatomy
topic: Abdomen
up: 590
---

# Subphrenic Spaces

**Definition and Location**
The subphrenic spaces are potential anatomical spaces located immediately below the respiratory diaphragm and in close relation to the surfaces of the liver. They are clinically significant as common sites for the accumulation of pathological fluid and abscess formation. 

> [!warning] Diagram Alert
> sagittal and coronal views of the abdomen showing the locations and boundaries of the intraperitoneal and extraperitoneal subphrenic spaces

**Classification of Subphrenic Spaces**
The subphrenic spaces are broadly divided into two main categories: intraperitoneal and extraperitoneal spaces. 

| Classification Category | Specific Spaces |
| :--- | :--- |
| **Intraperitoneal Spaces** | 1. Right anterior subphrenic space <br> 2. Right posterior subphrenic space <br> 3. Left anterior subphrenic space <br> 4. Left posterior subphrenic space |
| **Extraperitoneal Spaces** | 1. Right extraperitoneal space <br> 2. Left extraperitoneal space <br> 3. Midline extraperitoneal space |

*Mnemonic for Extraperitoneal Spaces:*
Remember **R**eal **L**ivers **M**atter to recall the three extraperitoneal spaces:
*   **R**ight extraperitoneal space
*   **L**eft extraperitoneal space
*   **M**idline extraperitoneal space

#### 1. Intraperitoneal Subphrenic Spaces
These spaces lie entirely within the peritoneal cavity and are separated into right and left compartments by the [[falciform ligament]]. 

*   **Right Subphrenic Space:**
    *   **Location:** Situated between the inferior surface of the respiratory diaphragm and the anterior, superior, and right lateral surfaces of the right lobe of the liver.
    *   **Boundaries:** It is bounded on the left by the falciform ligament and posteriorly by the superior layer of the coronary ligament.
*   **Left Subphrenic Spaces:**
    *   The left supramesocolic space is further subdivided into the left subphrenic space and the left perihepatic space.
    *   These generally communicate with each other but can act as sites of localized fluid collection.

#### 2. Extraperitoneal Subphrenic Spaces
These spaces lie completely outside the peritoneum but hold high clinical relevance as sites for fluid accumulation.

*   **Right Extraperitoneal Space:**
    *   **Location:** Corresponds directly to the bare area of the liver.
    *   **Boundaries:** It is bounded by the superior and inferior layers of the coronary ligament, the bare hepatic surface, and the inferior surface of the right half of the respiratory diaphragm.
*   **Left Extraperitoneal Space:**
    *   **Location:** Lies anterior to the left suprarenal (adrenal) gland and the superior pole of the left kidney.

**Clinical Anatomy**
*   **Subphrenic abscesses:** These potential spaces may become distended by localized collections of pus or infected fluid, leading to subphrenic abscess formation.
*   **Spread of Infection:** In a supine patient, infected fluid originating from the right iliac fossa (e.g., from a ruptured appendix) can easily ascend via the right paracolic gutter directly into the right subphrenic space.
*   **Incidence:** Fluid collections are significantly more common in the right subphrenic space. This occurs because the right paracolic gutter is deeper and wider than the left, providing a much more direct ascending route for intra-abdominal fluid.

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
