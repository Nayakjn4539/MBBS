---
status: pending
tags: []
subject: Anatomy
topic: Neck
up: 1114
---
# Submandibular Ganglion

### Location and Topography
The submandibular ganglion is a small peripheral parasympathetic ganglion located in the submandibular region of the neck. 
*   **Position:** It lies directly superficial to the [[Hyoglossus muscle]] and deep to the mylohyoid muscle. 
*   **Suspension:** It is physically suspended from the lower border of the [[Lingual nerve]] by two short roots (anterior and posterior roots).
*   **Relations:** It is situated superior to the deep part of the [[Submandibular gland]] and its associated duct (Wharton's duct).

### Connections (The "Dual Identity")
The ganglion exhibits a classic anatomical dual identity:
*   **Topographical (Anatomical) Connection:** It is physically attached to the **Lingual nerve** (a branch of the mandibular nerve, V3).
*   **Functional Connection:** It is functionally tied to the **[[Facial nerve]]** (CN VII), as it receives its preganglionic parasympathetic secretomotor fibers via the Chorda tympani branch of the facial nerve.

> **Mnemonic:** 
> Remember **"Top Lin, Fun Face"**
> **Top**ographically = **Lin**gual nerve
> **Fun**ctionally = **Face** (Facial nerve)

> [!warning] Diagram Alert
> flowchart showing the parasympathetic, sympathetic, and sensory roots of the submandibular ganglion and their distribution to the salivary glands

### Roots of the Submandibular Ganglion
Like other parasympathetic ganglia in the head and neck, it receives three types of nerve roots, but **synapses (relay) occur ONLY in the parasympathetic root**.

| Root Type | Origin / Source | Neural Pathway | Function |
| :--- | :--- | :--- | :--- |
| **Parasympathetic (Secretomotor)** | Superior salivatory nucleus (Pons) | Facial nerve $\rightarrow$ Chorda tympani $\rightarrow$ Lingual nerve $\rightarrow$ Posterior root $\rightarrow$ **Synapse in ganglion** | Secretomotor (stimulates watery saliva production) |
| **Sympathetic** | Superior cervical sympathetic ganglion | Postganglionic fibers form a plexus around the facial artery $\rightarrow$ Pass through ganglion (**No relay**) | Vasomotor (vasoconstriction of glandular blood vessels) |
| **Sensory** | Lingual nerve | Lingual nerve $\rightarrow$ Anterior root $\rightarrow$ Pass through ganglion (**No relay**) | General sensation from the salivary glands |

### Branches and Distribution
Postganglionic parasympathetic fibers, along with the hitchhiking sympathetic and sensory fibers, leave the ganglion to supply specific targets:
1.  **Submandibular Gland:** Fibers pass directly from the ganglion into the deep part of the submandibular gland.
2.  **Sublingual Gland:** Postganglionic fibers re-enter the lingual nerve via the anterior root and travel forward with it to innervate the sublingual gland and smaller minor salivary glands in the floor of the oral cavity.

### Clinical Anatomy
*   **Injury to the Lingual Nerve:** If the lingual nerve is injured *proximal* to its junction with the chorda tympani, there is a loss of general sensation in the anterior two-thirds of the tongue, but salivary secretion remains intact. If injured *distal* to the junction (e.g., during submandibular duct surgery or third molar extraction), it results in loss of both general sensation and taste in the anterior two-thirds of the tongue, as well as a severe decrease in salivation from the submandibular and sublingual glands due to the disruption of the preganglionic parasympathetic pathway.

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
