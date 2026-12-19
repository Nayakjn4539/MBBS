---
status: pending
tags: []
subject: Pharmacology
topic: Antiemetic, Prokinetic And Biliary Drugs
up: 806
---

# Itopride

The provided sources do not contain any information about the drug itopride. 

However, I can provide the following overview of itopride from outside of the given sources. Please make sure to independently verify this information, as it is not drawn from your provided materials:

**Itopride** is a prokinetic and antiemetic agent primarily used to treat gastrointestinal motility disorders. 

### Mechanism of Action
Itopride exerts its prokinetic effects through a dual mechanism of action:
1. **Dopamine D2 Receptor Antagonism**: It blocks D2 receptors at the parasympathetic nerve endings, which removes the inhibitory effect of dopamine on acetylcholine release. This blockade in the chemoreceptor trigger zone (CTZ) also provides its antiemetic effects.
2. **Acetylcholinesterase (AChE) Inhibition**: It inhibits the enzyme responsible for breaking down acetylcholine, further increasing the concentration and duration of acetylcholine at the synaptic cleft. 

The synergistic increase in acetylcholine promotes gastrointestinal peristalsis, increases lower esophageal sphincter pressure, and accelerates gastric emptying.

### Pharmacokinetics
* **Metabolism**: Unlike some older prokinetics (such as cisapride or mosapride), itopride is primarily metabolized by the enzyme flavin-containing monooxygenase (FMO3) rather than the Cytochrome P450 (CYP450) system. This gives itopride a distinct clinical advantage by significantly minimizing the risk of drug-drug interactions.
* **Absorption and Excretion**: It is rapidly absorbed from the gastrointestinal tract and is predominantly excreted in the urine.

### Clinical Indications
It is commonly prescribed for:
* **Functional Dyspepsia**: To relieve symptoms such as postprandial fullness, early satiety, epigastric pain, nausea, and bloating.
* **Gastroparesis**: To accelerate delayed gastric emptying.
* **Gastroesophageal Reflux Disease (GERD)**: Often used as an adjunct to proton pump inhibitors (PPIs) to improve motility and reduce reflux.

### Adverse Effects
Itopride is generally well-tolerated. Important safety notes include:
* **No QT Prolongation**: Unlike cisapride, itopride does not affect potassium channels in the heart and has no known risk of QT interval prolongation or associated cardiac arrhythmias.
* **Neurological/Endocrine**: Because it has less penetration across the blood-brain barrier compared to metoclopramide, central nervous system side effects (like extrapyramidal symptoms) are very rare. Mild elevations in prolactin (leading to galactorrhea or gynecomastia) can rarely occur due to the D2 blockade. 
* **Gastrointestinal**: Mild abdominal pain or diarrhea.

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
