---
status: pending
tags: []
subject: Anatomy
topic: Embryology
up: 249
---

# Development of Main Arteries of Head and Neck

### Overview of Arterial Development

The development of the main arteries of the head and neck is intimately tied to the formation of the [[pharyngeal arches]]. Early in embryonic life, six pairs of pharyngeal arch arteries (also known as aortic arches) emerge to connect the ventrally located aortic sac with the paired dorsal aortae located dorsally. Over the course of development, these vascular channels undergo a complex sequence of remodeling, where some portions persist and expand, while others degenerate. The fifth pair of arch arteries typically disappears soon after formation and leaves no adult derivatives.

> [!warning] Diagram Alert
> Embryological development of the pharyngeal arch arteries and their adult derivatives

### Derivatives of the Pharyngeal Arch Arteries

The derivatives of the respective pharyngeal arch arteries are summarized below:

*   **First Arch Artery:** The majority of this vessel disappears, but its remnant contributes to the formation of the [[maxillary artery]].
*   **Second Arch Artery:** This artery largely regresses; however, its dorsal portion persists to form the stapedial artery and the hyoid artery.
*   **Third Arch Artery:**
    *   **Proximal portion:** Persists to form the common carotid artery.
    *   **Distal portion:** Joins with the cranial segment of the dorsal aorta to form the [[internal carotid artery]].
*   **Fourth Arch Artery:** The development is highly asymmetrical.
    *   **Left side:** Forms a segment of the [[arch of aorta]] (specifically the portion between the origins of the left common carotid artery and the left subclavian artery).
    *   **Right side:** Forms the proximal part of the right subclavian artery.
*   **Sixth Arch Artery:** Also known as the pulmonary arch.
    *   **Right side:** The proximal part forms the right pulmonary artery, while the distal segment disappears.
    *   **Left side:** The proximal part forms the left pulmonary artery, while the distal segment persists during fetal life as the ductus arteriosus.

### Development of the Carotid System

The entire carotid arterial system represents a modification of the third arch and the associated anterior vascular channels.

*   **Common Carotid Artery:** Arises directly from the proximal part of the third pharyngeal arch artery.
*   **Internal Carotid Artery:** Formed by a combination of the distal part of the third pharyngeal arch artery and the cranial-most segment of the dorsal aorta.
*   **[[External Carotid Artery]]:** Develops as a new angiogenic sprout or bud that arises from the third pharyngeal arch artery.

### Development of the Subclavian and Vertebral Arteries

*   **Brachiocephalic Artery (Trunk):** Derived from the right horn of the aortic sac.
*   **Right Subclavian Artery:** Possesses a composite origin. The proximal segment is formed by the right fourth arch artery, while the distal segment is formed by the right seventh cervical intersegmental artery and a portion of the right dorsal aorta.
*   **Left Subclavian Artery:** Develops entirely from the left seventh cervical intersegmental artery.
*   **[[Vertebral Artery]]:** Has a complex embryological origin divided into three parts:
    1.  **First part:** Derived from the dorsal division of the seventh cervical intersegmental artery.
    2.  **Second part:** Formed by a series of longitudinal postcostal anastomoses connecting the cervical intersegmental arteries.
    3.  **Third part:** Derived from the spinal branch of the first cervical intersegmental artery.

### Summary Table of Arterial Origins

| Adult Artery | Embryological Origin |
| :--- | :--- |
| **Maxillary artery** | First pharyngeal arch artery |
| **Stapedial artery** | Second pharyngeal arch artery |
| **Common carotid artery** | Proximal part of third pharyngeal arch artery |
| **Internal carotid artery** | Distal third pharyngeal arch artery + cranial dorsal aorta |
| **External carotid artery** | Angiogenic sprout from third pharyngeal arch artery |
| **Arch of aorta** | Aortic sac + left horn of aortic sac + left fourth arch artery |
| **Brachiocephalic trunk** | Right horn of aortic sac |
| **Right subclavian artery** | Right fourth arch artery + right seventh cervical intersegmental artery |
| **Left subclavian artery** | Left seventh cervical intersegmental artery |

### Associated Clinical Anomalies

The complex remodeling of the aortic arches can sometimes fail or proceed abnormally, leading to significant vascular anomalies:
*   **Abnormal Right Subclavian Artery (also causing Dysphagia lusoria):** Occurs due to the abnormal obliteration of the right fourth arch artery and persistence of the caudal portion of the right dorsal aorta. The right subclavian artery then arises anomalously from the descending aorta and courses retroesophageally, compressing the esophagus and causing difficulty in swallowing.
*   **Double Aortic Arch:** Results from the abnormal persistence of both the right and left fourth arch arteries and their respective dorsal aortae. This forms a vascular ring that can encircle and compress the trachea and esophagus. 

> **Mnemonic for Pharyngeal Arch Arteries:**
> **1** is **M**ax (Maxillary)
> **2** is **S**econd (Stapedial)
> **3** is **C** (Common and internal Carotid)
> **4** is **A**rch (Arch of Aorta on left, Subclavian on right)
> **6** is **P**ulmonary (Pulmonary arteries and ductus arteriosus)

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
