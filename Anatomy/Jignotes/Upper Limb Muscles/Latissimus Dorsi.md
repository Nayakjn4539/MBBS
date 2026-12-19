---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Muscles
up: 369
---

# Latissimus Dorsi

### Origin, Insertion, Nerve Supply, and Action

> [!warning] Diagram Alert
> Posterior view of the back showing the extensive origin and insertion of the latissimus dorsi muscle

| Feature | Description |
| :--- | :--- |
| **Origin** | • Posterior one-third of the outer lip of the iliac crest <br> • Posterior layer of the lumbar fascia (attaching to the lumbar spines and sacral spines) <br> • Spines of the lower six thoracic vertebrae (T7-T12 vertebrae) <br> • Lower four [[ribs]] <br> • Inferior angle of the [[scapula]] |
| **Insertion** | • The muscle winds around the lower border of the [[teres major]] muscle. <br> • Its tendon twists upside down and inserts into the floor of the intertubercular sulcus (bicipital groove) of the [[humerus]]. |
| **Nerve Supply** | • Thoracodorsal nerve (nerve to latissimus dorsi), derived from the posterior cord of the brachial plexus (root values: **C6, C7, C8**). |
| **Action** | • Powerful **adduction**, **extension**, and **medial rotation** of the arm at the [[shoulder joint]]. <br> • Assists in violent expiratory efforts (e.g., coughing or sneezing). |

### Key Anatomical Characteristics 

* **The "Swimmer's Muscle"**: The Latissimus Dorsi is extensively utilized in actions where the upper limb is pulled downward and backward against resistance, making it the chief muscle for swimming, rowing, climbing, and doing pull-ups.
* **Embryological Migration**: It initially develops in the extensor compartment of the upper limb and later migrates to its wide attachment on the trunk. It brings its nerve supply (thoracodorsal nerve) along with it during this migration. 
* **Axillary Wall Contribution**: The muscle forms the lower part of the posterior wall of the axilla and creates the prominent posterior axillary fold.

### Associated Anatomical Spaces

The Latissimus Dorsi forms critical boundaries for several important topographical spaces in the back and upper limb:

* **Triangle of Auscultation**: 
  * The upper horizontal border of the latissimus dorsi forms the **inferior boundary** of this triangle. 
  * (Other boundaries: lateral border of the trapezius and medial border of the scapula).
* **Lumbar Triangle of Petit**: 
  * The lateral border of the latissimus dorsi forms the **medial boundary** of this triangle. 
  * (Other boundaries: posterior border of the external oblique muscle and the iliac crest). This site represents a potential weak point for a [[lumbar hernia]].
* **Quadrangular Space and Triangular Spaces**: It is closely related to the teres major, which participates in forming the boundaries of the quadrangular space, upper triangular space, and lower triangular space of the axilla.

### Applied and Clinical Anatomy

* **Clinical Testing**: The Latissimus Dorsi can be tested clinically by asking the patient to cough. The physician palpates the posterior axillary fold to feel the muscle actively contracting during the expiratory effort.
* **Myocutaneous Flap Reconstruction**: Because of its wide surface area and reliable neurovascular pedicle, the latissimus dorsi myocutaneous flap (supplied by the thoracodorsal vessels) is highly valuable in plastic and reconstructive surgery. It is frequently used for breast reconstruction following a mastectomy, as well as for closing large soft tissue defects or performing a free-functioning muscle transfer.

### Mnemonic for Insertion

**"Lady between two majors"**
This famous mnemonic helps recall the arrangement of muscle insertions in the intertubercular sulcus (bicipital groove) of the humerus:
* **L**ady: Latissimus dorsi inserts into the **floor** of the sulcus.
* **Major**: [[Pectoralis major]] inserts into the **lateral lip**.
* **Major**: Teres major inserts into the **medial lip**.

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
