---
status: pending
tags: []
subject: Physiology
topic: Regulation Of Respiration
up: 560
---

# Pre-Botzinger Complex

### Pre-Bötzinger Complex (Pre-BÖTC)

#### Location and Anatomy
* Located bilaterally in the medulla.
* Situated anatomically between the nucleus ambiguus and the lateral reticular nucleus.
* Consists of a small group of synaptically coupled pacemaker cells.

#### Core Physiological Functions
* Functions as the **central pattern generator** (CPG) or pacemaker for automatic respiration.
* Spontaneously discharges to initiate and generate the rhythmic inspiratory breathing patterns.
* Transmits rhythmic electrical discharges to the phrenic motor neurons in the spinal cord, which subsequently drive the contraction of the diaphragm.
* Makes synaptic contact with the hypoglossal nuclei, which helps regulate [[airway resistance]] via control of the tongue muscles.

> [!warning] Diagram Alert
> Cross section of the medulla depicting the location of the pre-Botzinger complex between the nucleus ambiguus and the lateral reticular nucleus

#### Receptors and Pharmacological Modulation
The neurons of the Pre-Bötzinger complex express several specific neuro-receptors that strongly modulate the respiratory drive:

| Receptor Type | Endogenous/Exogenous Ligand | Physiological Effect |
| :--- | :--- | :--- |
| **NK1 receptors** | Substance P | Stimulates respiration. |
| **µ-opioid receptors** | Opioids | Inhibits respiration. This suppression is the primary mechanism behind opioid-induced respiratory depression, a major limiting factor in [[Anaesthesia and Pain Relief#Pain Management\|pain management]]. |
| **[[5-HT receptors and signaling mechanisms#5-HT4 Receptor\|5-HT4 receptor]]** | [[Serotonin]] (5-HT) / 5-HT4 agonists | Use of 5-HT4 agonists blocks the inhibitory effects of opioids on respiration without diminishing their analgesic properties. |

#### Responses to Physiological and Chemical Stressors
* **[[Hypoxia]]**: Under severely hypoxic conditions, the normal rhythmic discharge of these pacemaker cells is altered and shifts to a pattern associated with **gasping**.
* **[[Cadmium]]**: Exposure of these neural cells to cadmium induces occasional sigh-like respiratory discharge patterns.

#### Mnemonic
**"Pre-Bot Paces Breathing"**
* **Pre-Bot**zinger complex acts as the **P**acemaker for **B**reathing (initiating the rhythmic respiratory pattern).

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
