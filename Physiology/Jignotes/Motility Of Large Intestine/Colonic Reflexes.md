---
status: pending
tags: []
subject: Physiology
topic: Motility Of Large Intestine
up: 693
---

# Colonic Reflexes

Colonic reflexes are specialized neural circuits that regulate the motility of the large intestine (colon), coordinating the movement, storage, and evacuation of feces in response to physiological stimuli from other parts of the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]]. These reflexes ensure that the rate of intestinal transit matches the digestive and absorptive capacities of the gut. 

#### Major Colonic Reflexes

**1. Gastrocolic Reflex**
*   **Stimulus:** Distension of the stomach caused by the entry of freshly masticated food.
*   **Pathway:** A long reflex arc mediated by both the extrinsic nervous system (autonomic nerves) and the intrinsic [[enteric nervous system]].
*   **Response:** Significantly increases colonic motility and initiates [[mass peristalsis]] (mass movements).
*   **Physiological Purpose:** Clears the distal colon of existing fecal matter to make room for the residues of the newly ingested meal. This reflex explains why individuals frequently experience the urge to defecate shortly after a meal. 

**2. Orthocolic Reflex**
*   **Stimulus:** Changing from a supine to an upright position (e.g., rising from bed in the morning).
*   **Response:** Rapidly stimulates colonic motility.
*   **Physiological Purpose:** Promotes the morning urge to defecate in many individuals upon waking and standing up.

**3. Gastroileal Reflex**
*   **Stimulus:** Distension and secretory activity within the stomach.
*   **Response:** Increases motility in the terminal ileum and induces relaxation of the ileocecal sphincter.
*   **Physiological Purpose:** Allows chyme to pass from the small intestine into the cecum (the proximal colon), working in tandem with the gastrocolic reflex to propel contents aborally.

**4. [[Defecation Reflex]]**
*   **Stimulus:** Distension of the rectum caused by mass peristalsis pushing feces into the rectal vault.
*   **Pathway:** Mediated by a spinal reflex (involving the sacral segments of the spinal cord) and local enteric reflexes.
*   **Response:** 
    *   Strong contraction of the rectum and distal colon.
    *   Relaxation of the internal anal sphincter (under involuntary control).
    *   The external anal sphincter, which is composed of striated muscle, remains under voluntary control. If the time and place are socially appropriate, voluntary relaxation of this sphincter permits defecation.

> [!warning] Diagram Alert
> Flowchart demonstrating the sequence of the gastrocolic and defecation reflexes from food ingestion to eventual fecal evacuation

#### Table: Summary of Colonic Reflexes

| Reflex | Stimulus | Primary Effector Site | Physiologic Action |
| :--- | :--- | :--- | :--- |
| **Gastrocolic Reflex** | Stomach distension by food | Colon | Increases mass peristalsis to evacuate previous meal residues. |
| **Orthocolic Reflex** | Rising or standing from bed | Colon | Initiates the morning defecation urge. |
| **Gastroileal Reflex** | Stomach distension | Ileocecal valve & Ileum | Relaxes sphincter, pushing chyme into the large intestine. |
| **Defecation Reflex** | Rectal distension by feces | Anal sphincters & Rectum | Rectal contraction and sphincter relaxation leading to defecation. |

#### Clinical Significance

*   **[[Irritable Bowel Syndrome]] (IBS):** Patients with IBS often present with an exaggerated gastrocolic reflex, which can lead to severe abdominal cramping and an urgent onset of [[Epidemiology & control of acute diarrheal disease|diarrhea]] immediately following a meal.
*   **[[Hirschsprung Disease]] (Congenital Aganglionic Megacolon):** Caused by a failure of the enteric nervous system cells to migrate and develop in a segment of the distal colon. This directly disrupts local reflex pathways, preventing sphincter relaxation and normal motility, ultimately leading to severe [[constipation]] and bowel obstruction.

**Mnemonic to remember the major reflexes propelling food through the lower GI tract:**
**G O G D** ("**G**o **O**ut, **G**et **D**one!")
*   **G**astrocolic
*   **O**rthocolic
*   **G**astroileal
*   **D**efecation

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
