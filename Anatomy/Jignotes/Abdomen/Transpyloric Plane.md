---
status: pending
tags: []
subject: Anatomy
topic: Abdomen
up: 562
---

# Transpyloric Plane

### Transpyloric Plane (Plane of Addison)

**Definition and Anatomical Landmarks**
The Transpyloric plane, also known as the *Plane of Addison*, is a highly significant horizontal (transverse) reference plane used to map and locate deep intra-abdominal structures. 
*   **Vertical Position:** It is located exactly midway between the *suprasternal (jugular) notch* and the *pubic symphysis*.
*   **Anterior Landmark:** It passes through the tips of the **9th costal cartilages** (roughly a hand's breadth below the xiphisternal joint).
*   **Posterior Landmark:** It passes through the lower part of the body of the **L1 vertebra**.

> [!warning] Diagram Alert
> Line drawing of the anterior abdominal wall showing the transpyloric plane intersecting the 9th costal cartilages and L1 vertebra, overlaying the major organs it crosses

**Key Structures Crossed by the Transpyloric Plane**
This plane acts as an anatomical "equator" for the upper abdomen, intersecting multiple major organs, vessels, and neural structures simultaneously. 

| Category | Structures at the Level of the Transpyloric Plane |
| :--- | :--- |
| **Gastrointestinal** | • Pylorus of the stomach <br> • First part of the duodenum <br> • Neck of the pancreas |
| **Hepatobiliary** | • Fundus of the gallbladder (clinically palpable where the right linea semilunaris meets the costal margin) <br> • Inferior margin of the liver |
| **Renal / Urological** | • Hila of the kidneys (the left hilum lies exactly on the plane; the right hilum is slightly lower due to the liver) |
| **Vascular** | • Origin of the [[Superior mesenteric artery]] (SMA) from the abdominal aorta <br> • Formation of the portal vein (occurring directly behind the neck of the pancreas) <br> • Origin of the renal arteries |
| **Nervous System** | • Conus medullaris (the termination point of the spinal cord in adults) |
| **Lymphatic / Immune** | • Anterior end of the spleen |

**Mnemonic to Remember the Structures**
To easily recall the major structures located on the transpyloric plane, use this funny and simple mnemonic:
**"Smart People Have Fun Playing Piano Down South"**
*   **S**mart: **S**pinal cord termination (Conus medullaris)
*   **P**eople: **P**ylorus of the stomach
*   **H**ave: **H**ila of the kidneys
*   **F**un: **F**undus of the gallbladder
*   **P**laying: **P**ortal vein formation
*   **P**iano: **P**ancreas (Neck)
*   **D**own: **D**uodenum (1st part)
*   **S**outh: **S**uperior mesenteric artery (SMA) origin

**Clinical Significance**
*   **Abdominal Regions:** It serves as the superior horizontal boundary used to divide the abdomen into nine clinical regions. It separates the epigastric and right/left hypochondriac regions (above) from the umbilical and right/left lumbar regions (below).
*   **Surface Anatomy:** It is a vital clinical guide during physical examinations for locating the gallbladder (e.g., checking for Murphy's sign in cholecystitis) or identifying the level of the pylorus and pancreatic neck during abdominal surgeries and imaging.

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
