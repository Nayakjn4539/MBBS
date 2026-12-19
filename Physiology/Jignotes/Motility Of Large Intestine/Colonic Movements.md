---
status: pending
tags: []
subject: Physiology
topic: Motility Of Large Intestine
up: 691
---

# Colonic Movements

### Overview of Colonic Motility
The primary functions of the large intestine (specifically the colon) are the absorption of water and [[Normal maintenance fluid and electrolyte requirements|electrolytes]] from chyme and the storage of fecal matter until it can be eliminated. Colonic motility is generally sluggish compared to the small intestine, which allows prolonged exposure of the luminal contents to the absorptive colonic mucosa.

> [!warning] Diagram Alert
> anatomy of the large intestine showing teniae coli and haustra

### Anatomical Basis of Colonic Motility
*   **Circular muscle:** Arranged in complete rings around the colon. Contraction divides the colon into segments called haustra.
*   **Longitudinal muscle:** The outer muscle layer is not continuous but is specialized into three distinct, flat bands known as the teniae coli.
*   **[[Enteric nervous system]]:** Both the myenteric plexus and submucosal plexus coordinate contractions, regulated by parasympathetic innervation (via the vagus nerve and pelvic nerves) and sympathetic innervation. 

### Types of Colonic Movements
Colonic movements are broadly classified into two major functional types:

#### 1. Mixing Movements (Haustrations or Haustral Contractions)
*   **Mechanism:** Combined contractions of the circular muscle and the teniae coli cause the uncontracted portions of the large intestine to bulge outward into sac-like structures called haustra. 
*   **Function:** These contractions squeeze and roll the chyme (or feces), exposing all the fecal material to the colonic mucosa to facilitate the reabsorption of fluid and electrolytes.
*   **Characteristics:** They are slow, localized segmenting contractions that do not significantly propel the contents forward but rather mix and turn them over. 

#### 2. Propulsive Movements (Mass Movements or [[Mass Peristalsis]])
*   **Mechanism:** A modified type of [[peristalsis]] that occurs in the colon. A constrictive ring appears, and rapidly, the colonic segments distal to it contract as a unit, pushing the fecal material *en masse* down the colon.
*   **Function:** To propel feces rapidly over long distances, particularly from the transverse colon to the sigmoid colon and rectum.
*   **Characteristics:** Usually occurs only 1 to 3 times a day, most commonly for about 15 minutes during the first hour after breakfast. When mass peristalsis forces feces into the rectum, the desire for defecation is consciously felt.

### Comparison of Colonic Movements

| Feature | Haustral Contractions | Mass Movements |
| :--- | :--- | :--- |
| **Primary Function** | Mixing, fluid and electrolyte absorption | Rapid aboral propulsion of feces |
| **Frequency** | Continuous, slow rhythmic contractions | 1 to 3 times daily (typically postprandial) |
| **Segments Involved** | Localized segments (haustra) | Large segments acting as a single unit |
| **Result** | Desiccation of chyme into solid feces | Forces feces into the rectum for elimination |

### Reflexes Controlling Colonic Motility
*   **Gastrocolic Reflex:** Distension of the stomach by food triggers a long neural reflex that significantly increases colonic motility and initiates mass movements. This clears the colon to make way for the residues of the new meal.
*   **Orthocolic Reflex:** Activated upon waking and standing up in the morning, promoting a morning urge to defecate.
*   **[[Defecation Reflex]]:** Initiated when mass movements propel feces into the rectum. Distension of the rectal wall triggers the relaxation of the internal anal sphincter and contraction of the rectum.

> [!warning] Diagram Alert
> flowchart showing the gastrocolic reflex leading to mass peristalsis and the defecation reflex

💡 **Mnemonic:**
To remember the primary functions and movements of the colon, think of **HMD**:
*   **H**austrations (mix and dry)
*   **M**ass movements (propel)
*   **D**efecation (expel)

### Applied Physiology (Clinical Significance)
*   **[[Hirschsprung Disease]] (Congenital Aganglionic Megacolon):** A condition characterized by the failure of the enteric nervous system (specifically ganglion cells) to develop in a segment of the distal colon during fetal life. The aganglionic segment remains permanently contracted, lacking normal colonic motility, leading to severe obstruction and massive dilation of the proximal colon (megacolon).
*   **[[Constipation]]:** A pathologic decrease in bowel movements characterized by slow transit time, allowing excessive water reabsorption. It leads to hard, dry feces. 
*   **[[Acute Diarrhoeal Diseases|Diarrhea]]:** Characterized by rapid colonic transit, reducing the time available for fluid absorption and leading to watery stools. 
*   **[[Irritable Bowel Syndrome]] (IBS):** A functional disorder of gastrointestinal motility that can present as diarrhea-predominant, constipation-predominant, or alternating bowel habits, often associated with abdominal cramping.
*   **[[Peptide YY]] function (The "Ileal Brake"):** An endocrine hormone released by the colon and terminal ileum in response to lipids. It decreases [[gastric emptying]] and slows intestinal propulsive motility, ensuring adequate time for nutrient absorption in the proximal gut.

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
