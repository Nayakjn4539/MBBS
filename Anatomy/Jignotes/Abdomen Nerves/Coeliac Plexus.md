---
status: pending
tags: []
subject: Anatomy
topic: Abdomen Nerves
up: 612
---

# Coeliac Plexus

The coeliac plexus is the largest of the three major autonomic plexuses in the abdomen (the others being the superior and inferior mesenteric plexuses). It is a dense, extensive network of nerve fibres and ganglia that supplies sympathetic, parasympathetic, and visceral sensory innervation to the abdominal viscera, particularly the derivatives of the foregut.

#### Location and Relations
The coeliac plexus is situated on the posterior abdominal wall at the level of the twelfth thoracic (T12) and first lumbar (L1) vertebrae. 

*   **Central Position:** It forms a dense network that surrounds the coeliac trunk and the proximal portion of the superior mesenteric artery.
*   **Anteriorly:** It is related to the lesser sac (omental bursa) and the posterior wall of the stomach.
*   **Posteriorly:** It lies directly anterior to the crura of the respiratory diaphragm and the beginning of the [[abdominal aorta]].
*   **Laterally:** It is flanked by the right and left suprarenal (adrenal) glands.

> [!warning] Diagram Alert
> transverse section showing the coeliac plexus surrounding the coeliac trunk anterior to the abdominal aorta and crura of the diaphragm

#### Formation and Composition
The coeliac plexus is a mixed autonomic plexus formed by the convergence of several major nerves carrying sympathetic, parasympathetic, and visceral afferent fibres:
1.  **Greater thoracic splanchnic nerves**: Bring preganglionic sympathetic and visceral pain fibres from the thorax.
2.  **Lesser thoracic splanchnic nerves**: Contribute additional sympathetic and visceral sensory fibres.
3.  **Vagal trunks (Anterior and Posterior)**: Bring preganglionic parasympathetic fibres from the vagus nerve (CN X).
4.  **Phrenic nerves**: Contribute sensory and some autonomic filaments.

*Mnemonic for inputs to the coeliac plexus:* **G**reat **L**ittle **V**agus **P**hrenic (Greater splanchnic, Lesser splanchnic, Vagus trunks, Phrenic nerves).

#### Coeliac Ganglia
The plexus unites two irregularly shaped masses of nerve cell bodies known as the coeliac ganglia, which sit on either side of the coeliac trunk.
*   **Upper Part:** The larger, superior portion of each ganglion receives the greater splanchnic nerve.
*   **Lower Part (Aorticorenal Ganglion):** The smaller, inferior portion receives the lesser splanchnic nerve and is often distinctly referred to as the aorticorenal ganglion. It gives off the renal plexus which accompanies the renal vessels.

#### Branches and Secondary Plexuses
The coeliac plexus extends as a series of secondary plexuses that travel like sleeves around the branches of the abdominal aorta to innervate the respective organs. 

| Secondary Plexus | Distribution and Key Features |
| :--- | :--- |
| **Hepatic plexus** | Accompanies the hepatic artery to supply the liver, gallbladder, and bile ducts. |
| **Left gastric plexus** | Travels along the left gastric artery to supply the stomach. |
| **Splenic plexus** | Follows the splenic artery to innervate the vessels and smooth muscle of the spleen. |
| **Phrenic plexus** | Follows the inferior phrenic artery to the diaphragm and suprarenal gland; the *right phrenic plexus* contains a distinct right phrenic ganglion. |
| **Renal & Suprarenal plexuses** | Distributed to the kidneys and adrenal glands, heavily supported by the aorticorenal ganglion. |
| **Gonadal plexus** | Accompanies testicular/ovarian arteries to supply the respective gonads. |

*Note: The coeliac plexus also maintains direct continuity with the superior mesenteric, inferior mesenteric, and intermesenteric plexuses.*

#### Clinical Anatomy

*   **Referred Pain:** Visceral afferent fibres within the coeliac plexus convey pain sensations from the proximal abdominal viscera (e.g., stomach, liver, gallbladder, pancreas). Because these fibres travel back to the lower thoracic spinal cord segments, pain from these organs is often referred to the epigastric region of the anterior abdominal wall.
*   **Coeliac Plexus Blockade:** The plexus can be targeted for anaesthesia or surgical ablation (neurolysis). This procedure is frequently undertaken to manage and treat medically intractable, severe pain arising from upper abdominal malignancies, most notably advanced pancreatic cancer.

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
