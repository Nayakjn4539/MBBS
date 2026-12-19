---
status: pending
tags: []
subject: Physiology
topic: Motility Of Large Intestine
up: 692
---

# Mass Peristalsis

### Mass Peristalsis of the Large Intestine

**Definition and Significance**
*   **Mass peristalsis** (also referred to as mass movement) is a highly specialized, propulsive type of colonic motility that occurs exclusively within the large intestine.
*   **Primary Function:** Its main role is to forcefully sweep chyme and feces over long distances from the colon into the rectum. 
*   This rapid movement stretches the rectal wall, which is the critical first step in initiating the [[defecation reflex]].

> [!warning] Diagram Alert
> flowchart showing food entering the stomach, triggering the gastrocolic reflex, leading to mass peristalsis in the colon, and ending with feces entering the rectum to trigger the defecation reflex

**Mechanism of Action**
*   Unlike the standard, localized [[peristalsis]] or the slower mixing movements (haustrations) seen elsewhere in the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]], mass peristalsis involves the simultaneous contraction of a large segment of the colon. 
*   It does not occur continuously; rather, it happens only a few times a day, most prominently occurring right after the ingestion of a meal.
*   This coordinated contraction effectively clears out the existing colonic contents to prepare the bowel to receive the digestive residues of the newly eaten food.

**Reflex Regulation**
The initiation and control of mass peristalsis depend heavily on long reflex arcs mediated by the [[enteric nervous system]] and the [[autonomic nervous system]].

| Reflex Pathway | Trigger Mechanism | Physiological Action |
| :--- | :--- | :--- |
| **Gastrocolic reflex** | Stretching of the stomach wall by freshly masticated food. | Sends signals through a long reflex arc that massively increases colonic motility and initiates mass peristalsis to evacuate current colonic contents. |
| **Defecation reflex** | Arrival of feces (pushed by mass peristalsis) causing distension of the rectum. | Triggers a spinal reflex to relax the internal anal sphincter and contract the rectal wall, creating the urge for waste elimination. |

**Clinical Correlates and Dysfunctions**
Disruptions to normal mass peristalsis can lead to significant gastrointestinal disorders:
*   **[[Constipation]]:** A pathologic decrease in bowel movements. If mass peristalsis is infrequent or sluggish, the feces remain in the colon too long, leading to excessive water reabsorption and hard, difficult-to-pass stool.
*   **[[Irritable Bowel Syndrome]] (IBS):** A functional disorder characterized by the dysregulation of colonic motility. Erratic or hyperactive mass movements can cause painful abdominal cramping, often resulting in alternating bouts of diarrhea and constipation.
*   **[[Hirschsprung disease]] (Congenital Megalocolon):** A congenital condition characterized by the failure of the enteric nervous system to develop fully. It leads to an absence of the myenteric plexus (Auerbach's plexus) and postganglionic parasympathetic neurons in a distal segment of the colon. Because mass peristalsis cannot propagate through this aganglionic segment, it acts as a functional obstruction, causing stagnant fecal matter and massive, dangerous dilation of the proximal healthy bowel.

**Mnemonic for Mass Peristalsis Characteristics:**
**M-A-S-S**
*   **M**oves feces into the rectum
*   **A**fter meals (peak occurrence time)
*   **S**timulates the defecation reflex
*   **S**tomach distension triggers it (via the gastrocolic reflex)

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
