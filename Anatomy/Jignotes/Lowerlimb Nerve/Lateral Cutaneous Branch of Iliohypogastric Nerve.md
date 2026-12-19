---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Nerve
up: 863
---

# Lateral Cutaneous Branch of Iliohypogastric Nerve

**Origin and Root Value**
*   The lateral cutaneous branch is one of the two terminal sensory branches of the [[Iliohypogastric nerve]].
*   **Root Value:** Derived from the ventral primary ramus of **L1** (often receiving a communicating branch from the **T12** ventral ramus, also known as the subcostal nerve). 
*   It is a structural component of the superior portion of the [[Lumbar plexus]].

**Course and Relations**
*   The main trunk of the iliohypogastric nerve emerges from the upper lateral border of the *psoas major* muscle, running obliquely across the anterior surface of the *quadratus lumborum* and posterior to the inferior pole of the kidney.
*   Just superior to the Iliac crest, the nerve enters the posterior part of the *transversus abdominis* muscle and travels anteriorly in the neurovascular plane (between the *transversus abdominis* and the *internal abdominal oblique*).
*   Along this path, it gives off the **lateral cutaneous branch**.
*   This lateral branch pierces both the *internal abdominal oblique* and the *external abdominal oblique* muscles directly above the iliac crest.
*   After penetrating the abdominal musculature, it descends over the iliac crest to enter the superficial fascia of the buttock.

> [!warning] Diagram Alert
> course of the iliohypogastric nerve showing the lateral cutaneous branch piercing the external and internal oblique muscles to cross over the iliac crest

**Distribution and Supply**
*   **Sensory Innervation:** It is purely a sensory branch that supplies the skin of the **posterolateral Gluteal region**.
*   *Anatomical correlation:* While the lateral cutaneous branch covers the upper posterolateral buttock, the other terminal branch (the anterior cutaneous branch) pierces the aponeurosis of the external oblique further medially to supply the skin of the hypogastric region. 

**Clinical Anatomy**
*   **Iatrogenic Injury:** The lateral cutaneous branch is highly vulnerable to transection or stretching during surgical procedures involving the iliac crest, such as harvesting bone grafts from the anterior iliac crest or during wide lower abdominal incisions. 
*   **Neuropathy Symptoms:** Damage to this specific branch results in localized numbness, tingling, or radiating neuropathic pain over the posterolateral buttock.
*   **Regional Anesthesia:** This branch, along with the main nerve trunk, is effectively anesthetized during a Transversus Abdominis Plane (TAP) block or a targeted ilioinguinal/iliohypogastric nerve block, providing somatic analgesia for surgical procedures of the lower abdomen and upper pelvis.

**Summary of the Lateral Cutaneous Branch**

| Anatomical Feature | Description |
| :--- | :--- |
| **Parent Nerve** | Iliohypogastric nerve |
| **Spinal Segments** | L1 (with variable T12 contribution) |
| **Muscles Pierced** | Internal abdominal oblique, External abdominal oblique |
| **Key Bony Landmark** | Crosses superficial to the iliac crest |
| **Target Tissue** | Skin of the upper posterolateral gluteal region |

**Mnemonic for the Branches of the Iliohypogastric Nerve:**
Remember the terminal cutaneous branches with the acronym **"L.A."**
*   **L**ateral cutaneous branch $\rightarrow$ goes to the lateral buttock (gluteal region)
*   **A**nterior cutaneous branch $\rightarrow$ goes to the anterior abdomen (hypogastric region)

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
