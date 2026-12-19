---
status: pending
tags: []
subject: Physiology
topic: Small Intestinal Motility
up: 688
---

# Law of the Gut

### Definition and Core Concept
The **Law of the Gut** (also known as the rule of [[peristalsis]]) states that the peristaltic movements of the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]] invariably travel in an **aboral direction** (away from the [[oral cavity]] and toward the anus). This unidirectional propulsion ensures the continuous forward movement of chyme along the small intestine for optimal digestion and absorption, preventing retrograde flow. 

This directional movement is the direct functional manifestation of the **myenteric reflex** (or **peristaltic reflex**). The sum of the peristaltic reflex and the aboral direction of movement constitutes the Law of the Gut.

---

### Mechanism: The Peristaltic Reflex
The mechanism underlying the Law of the Gut relies on a highly coordinated sequence of smooth muscle contractions and relaxations triggered by local distention. 

1. **Stimulus:** When a food bolus or chyme enters a segment of the small intestine, it stretches the intestinal wall. 
2. **Sensory Afferents:** The local distention stimulates mechanoreceptors in the gut mucosa, sending afferent signals to the **[[enteric nervous system]]** (specifically the **myenteric plexus** or Auerbach's plexus).
3. **Orad Response (Proximal to the bolus):** A contractile ring appears 2 to 3 centimeters behind the distention. The circular smooth muscle contracts forcefully, preventing the bolus from moving backward.
4. **Caudad Response (Distal to the bolus):** Simultaneously, the circular smooth muscle in front of the bolus undergoes **receptive relaxation**. 
5. **Propulsion:** The combination of proximal contraction and distal relaxation pushes the chyme forward (aborally) 5 to 10 centimeters before the wave dies out.

> [!warning] Diagram Alert
> mechanism of the law of the gut showing orad contraction behind a food bolus and caudad receptive relaxation in the small intestine

---

### Role of the Enteric Nervous System
The Law of the Gut is entirely dependent on an intact **enteric nervous system**. 
* The primary control center is the **myenteric plexus**, which lies sandwiched between the longitudinal and circular muscle layers of the gastrointestinal tract.
* If the myenteric plexus is paralyzed, congenitally absent, or pharmacologically blocked (e.g., by [[atropine]]), the peristaltic reflex is severely depressed or completely abolished, and the Law of the Gut fails.

---

### Neurotransmitters Mediating the Reflex
The synchronized "contract behind, relax ahead" mechanism is tightly regulated by specific neurotransmitters released by [[enteric motor neurons]].

| Response | Location Relative to Bolus | Mediating Neurotransmitters | Effect on Circular Smooth Muscle |
| :--- | :--- | :--- | :--- |
| **Excitatory (Contractile)** | Orad (Proximal / "Above") | **[[Acetylcholine]]** (ACh), **Substance P** | Contraction (propels bolus forward) |
| **Inhibitory (Relaxant)** | Caudad (Distal / "Below") | **[[Vasoactive intestinal peptide]]** (VIP), **[[Nitric oxide]]** (NO) | Relaxation (reduces resistance to forward flow) |

***Mnemonic to remember the neurotransmitters:*** 
**"AC/DC"** 
**A**cetylcholine **C**ontracts (Proximal). 
**D**ownstream **C**alms via VIP and NO (Distal). 

---

### Clinical Significance
* **Hirschsprung's disease (Congenital Aganglionic Megacolon):** A condition where the enteric nervous system (including the myenteric plexus) fails to develop in a distal segment of the gut. Without the local neuronal circuitry, the peristaltic reflex cannot occur in that segment, breaking the Law of the Gut. This results in severe functional obstruction and massive dilation of the proximal bowel (megacolon).
* **[[Paralytic Ileus]]:** Following abdominal surgery, trauma, or severe infection, the enteric nervous system can be temporarily inhibited. The absence of the Law of the Gut halts gastrointestinal motility, leading to a buildup of gas and secretions.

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
