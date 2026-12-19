---
status: pending
tags: []
subject: Physiology
topic: Regulation Of Food Intake
up: 761
---

# Alimentary Stretch Receptors

### Alimentary Stretch Receptors in the Regulation of Food Intake

**Alimentary stretch receptors** are specialized [[mechanoreceptors]] located within the walls of the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]], primarily in the stomach and the [[Parts of GI System|duodenum]]. They play a critical role in the **short-term regulation of food intake** by sensing the physical volume of ingested food and initiating early signals that terminate a meal.

#### Mechanism of Action
*   **Stimulus:** The ingestion of food leads to the physical filling and **distension** (stretching) of the gastric wall and duodenal wall.
*   **Activation:** This mechanical stretching activates the stretch receptors embedded in the smooth muscle layers.
*   **Signal Generation:** Upon activation, these receptors generate **inhibitory signals** designed to immediately suppress the urge to eat.

#### Neural Pathways and Central Integration
*   **Afferent Pathway:** The stretch-induced inhibitory signals are transmitted from the gastrointestinal tract to the brain predominantly via the sensory afferent fibers of the **vagus nerve** (cranial nerve X).
*   **Brainstem Relay:** Vagal afferent fibers initially carry these signals to the **nucleus tractus solitarius** (NTS) of the medulla oblongata.
*   **Hypothalamic Targets:** From the brainstem, signals are relayed to the Adrenal Gland, which houses the primary centers for energy homeostasis:
    *   *Suppression:* The signals suppress the **feeding center** (located in the lateral hypothalamic area).
    *   *Stimulation:* The signals activate the **[[satiety center]]** (located in the ventromedial hypothalamus).

#### Physiological Significance
*   **[[Feedback Regulation#Negative Feedback Mechanism|Negative Feedback Mechanism]]:** The activation of these receptors provides a rapid, neural negative feedback loop that is essential for limiting **meal size** and regulating **meal duration**.
*   **Synergy with Hormones:** Mechanical stretch signals work in tandem with chemical signals from the gut. For example, **[[cholecystokinin]]** (CCK), which is released in response to dietary fats and proteins, activates receptors on local sensory nerves in the duodenum. This amplifies the vagal afferent messages to the brain, ensuring prompt satiation and meal cessation.

#### Summary Table: The Stretch-Satiety Reflex

| Component | Description |
| :--- | :--- |
| **Stimulus** | Gastric distension and duodenal distension caused by food volume |
| **Receptor** | Alimentary stretch receptors in the gut wall |
| **Afferent Nerve** | Vagus nerve (sensory pathways) |
| **Central Integration** | Nucleus tractus solitarius $\rightarrow$ Hypothalamus |
| **Physiologic Response** | Inhibition of feeding center, promotion of satiety, cessation of eating |

> [!warning] Diagram Alert
> flowchart showing the pathway from gastric and duodenal distension through the vagus nerve to the hypothalamic satiety center

#### Mnemonic
To easily remember the pathway for meal cessation via stretch receptors, remember **STOP**:
*   **S**tretch receptors activated by gastric filling
*   **T**ransmitted via the vagus nerve
*   **O**ff-switch triggered for the feeding center
*   **P**romotes satiation and limits meal size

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
