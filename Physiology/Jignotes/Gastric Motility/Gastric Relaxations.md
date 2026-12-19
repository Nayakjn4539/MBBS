---
status: pending
tags: []
subject: Physiology
topic: Gastric Motility
up: 682
---

# Gastric Relaxations

The primary function of the proximal stomach (fundus and upper body) is to act as a reservoir for the temporary storage of large quantities of food. To accommodate a meal without causing a massive increase in intragastric pressure, the gastric smooth muscle must relax in a highly coordinated manner. This physiological adaptation is crucial for normal digestion and controlled [[gastric emptying]]. 

#### Types of Gastric Relaxations
Gastric relaxation occurs in three distinct, sequential phases that match the progression of a meal through the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]].

**1. Receptive Relaxation**
*   **Trigger:** The act of swallowing (deglutition).
*   **Mechanism:** Initiated by mechanical stimulation of the [[pharynx]] and mediated by a central vagovagal reflex. Vagal efferent fibers synapse on the [[enteric nervous system]], releasing inhibitory neurotransmitters—primarily vasoactive intestinal polypeptide (VIP) and [[nitric oxide]] (NO)—which relax the smooth muscle of the proximal stomach.
*   **Significance:** Anticipates the arrival of food, preventing a spike in pressure when the bolus initially enters the stomach.

**2. Adaptive Relaxation**
*   **Trigger:** Distension of the stomach wall by the entering food.
*   **Mechanism:** As food accumulates, local stretch receptors are activated, triggering a vagovagal reflex that causes further relaxation of the gastric reservoir.
*   **Significance:** Allows the stomach to comfortably accommodate and store up to 1.5 liters of food and fluid without significantly raising intragastric pressure. 

**3. Feedback Relaxation (Enterogastric Reflex)**
*   **Trigger:** The presence of acidic, hypertonic, or fat-rich chyme entering the [[Parts of GI System|duodenum]].
*   **Mechanism:** Mediated through both neural pathways (the reverse enterogastric reflex) and hormonal pathways involving the release of [[cholecystokinin]] (CCK), [[secretin]], and [[gastric inhibitory peptide]] (GIP) from the small intestine. 
*   **Significance:** Relaxes the stomach and inhibits further gastric motility to delay gastric emptying, ensuring that the duodenum is not overwhelmed and has adequate time for digestion and absorption.

> [!warning] Diagram Alert
> Flowchart illustrating the vagovagal reflex pathway: Afferent signals from pharyngeal/gastric stretch receptors → Vagal center in Medulla → Vagal efferent output → Enteric inhibitory neurons (releasing NO/VIP) → Relaxation of Proximal Stomach

#### Summary of Gastric Relaxations

| Type of Relaxation | Primary Trigger | Primary Mediators | Main Physiological Purpose |
| :--- | :--- | :--- | :--- |
| **Receptive** | Swallowing | Vagovagal reflex, Nitric oxide, Vasoactive intestinal polypeptide | Prepares the proximal stomach to receive a food bolus |
| **Adaptive** | Gastric distension | Vagovagal reflex, Intrinsic enteric nervous system | Allows storage of large meals without increasing intragastric pressure |
| **Feedback** | Duodenal filling | Enterogastric reflex, Cholecystokinin, Secretin | Delays gastric emptying for optimal downstream digestion |

> **Mnemonic:** To remember the sequence and types of gastric relaxations, think of **R-A-F** (like the Royal Air Force flying food into the stomach):
> **R**eceptive (getting ready)
> **A**daptive (making room)
> **F**eedback (slowing down)

#### Applied Physiology & Clinical Significance

*   **Dumping Syndrome:** 
    *   *Pathophysiology:* Occurs when the reservoir function and adaptive relaxation of the stomach are lost, most commonly following surgical procedures like a [[gastrectomy]] or gastric bypass.
    *   *Clinical Presentation:* Without adaptive relaxation to store the food, a large volume of hypertonic meal empties rapidly directly into the small intestine. This draws a massive amount of fluid from the blood into the gut lumen, causing acute hypovolemia, [[Postural Hypotension|hypotension]], weakness, dizziness, and sweating.
    *   *Management:* Patients must eat very small meals and limit simple sugars to prevent the rapid osmotic fluid shifts.
*   **Vagotomy:** 
    *   Surgical severing of the vagus nerve (historically used to treat severe [[peptic ulcer disease]]) abolishes both receptive and adaptive relaxations. As a result, the stomach cannot relax to accommodate food, leading to increased intragastric pressure even with small meals, accelerating the emptying of liquids, and causing early satiety.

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
