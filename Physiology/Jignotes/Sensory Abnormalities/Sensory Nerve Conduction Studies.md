---
status: pending
tags: []
subject: Physiology
topic: Sensory Abnormalities
up: 1214
---

# Sensory Nerve Conduction Studies

Sensory nerve conduction studies are a form of electrophysiologic testing that is highly valuable in the clinical examination of various sensory abnormalities. These studies provide objective data regarding the function and integrity of the sensory nerve fibers.

#### **Core Components of Sensory Nerve Conduction Studies**
*   **Diagnostic Confirmation:** These studies are very helpful in confirming the clinical diagnosis of conditions such as sensory neuropathy.
*   **Sensory Nerve Action Potential (SNAP):** A thorough analysis of the sensory nerve action potential is performed to assess the functional status of the sensory nerves.
*   **Conduction Velocities:** The determination of conduction velocities along the nerve fiber is a crucial measurement in identifying the type and severity of nerve damage.
*   **H and F Responses:** The recording of the H response and F response (late responses) is particularly useful for detecting radiculopathy (pathology at the level of the spinal nerve root).

#### **Somatosensory Evoked Potentials (SEP)**
In conjunction with standard nerve conduction studies, [[somatosensory evoked potentials]] (SEP) are often utilized to further evaluate and localize sensory defects.
*   **Fiber Assessment:** SEPs are used to demonstrate defects in the conduction of large diameter fibers.
*   **Pathways Evaluated:** They trace and evaluate the conductive pathways across the peripheral nerves, brain stem, [[thalamus]], and cerebral cortex.
*   **Localization of Lesions:** SEP testing is especially useful in determining whether a sensory defect is located within the peripheral conductive pathway or the central conductive pathway.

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
