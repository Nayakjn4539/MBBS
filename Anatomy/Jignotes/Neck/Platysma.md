---
status: pending
tags: []
subject: Anatomy
topic: Neck
up: 1090
---
# Platysma

### Platysma Muscle

The platysma is a broad, thin sheet of subcutaneous muscle situated primarily within the anterior and lateral aspects of the neck. It represents a superficial muscular layer intimately related to the skin and connective tissues. 

#### Anatomical Position and Features
*   **Fascial Location:** The muscle is embedded entirely within the [[Superficial fascia]] of the neck.
*   **Decussation:** The upper decussating (crossing) fibers of the platysma meet in the anterior median region, approximately **1 to 2 cm below the chin**.
*   **Regional Coverage:** It serves as a superficial covering over the major triangles of the neck. It is found in the superficial fascia overlying both the **anterior triangle** and the roof of the **posterior triangle** of the neck.

> [!warning] Diagram Alert
> anterolateral view of the neck showing the platysma muscle in the superficial fascia and the structures lying deep to it

#### Structures Deep to the Platysma
Because the platysma lies so superficially, several critical neurovascular and lymphatic structures course immediately deep to it, resting between the muscle and the deep cervical fascia. 

**Deep Relations Include:**
1.  **Cutaneous nerves** of the neck.
2.  **Superficial veins**, particularly the anterior jugular vein (which begins in the submental region and descends about 1 cm from the median plane) and the external jugular vein.
3.  **Lymph vessels** and superficial lymph nodes.
4.  **Small cutaneous arteries**.
5.  The **Investing layer of deep cervical fascia** (which forms the direct roof of the posterior triangle deep to the superficial fascia).

> **Mnemonic for Structures Deep to Platysma:**
> **C**ats **V**iew **L**ittle **A**rteries
> *   **C**utaneous nerves
> *   **V**eins (Superficial)
> *   **L**ymphatics (Nodes and vessels)
> *   **A**rteries (Small)

#### Clinical Anatomy
*   **Surgical Incisions and Scarring:** During surgical procedures involving the neck (e.g., thyroidectomy, tracheostomy), incisions inevitably pass through the platysma. 
*   **Suturing Technique:** The surgeon must carefully approximate and **stitch the platysma muscle separately** from the skin and deeper layers during closure. 
*   **Consequence of Improper Closure:** If the platysma is not sutured separately, the skin will adhere directly to the deeper neck muscles. As the deep muscles contract during regular movements, they will stretch the overlying skin, resulting in an ugly, widened surgical scar.

### Summary Table: Key Features of Platysma

| Feature | Description |
| :--- | :--- |
| **Muscle Type** | Subcutaneous muscle |
| **Location** | Within the superficial fascia of the neck |
| **Midline Feature** | Upper fibers decussate 1-2 cm below the chin |
| **Covers** | Anterior and posterior triangles of the neck |
| **Surgical Importance** | Must be sutured separately to prevent widened, adherent scars |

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
