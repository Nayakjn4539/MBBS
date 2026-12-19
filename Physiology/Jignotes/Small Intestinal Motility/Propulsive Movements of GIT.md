---
status: pending
tags: []
subject: Physiology
topic: Small Intestinal Motility
up: 687
---

# Propulsive Movements of GIT

# Propulsive Movements of the Small Intestine

### Definition and Purpose
Propulsive movements of the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]] are responsible for moving chyme along the length of the gut in the aboral direction (away from the oral cavity). In the small intestine, the primary propulsive movement is **[[peristalsis]]**.
*   **Primary Function:** To propel the contents toward the large intestine while allowing sufficient time for efficient digestion and nutrient absorption.

### Mechanism of Peristalsis
Peristalsis is a highly coordinated reflex response initiated by the distension of the intestinal wall by a food bolus.
*   **Orad (Proximal) Contraction:** The circular muscle contracts *behind* (orad to) the bolus, actively pushing the food forward.
*   **Caudad (Distal) Relaxation:** The circular muscle relaxes *ahead* of (caudad to) the bolus, decreasing resistance to forward movement and allowing the bolus to advance.

> [!warning] Diagram Alert
> Flowchart or schematic showing a bolus in the intestinal lumen with contraction of circular muscle on the orad side and relaxation on the caudad side, demonstrating the direction of propulsion

### Neurotransmitter Regulation
The [[enteric nervous system]] meticulously orchestrates the peristaltic reflex using specific chemical messengers:
*   **Excitatory Transmitters (Orad Contraction):** The release of **[[acetylcholine]]** and **substance P** causes the smooth muscle behind the bolus to contract.
*   **Inhibitory Transmitters (Caudad Relaxation):** The release of **vasoactive intestinal polypeptide** (VIP) and **[[nitric oxide]]** (NO) causes the smooth muscle ahead of the bolus to relax.

> **Mnemonic for Peristaltic Neurotransmitters:**
> **Orad PAcKs a punch:** **P** (Substance P) + **Ac** (Acetylcholine) = Contraction behind the bolus.
> **Caudad gets a VIP NO:** **VIP** (Vasoactive intestinal polypeptide) + **NO** (Nitric oxide) = Relaxation ahead of the bolus.

### Characteristics of Small Intestinal Peristalsis
*   **Velocity:** Peristaltic waves travel at a velocity of **0.5 to 2.0 cm/sec**.
*   **Gradient:** The waves are faster in the proximal intestine and slower in the terminal intestine.
*   **Distance:** The waves are normally weak and usually die out after traveling only **3 to 5 centimeters**. They rarely travel farther than 10 cm.
*   **Net Movement:** Forward movement is very slow, averaging a net transit of only **1 cm/min**.
*   **Total Transit Time:** It takes approximately **3 to 5 hours** for chyme to pass from the pylorus to the ileocecal valve.

### The Law of the Gut
The intrinsic property of the small intestine to propagate peristaltic waves exclusively in the **aboral direction** (from mouth to anus) is known as the **[[Law of the Gut]]**. 

### The Migrating Motor Complex (MMC)
During the fasting state, typical postprandial peristalsis is replaced by a different propulsive pattern called the **[[migrating motor complex]]** (MMC).
*   **Purpose:** To clear undigested residues, cellular debris, and bacteria from the small intestine to prepare for the next meal (acting as the "housekeeper" of the gut).
*   **Hormonal Control:** Regulated primarily by the cyclic release of the gastrointestinal hormone **[[motilin]]**.
*   **Phases of the MMC:**
    1.  **Phase I:** A period of relative quiescence with no active contractions.
    2.  **Phase II:** Small, disorganized, and irregular contractions begin to occur.
    3.  **Phase III:** Large, intense, regular contractions that last for about 10 minutes and sweep uninterrupted along the entire length of the intestine to forcefully push contents into the colon.

### Comparison of Small Intestinal Movements

| Feature | Peristalsis (Propulsive) | [[Segmentation]] (Mixing) |
| :--- | :--- | :--- |
| **Primary Function** | Propulsion of chyme in the aboral direction | Mixing chyme with digestive juices and exposing it to the absorptive mucosa |
| **Movement Type** | Coordinated sequential contraction and relaxation | Rhythmic, localized, alternating "to-and-fro" contractions |
| **State Observed** | Fed state (postprandial) | Fed state (postprandial) |
| **Net Forward Movement**| Yes (~1 cm/min) | Minimal to none; highly retentive to allow time for absorption |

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
