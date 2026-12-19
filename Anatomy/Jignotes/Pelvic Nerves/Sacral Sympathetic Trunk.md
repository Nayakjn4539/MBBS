---
status: pending
tags: []
subject: Anatomy
topic: Pelvic Nerves
up: 705
---

# Sacral Sympathetic Trunk

The sacral sympathetic trunk is the downward continuation of the lumbar sympathetic chain into the pelvic cavity. It serves as a crucial conduit for distributing postganglionic sympathetic fibers to the lower limbs, perineum, and pelvic viscera. 

#### Location and Course
*   **Position:** It lies in the extraperitoneal connective tissue of the lesser pelvis.
*   **Relations:** Descends vertically anterior to the sacrum and lies medial or directly anterior to the anterior sacral foramina. It is situated deep to the presacral fascia.
*   **Termination:** As the right and left trunks descend, they gradually converge. Inferiorly, they unite directly in front of the coccyx to form a single, median terminal ganglion known as the ganglion impar (or Ganglion of Walther).

#### Ganglia of the Sacral Trunk
*   **Number:** Each trunk typically bears **4 ganglia** (though 4 to 5 may be present).
*   **Characteristics:** These are relatively small, interconnected nodules of postganglionic sympathetic cell bodies.

#### Rami Communicantes
Unlike the thoracic and upper lumbar sympathetic ganglia, the sacral sympathetic ganglia **do not receive white rami communicantes**, because the sympathetic outflow from the spinal cord is strictly restricted to the T1 to L2 spinal segments.
*   **Grey Rami Communicantes:** Each sacral ganglion gives off unmyelinated grey rami communicantes. These postganglionic fibers connect to all the sacral and coccygeal spinal nerves. 

#### Branches and Distribution
The branches of the sacral sympathetic trunk distribute to somatic and visceral structures:

| Branch Type | Destination/Target | Function/Distribution |
| :--- | :--- | :--- |
| **Somatic Branches** | Lower limb and perineal body wall via sacral & coccygeal nerves | Provide vasomotor, sudomotor (sweat glands), and pilomotor (arrector pili) innervation to the lower limb and perineum. |
| **Visceral Branches** | inferior hypogastric plexus | Medial branches known as sacral splanchnic nerves (usually arising from the first two sacral ganglia) join the pelvic plexuses to supply the pelvic organs (e.g., rectum, bladder, genitalia). |
| **Terminal Branches** | Coccygeal region | Small branches from the ganglion impar supply the glomus coccygeum (coccygeal body) and adjacent perineal structures. |

> [!warning] Diagram Alert
> Sacral sympathetic trunk showing its course anterior to the sacrum, the four sacral ganglia, and convergence at the median ganglion impar

#### Clinical Anatomy
*   **Ganglion Impar Block:** Visceral afferent (pain) fibers from the perineum and terminal urogenital regions traverse the ganglion impar. An anesthetic block of the ganglion impar is an effective clinical procedure for managing chronic, intractable perineal pain, often associated with pelvic malignancies.
*   **Sympathectomy:** Sympathetic denervation of the lower limb (for ischemic vascular disease or hyperhidrosis) usually involves the removal of the lumbar ganglia rather than the sacral ganglia. However, understanding the sacral continuation is important because the preganglionic fibers destined for the sacral ganglia descend through the lumbar chain. 

**Mnemonic to remember the Sacral Sympathetic Trunk features:**
**"S-A-C-R-A-L"**
*   **S**planchic nerves (sacral) to pelvic organs
*   **A**nterior to the sacrum
*   **C**onverge at the coccyx
*   **R**ami communicantes (Grey only, no white)
*   **A**utonomic postganglionic fibers
*   **L**ower limb, pelvis, and perineum supply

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
