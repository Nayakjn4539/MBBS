---
status: pending
tags: []
subject: Physiology
topic: Regulation Of Respiration
up: 564
---

# Central Chemoreceptors

### Central Chemoreceptors in the Regulation of Respiration

Central chemoreceptors are highly specialized sensory cells that play a fundamental role in the chemical control of breathing. They constantly monitor the chemical composition of the [[cerebrospinal fluid]] (CSF) and the brain interstitial fluid to adjust the rate and depth of pulmonary ventilation in order to maintain acid-base homeostasis. 

#### Location and Anatomy
*   **Primary Location:** Located bilaterally just below the ventrolateral surface of the medulla oblongata, lying only about 0.2 millimeters beneath the ventral medullary surface.
*   **Proximity to Fluid Compartments:** Their superficial location allows them to be directly bathed by the cerebrospinal fluid (CSF) and locally formed brain interstitial fluid.
*   **Relationship to Respiratory Centers:** The chemosensitive area is anatomically separate from the [[dorsal respiratory group]] (DRG) and [[ventral respiratory group]] (VRG) but sends powerful excitatory signals to these respiratory centers to drive ventilation.
*   **Additional Sites:** Evidence also suggests the presence of additional chemosensitive cells in the vicinity of the solitary tract nuclei, locus coeruleus, and Adrenal Gland.

#### Stimuli and Sensitivity
*   **Direct Stimulus:** The central chemoreceptors are highly and directly sensitive to changes in the hydrogen ion concentration ($H^+$) in the cerebrospinal fluid.
*   **Indirect Stimulus:** They are highly responsive to changes in arterial partial pressure of carbon dioxide (PaCO2), which acts as the most potent indirect stimulus.
*   ***Lack of Hypoxic Drive:*** Unlike [[peripheral chemoreceptors]], the central chemoreceptors are **not** stimulated by a decrease in arterial oxygen tension (PaO2) or [[hypoxia]].

#### The Blood-Brain Barrier and the $CO_2$/$H^+$ Paradox
The mechanism by which blood $CO_2$ stimulates the respiratory center is considered a physiological paradox because $H^+$ is the direct trigger, yet blood $CO_2$ affects respiration much more strongly than blood $H^+$ does.

1.  **Impermeability to Ions:** The Blood-Brain Barrier is relatively impermeable to circulating $H^+$ and bicarbonate ions ($HCO_3^-$). Therefore, metabolic acidemia (high blood $H^+$) has a limited immediate effect on central chemoreceptors.
2.  **Diffusion of Carbon Dioxide:** $CO_2$ is highly lipid-soluble and diffuses across the blood-brain barrier from the arterial blood into the cerebrospinal fluid and brain interstitial fluid almost as if the barrier did not exist.
3.  **Hydration Reaction:** Once inside the CSF, $CO_2$ reacts with $H_2O$ to form carbonic acid ($H_2CO_3$). This reaction is catalyzed by the enzyme carbonic anhydrase.
4.  **Dissociation:** The carbonic acid immediately dissociates into $H^+$ and $HCO_3^-$.
5.  **Receptor Activation:** The newly generated $H^+$ ions directly stimulate the central chemoreceptors, which in turn excite the [[medullary respiratory centers]] to drastically increase ventilation.

> **Mnemonic:** 
> **"C**entral **C**hemoreceptors **C**an't **C**atch **H**ydrogen"
> **C**irculating $H^+$ is blocked by the BBB.
> **C**arbon dioxide **C**rosses effortlessly. 
> **C**O2 **C**reates $H^+$ centrally to trigger breathing.

> [!warning] Diagram Alert
> Flowchart demonstrating arterial CO2 crossing the blood-brain barrier, converting into carbonic acid via carbonic anhydrase, dissociating into H+ and HCO3-, and the resultant H+ stimulating the central chemoreceptors located on the ventral medulla.

#### Normal Chemical Values (CSF vs. Arterial Blood)
Because the blood-brain barrier limits the entry of buffers (like proteins and bicarbonate) into the brain, the cerebrospinal fluid has a lower buffering capacity than blood, making its pH highly sensitive to $PCO_2$ fluctuations.

| Parameter | Cerebrospinal Fluid | Arterial Blood |
| :--- | :--- | :--- |
| **pH** | 7.33 | 7.40 |
| **$PCO_2$** (mm Hg) | 44 | 40 |
| **$HCO_3^-$** (mEq/L) | 22 | 24 |

#### Physiological and Clinical Significance
*   **Linear Ventilatory Response:** In a normal, awake individual, an increase in 4-7% of $CO_2$ in inspired air increases pulmonary ventilation in a linear, dose-dependent manner.
*   **Carbon Dioxide Narcosis:** If the inspired $CO_2$ exceeds 7%, extreme accumulation of $CO_2$ ([[hypercapnia]]) leads to headache, dizziness, confusion, apnea, and eventually coma (known as CO2 narcosis).
*   **Inhibiting Factors:** The chemosensitive area can be severely depressed or inhibited by:
    *   Anesthetic agents
    *   [[Cyanide Poisoning|Cyanide]] poisoning
    *   Sleep (normal physiological depression leading to slightly higher baseline $PaCO_2$)
    *   Severe hypoxia (which ultimately depresses all CNS activity)
*   **Adaptation to Chronic Hypercapnia:** In patients with chronic obstructive pulmonary disease (COPD), the kidneys chronically retain $HCO_3^-$ to compensate for respiratory acidosis. This $HCO_3^-$ eventually diffuses across the blood-brain barrier (slowly over days) and buffers the excess $H^+$ in the CSF. Consequently, the central chemoreceptors lose their sensitivity to $CO_2$, and these patients must rely primarily on their hypoxic drive mediated by peripheral chemoreceptors.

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
