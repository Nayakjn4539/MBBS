---
status: pending
tags: []
subject: Biochemistry
topic: Heme And Hemoglobin Metabolism
up: 579
---
# Cyanide Poisoning

### Pathophysiology of Cyanide Toxicity

Cyanide poisoning is a highly lethal, rapid-onset medical emergency characterized by the severe disruption of cellular respiration. Cyanide acts as a potent metabolic poison by directly interfering with the [[electron transport chain]] (ETC) within the [[mitochondria]].

*   **Target Enzyme:** Cyanide binds with extremely high affinity to the ferric iron (**Fe3+**) within cytochrome c oxidase (Complex IV of the ETC).
*   **Mechanism of Action:** By binding to the heme *a3* component of cytochrome oxidase, cyanide prevents molecular oxygen from combining with the enzyme. 
*   **Metabolic Consequence:** This completely halts [[Oxidative Phosphorylation\|oxidative phosphorylation]] and ATP production. The cells are rapidly forced into anaerobic metabolism, leading to impaired oxygen utilization, tissue anoxia, and a profound buildup of lactic acid, manifesting as severe [[Metabolic Acidosis|lactic acidosis]] and a high anion gap metabolic acidosis.

> [!warning] Diagram Alert
> Flowchart demonstrating the mechanism of cyanide toxicity on the electron transport chain and the biochemical rescue using nitrites and thiosulfate

### Etiology and Risk Factors

Exposure to cyanide can occur through various occupational, environmental, or iatrogenic routes:
*   **Inhalation:** Smoke inhalation from residential or industrial fires (combustion of plastics/polyurethanes).
*   **Occupational Exposure:** Metal trades, mining, electroplating, jewelry manufacturing, and X-ray film recovery.
*   **Dietary Ingestion:** Ingestion of amygdalin, a cyanogenic glycoside found in the kernels of certain fruits (apricots, bitter almonds, peaches) and cassava. 
*   **Iatrogenic:** Prolonged intravenous infusion of sodium nitroprusside, a vasodilator used for hypertensive emergencies. The metabolism of nitroprusside releases cyanide molecules.
*   **Intentional:** Used as a suicidal or homicidal agent (e.g., potassium cyanide or [[hydrocyanic acid]]).

### Clinical Presentation

The clinical features of cyanide poisoning reflect acute [[hypoxia]] in the most oxygen-dependent organs (the brain and heart):
1.  **Neurological:** Headache, agitation, confusion, delirium, seizures, and rapid progression to coma.
2.  **Cardiopulmonary:** Initial tachypnea and tachycardia followed by respiratory depression, severe dyspnea, and cardiac arrest.
3.  **Gastrointestinal:** Nausea, vomiting, and a burning sensation in the mouth and throat.
4.  **Classic Signs:** A distinct **sweet bitter almond smell** on the breath. The patient's lips and skin may appear unusually red or pink (cherry-red skin) because venous blood remains highly oxygenated (tissues cannot extract the oxygen). 

### Biochemical Basis of Treatment

The treatment of cyanide toxicity is a classic example of biochemical rescue. The primary goal is to create a molecular "decoy" that competes with cytochrome oxidase for the cyanide ion, followed by the enzymatic conversion of cyanide into a safely excretable compound.

| Treatment Agent | Biochemical Mechanism of Action | Ultimate Result |
| :--- | :--- | :--- |
| **Amyl nitrite / Sodium nitrite** | Oxidizes the ferrous (**Fe2+**) iron in normal [[hemoglobin]] to ferric (**Fe3+**) iron, generating methemoglobin. | Cyanide rapidly detaches from cytochrome oxidase to bind with methemoglobin, forming non-toxic cyanmethemoglobin. This restores the electron transport chain. |
| **Sodium thiosulfate** | Acts as a sulfur donor. The hepatic enzyme rhodanese (thiosulfate-sulfur transferase) catalyzes the transfer of sulfur to cyanide. | Converts highly toxic cyanide into benign, water-soluble thiocyanate (-SCN), which is safely excreted in the urine. |
| **Hydroxocobalamin** | Directly binds to the free intracellular cyanide ion. | Forms cyanocobalamin (Vitamin B12), a harmless compound that is subsequently excreted in the urine. |
| **[[Sodium bicarbonate]]** | Acts as an systemic buffer. | Corrects the severe lactic acidosis associated with anaerobic metabolism. |
| **100% Oxygen** | Administered under high pressure (hyperbaric oxygen). | Competes at the cellular level and helps displace carbon monoxide (if concomitant smoke inhalation occurred). |

### Exam-Ready Mnemonics

*To remember the biochemical treatment sequence for Cyanide Poisoning:*
**"N-T-C: No Toxic Cyanide"**
*   **N** = **N**itrites (Induce methemoglobin to bind cyanide)
*   **T** = **T**hiosulfate (Given via rhodanese to form thiocyanate)
*   **C** = **C**obalamin (Hydroxocobalamin binds cyanide directly)

*To remember the oxidation states:*
*   Cyanide attacks the **"ric"** (Fe3+ in cytochrome oxidase).
*   Therefore, we must make more **"ric"** (Fe3+ in methemoglobin) to bait it away from the tissues!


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
