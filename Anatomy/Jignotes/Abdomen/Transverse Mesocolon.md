---
status: pending
tags: []
subject: Anatomy
topic: Abdomen
up: 586
---

# Transverse Mesocolon

**Definition and Overview**
The transverse mesocolon is a broad, transverse fold of peritoneum that suspends the [[transverse colon]] from the upper part of the posterior abdominal wall. It acts as a major structural partition in the abdominal cavity and affords a wide range of mobility to the transverse colon. 

**Anatomical Boundaries and Compartmentalization**
*   The transverse mesocolon is a major landmark that divides the abdominal cavity into two main compartments:
    *   **Supracolic Compartment:** Lies above the transverse mesocolon and contains the stomach, liver, and spleen.
    *   **Infracolic Compartment:** Lies below the transverse mesocolon and contains the small intestine, ascending colon, and descending colon. The infracolic compartment is further subdivided into right and left spaces by the mesentery of the small intestine.

> [!warning] Diagram Alert
> Sagittal section of the abdomen showing the peritoneal reflections, attachments of the transverse mesocolon to the pancreas, and its fusion with the greater omentum

**Attachments (Root of the Transverse Mesocolon)**
The root (attached border) of the transverse mesocolon runs horizontally across the posterior abdominal wall with a slight upward inclination towards the left. Its specific attachments from right to left include:
*   Anterior aspect of the descending (second) part of the duodenum.
*   Anterior surface of the head of the [[pancreas]].
*   Anterior border of the neck and body of the pancreas.
*   Superior pole of the left kidney, ending at the left colic flexure.

**Contents**
The transverse mesocolon acts as a vascular and neural conduit for the transverse colon. Between its two peritoneal layers, it contains:
*   The middle colic vessels (middle colic artery and middle colic vein) and their branches/tributaries.
*   The ascending branch of the left colic artery, which terminates within the mesocolon near the left colic flexure.
*   Autonomic nerve fibers arising from the aortic plexus.
*   Lymphatic vessels and associated lymph nodes draining the transverse colon.

**Relationships and Peritoneal Fusions**
*   **Embryological Origin:** The transverse mesocolon is a derivative of the embryonic dorsal mesentery.
*   **Fusion with Greater Omentum:** The two peritoneal layers of the transverse mesocolon pass anteriorly to enclose the transverse colon. In its upper part, the anterior layer of the transverse mesocolon is partially fused to the posterior two layers of the [[greater omentum]]. 
*   Because of this embryological fusion, the transverse colon and its mesocolon appear to be suspended directly from the greater omentum in the adult, separating the lesser sac (omental bursa) from the greater sac.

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
