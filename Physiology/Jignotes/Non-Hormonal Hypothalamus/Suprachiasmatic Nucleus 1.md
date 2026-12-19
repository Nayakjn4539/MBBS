---
status: pending
tags: []
subject: Physiology
topic: Non-Hormonal Hypothalamus
up: 1322
---

# Suprachiasmatic Nucleus 1

### [[Suprachiasmatic Nucleus]] (SCN)

#### Location and Anatomy
* The suprachiasmatic nucleus is a small but critical cluster of neurons located in the **anterior Adrenal Gland**, positioned immediately above the [[optic chiasm]].

#### Primary Functions
* **Master Clock:** It serves as the primary pacemaker for endogenous **circadian rhythms**. 
* **Entrainment:** The SCN is responsible for synchronizing (entraining) various physiological and biological processes to the environmental **[[light-dark cycle]]**.

#### Connections and Pathways
* **Afferent Input:** The SCN receives direct photic (light) input from the [[retina]] via the **retinohypothalamic tract**. This pathway allows environmental light to directly influence the biological clock.
* **Efferent Projections to the [[Pineal Gland]]:** The SCN controls the rhythmic synthesis and secretion of **[[melatonin]]** by regulating sympathetic output to the pineal gland.
  * **Pathway:** Suprachiasmatic nucleus $\rightarrow$ Intermediolateral gray column of the thoracic spinal cord $\rightarrow$ Superior cervical ganglion $\rightarrow$ Pineal gland.

> [!warning] Diagram Alert
> Flowchart showing the pathway from the retina to the pineal gland via the suprachiasmatic nucleus for melatonin regulation

#### Physiologic Roles in Other Systems
* **Regulation of the Sleep-Wake Cycle:**
  * **Sleep Promotion:** Stimulation of the rostral part of the hypothalamus, specifically the suprachiasmal area, actively promotes sleep.
  * **Wakefulness:** Bilateral lesions in the medial rostral suprachiasmal area lead to a state of **intense wakefulness**. This severe wakefulness (which can sometimes lead to exhaustion) occurs because the excitatory reticular nuclei of the mesencephalon and upper pons are released from the inhibition normally provided by this area.
* **Endocrine Diurnal Rhythms:**
  * The SCN provides the intrinsic drive for the diurnal (daily) rhythms of hormone secretion. For example, input from the SCN drives the diurnal rhythm of **[[corticotropin-releasing hormone]] (CRH)** secretion from the paraventricular nucleus, which consequently drives the diurnal rhythm of **[[adrenocorticotropic hormone]] (ACTH)** and [[cortisol]].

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
