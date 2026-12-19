---
status: pending
tags: []
subject: Physiology
topic: Small Intestinal Motility
up: 690
---

# Intestinal Reflexes

### Overview of Intestinal Reflexes

Intestinal reflexes are highly coordinated neural circuits that regulate and integrate the functions of the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]] (GIT). They are essential for matching the rate of gastrointestinal motility and gastrointestinal secretion to the functional capacity of different segments of the gut. 

Reflexes regulating the small intestine and related structures are broadly classified into two categories based on their neural pathways:
*   **Short Reflexes**: Contained entirely within the [[enteric nervous system]] (ENS) located in the gut wall (often called the "mini-brain" of the gut). These reflexes do not require signaling to the [[central nervous system]] (CNS).
*   **Long Reflexes**: Involve sensory afferent fibers that send signals from the gut to the central nervous system (spinal cord or brainstem) and return via autonomic efferent fibers (sympathetic nerves or parasympathetic nerves) to modify gastrointestinal function.

> [!warning] Diagram Alert
> Flowchart illustrating the pathway of short reflexes completely within the enteric nervous system versus long reflexes traveling to the central nervous system and back via autonomic nerves

---

### Key Gastrointestinal Reflexes

The naming convention of these reflexes is highly intuitive: the **first part** of the name dictates the *origin of the stimulus*, and the **second part** of the name dictates the *target organ* experiencing the effect.

#### 1. Gastroileal Reflex
*   **Stimulus:** Distension of the stomach by the presence of a new meal.
*   **Target:** Ileum and ileocecal valve.
*   **Effect:** Increases ileal motility and forces the relaxation of the ileocecal sphincter. 
*   **Purpose:** Empties the remaining chyme from the small intestine into the colon to make room for the newly ingested food coming down from the stomach.

#### 2. Enterogastric Reflex
*   **Stimulus:** Distension of the small intestine (especially the [[Parts of GI System|duodenum]]), or the presence of excessive acid, hypertonic fluid, or protein breakdown products in the intestinal lumen.
*   **Target:** Stomach.
*   **Effect:** Strong inhibition of gastric motility and gastric acid secretion.
*   **Purpose:** Slows down [[gastric emptying]] to prevent the duodenum from being overwhelmed by more acidic chyme than it can effectively digest and neutralize. This is an example of a short reflex mediated by the myenteric plexus as well as a long reflex via vagus nerves and sympathetic fibers.

#### 3. Intestinointestinal Reflex
*   **Stimulus:** Severe overdistension or chemical/mechanical irritation of a localized segment of the small intestine.
*   **Target:** The rest of the small intestine.
*   **Effect:** Inhibits intestinal motility and causes widespread relaxation of the bowel smooth muscle.
*   **Purpose:** A protective mechanism to prevent further propulsion of chyme into an already obstructed, irritated, or damaged segment of the intestine.

#### 4. Gastrocolic Reflex
*   **Stimulus:** Distension of the stomach with food.
*   **Target:** Colon (Large intestine).
*   **Effect:** Triggers [[mass peristalsis]] (or mass movements) in the colon.
*   **Purpose:** Sweeps existing feces into the rectum to clear the colon and make way for the new meal currently being digested.

#### 5. Peritoneointestinal Reflex
*   **Stimulus:** Irritation of the peritoneum (such as from [[peritonitis]], abdominal surgery, or severe abdominal trauma).
*   **Target:** Entire gastrointestinal tract.
*   **Effect:** Profound inhibition of all gastrointestinal motility.
*   **Purpose:** Keeps the abdominal organs still to prevent the spread of inflammation or infection, clinically resulting in a condition known as [[paralytic ileus]].

#### 6. [[Defecation Reflex]]
*   **Stimulus:** Distension of the rectum caused by the arrival of feces (often pushed there by the gastrocolic reflex).
*   **Target:** Internal anal sphincter and rectal smooth muscle.
*   **Effect:** Causes contraction of the rectum and relaxation of the internal anal sphincter.
*   **Purpose:** Initiates the process of defecation (which can be voluntarily suppressed via the external anal sphincter).

---

### Summary of Intestinal Reflexes

| Reflex Name | Origin of Stimulus | Target Organ | Physiological Effect | Clinical Significance |
| :--- | :--- | :--- | :--- | :--- |
| **Gastroileal Reflex** | Stomach | Ileum | ↑ Ileal motility, relaxes ileocecal valve | Empties small intestine for new meal |
| **Enterogastric Reflex** | Small Intestine | Stomach | ↓ Gastric emptying, ↓ Gastric secretion | Prevents duodenal overload (acid/fats) |
| **Intestinointestinal Reflex**| Small Intestine | Small Intestine | ↓ Intestinal motility (bowel relaxation) | Protects against bowel injury/obstruction |
| **Gastrocolic Reflex** | Stomach | Colon | ↑ Mass peristalsis | Triggers urge to defecate after eating |
| **Peritoneointestinal Reflex**| Peritoneum | Entire GIT | ↓ All gastrointestinal motility | Causes paralytic ileus after surgery |

---

### 💡 Mnemonics for GI Reflexes

**The Name Game Rule:**
Always read the reflex name like a flight ticket—**Departure to Destination**.
*   **Gastro-ileal**: Departs from *Gastro* (Stomach), arrives at *Ileum*. (Stomach says: "Make room, incoming!")
*   **Entero-gastric**: Departs from *Entero* (Intestine), arrives at *Gastric* (Stomach). (Intestine says: "Stop sending food, I'm full!")
*   **Gastro-colic**: Departs from *Gastro* (Stomach), arrives at *Colon*. (Stomach says: "Clear the pipes, new cargo!")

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
