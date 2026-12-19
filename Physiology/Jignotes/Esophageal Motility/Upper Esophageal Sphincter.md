---
status: pending
tags: []
subject: Physiology
topic: Esophageal Motility
up: 678
---

# Upper Esophageal Sphincter

### Upper Esophageal Sphincter (UES)

The Upper Esophageal Sphincter (UES) is a crucial anatomical and physiological valve located at the junction of the [[pharynx]] and the upper esophagus. It regulates the passage of materials between the oral cavity and the gastrointestinal tract while protecting the airway.

#### Anatomical Features
*   **Structure:** It is primarily a physiological sphincter formed by the continuous tonic contraction of the surrounding musculature.
*   **Muscle Type:** Unlike the lower portions of the esophagus (which consist of smooth muscle), the UES and the upper third of the esophagus are composed of striated muscle (skeletal muscle).
*   **Innervation:** Despite being composed of striated muscle, the UES is predominantly innervated by the vagus nerve (cranial nerve X), alongside the [[glossopharyngeal nerve]] (cranial nerve IX), which carry motor impulses triggered by the swallowing center in the medulla.

#### Physiological Functions
The Upper Esophageal Sphincter alternates between a state of tonic constriction and brief, reflexive relaxation based on the phase of [[deglutition]] (swallowing) and respiration.

| State | UES Action | Physiological Purpose |
| :--- | :--- | :--- |
| **Resting (Between meals)** | Tonically contracted | Prevents the entry of air into the esophagus and [[Right-Sided Heart Failure#Gastrointestinal Tract\|gastrointestinal tract]] during normal breathing. <br><br> Protects the pharynx and airway from any regurgitated gastric acid or food. |
| **During Swallowing** | Reflexively relaxes | Opens momentarily to allow the food bolus to pass seamlessly from the pharynx into the esophageal body. |
| **Post-Swallowing** | Rapidly constricts | Immediately closes after the food bolus has passed to prevent retrograde regurgitation back into the [[oral cavity]] or respiratory tract. |

#### Role in the Pharyngeal Phase of Deglutition
The relaxation of the UES is an involuntary reflex that occurs during the **pharyngeal phase** of swallowing:
1. When a food bolus touches the receptors at the pharyngeal opening, afferent impulses travel to the nucleus tractus solitarius and nucleus ambiguous in the medulla.
2. The [[larynx]] is reflexively pulled forward and upward against the [[epiglottis]], a mechanical action that physically assists in pulling the UES open.
3. Simultaneously, efferent vagal signals cause the UES to **relax**, widening the passage for the food bolus.
4. Once the bolus enters the esophagus, a primary peristaltic wave is initiated, and the UES rapidly **constricts** to secure the bolus within the digestive tract.

**Mnemonic to remember UES core functions:** 
Think of the **ABC**s of the UES:
*   **A**ir entry prevention (keeps air out of the stomach during breathing).
*   **B**olus passage (relaxes to let food in).
*   **C**hoking prevention (constricts to stop food from backing up into the airway).

> [!warning] Diagram Alert
> Schematic diagram of the pharynx, upper esophageal sphincter, and upper esophagus showing the passage of a food bolus during the pharyngeal phase of swallowing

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
