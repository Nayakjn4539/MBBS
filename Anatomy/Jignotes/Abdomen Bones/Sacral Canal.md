---
status: pending
tags: []
subject: Anatomy
topic: Abdomen Bones
up: 545
---

# Sacral Canal

### Gross Anatomy of the Sacral Canal

The **sacral canal** is the downward continuation of the vertebral canal through the sacrum. It is formed by the superimposed vertebral foramina of the fused sacral vertebrae and is uniquely adapted to house the terminal structures of the spinal cord and meninges.

#### Boundaries and Openings
*   **Superior Opening (Base):** Connects with the lumbar portion of the vertebral canal. It is triangular in shape.
*   **Inferior Opening (Apex):** Opens at the [[Sacral hiatus]], an inverted U-shaped gap on the posterior aspect of the lower sacrum. This hiatus results from the failure of the laminae of the 5th (and sometimes 4th) sacral vertebrae to fuse in the midline. 
*   **Lateral Walls:** Bear four pairs of intervertebral foramina that open anteriorly (pelvic sacral foramina) and posteriorly (dorsal sacral foramina) for the exit of the ventral and dorsal rami of the sacral spinal nerves, respectively.

> [!warning] Diagram Alert
> Posterior and sagittal cross-sectional view of the sacrum showing the extent of the sacral canal, sacral hiatus, and exiting spinal nerves

---

### Contents of the Sacral Canal

The sacral canal contains the terminal extensions of the spinal cord, its protective meningeal coverings, and associated vascular structures. 

| Structure Category | Specific Contents | Anatomical Note |
| :--- | :--- | :--- |
| **Nervous Tissue** | Cauda equina | Roots of the lower lumbar, sacral, and coccygeal spinal nerves descending to their respective exit foramina. |
| **Pia Mater Extension** | Filum terminale | A central fibrous thread of pia mater that descends from the conus medullaris, pierces the dural sac at the S2 level, and attaches to the dorsum of the coccyx. |
| **Meninges** | Spinal Dura Mater & Arachnoid Mater | These protective layers extend downward and terminate blindly as the dural sac at the level of the **S2 vertebra**. |
| **Fluid Space** | Subarachnoid Space | Contains cerebrospinal fluid (CSF) and ends at the S2 vertebral level along with the dural sac. |
| **Epidural Structures** | Epidural fat, Internal vertebral venous plexus | Surrounds the dural sac, providing cushioning and a rich venous drainage network. |

**Mnemonic to remember the contents of the Sacral Canal:**
**C**ute **F**oxes **D**emand **A** **S**afe **E**nvironment
*   **C**auda equina 
*   **F**ilum terminale 
*   **D**ura mater (up to S2)
*   **A**rachnoid mater (up to S2)
*   **S**ubarachnoid space (contains CSF, up to S2)
*   **E**pidural fat and internal vertebral venous plexus

---

### Clinical Anatomy

#### Caudal Anaesthesia (Caudal Epidural Block)
The sacral canal is of paramount clinical importance in the administration of Caudal anaesthesia, a specialized local analgesic technique frequently used in obstetrics to provide painless childbirth, as well as in perineal and lower abdominal surgeries.

*   **Procedure:** The anesthetic agent is injected directly into the epidural space of the sacral canal via the sacral hiatus.
*   **Landmarks:** The sacral hiatus is located by palpating the **sacral cornua** (bony prominences flanking the hiatus) superior to the intergluteal cleft. 
*   **Structures Pierced by the Needle:**
    1.  Skin
    2.  Subcutaneous fascia
    3.  Posterior sacrococcygeal membrane/ligament (which covers the sacral hiatus)
*   **Mechanism of Action:** The anesthetic bathes the spinal roots of the 2nd to 5th sacral nerves and the coccygeal nerve before they exit the sacral foramina, effectively blocking pain sensation from the perineum, cervix, and lower vagina.

#### Extent of Dural Sac & Safety
*   Because the dura mater and arachnoid mater terminate at the level of the **S2 vertebra**, the subarachnoid space (and CSF) does not normally extend below this point. 
*   Therefore, an injection into the lower sacral canal via the sacral hiatus carries a very low risk of inadvertently piercing the dural sac and entering the subarachnoid space, making caudal epidural blocks generally safe from inducing spinal headaches or total spinal block.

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
