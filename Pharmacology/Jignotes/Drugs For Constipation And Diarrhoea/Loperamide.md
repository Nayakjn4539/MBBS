---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Constipation And Diarrhoea
up: 872
---

# Loperamide

### Classification and Overview
Loperamide is a synthetic, peripherally acting mu-opioid receptor agonist structurally related to haloperidol and resembling meperidine. It is a highly effective antidiarrheal agent that affords symptomatic relief by decreasing bowel motility without producing the central opioid effects typically associated with drugs like [[morphine]]. 

### Mechanism of Action
Loperamide exerts its antidiarrheal effects primarily through its action on the [[enteric nervous system]]:
*   **Motility Inhibition:** It binds to mu-opioid receptors located on the myenteric plexus of the intestinal wall. This inhibits the release of [[acetylcholine]] and [[prostaglandins]], which reduces propulsive [[peristalsis]] and increases the basal tone of the circular muscle of the small intestine and large intestine.
*   **Increased Transit Time:** By slowing intestinal transit, it allows more time for the absorption of water and [[Normal maintenance fluid and electrolyte requirements|electrolytes]], increasing the viscosity of bowel contents.
*   **Sphincter Control:** It augments the tone of the anal sphincter, reducing reflex relaxation and improving fecal continence. 
*   **Secretion Reduction:** It inhibits [[intestinal secretion]] by acting on secretomotor neurons.

> [!warning] Diagram Alert
> mechanism of action of loperamide on the enteric nervous system and its efflux by P-glycoprotein at the blood-brain barrier

### Pharmacokinetics & The Blood-Brain Barrier
A defining feature of loperamide is its lack of central effects under normal therapeutic conditions, making it safe for over-the-counter use.
*   **P-glycoprotein Efflux:** Loperamide is a major substrate for the P-glycoprotein (P-gp) efflux pump (also known as MDR1 or ABCB1). Even though it can enter the [[central nervous system]] (CNS), the [[Mechanisms maintining Fluidity of Blood\|endothelial cells]] of the Blood-Brain Barrier immediately pump the drug back into the systemic circulation.
*   **Abuse Liability:** It has very low aqueous solubility, discouraging parenteral abuse. Furthermore, large oral doses do not elicit the euphoria typical of classical opioids.

### Clinical Indications
*   **Acute Non-Specific Diarrhea:** Used for symptomatic relief.
*   **Traveler's diarrhea:** Used for both prophylaxis and treatment.
*   **[[Irritable Bowel Syndrome]] (IBS):** Specifically for diarrhea-predominant IBS.
*   **Chemotherapy-Induced Diarrhea:** Effective for managing severe diarrhea caused by antineoplastic agents like [[irinotecan]].
*   **[[Colostomy]] Management:** Used to improve the consistency of stools in patients with a colostomy.

### Adverse Effects and Contraindications

| Category | Details |
| :--- | :--- |
| **Common Adverse Effects** | Abdominal cramps, nausea, flatulence, and [[constipation]]. |
| **Severe Toxicity (Overdose)** | Can lead to [[paralytic ileus]] and CNS depression (especially in young children). <br><br>**FDA Black Box Warning:** Excessive doses can cause life-threatening cardiac events, including torsades de pointes, ventricular dysrhythmia, [[cardiac arrest]], and death. |
| **Contraindications** | 1. **[[Inflammatory Bowel Disease]] (IBD):** Avoid in active cases involving the colon (e.g., [[ulcerative colitis]]) due to the high risk of precipitating toxic megacolon.<br>2. **Infectious [[Acute Diarrhoeal Diseases\|Dysentery]]:** Contraindicated if diarrhea is accompanied by high fever or blood in the stool.<br>3. **Children:** Strongly discouraged or contraindicated in young children (especially under 2-4 years) due to heightened risk of CNS depression and paralytic ileus. |

### Important Drug Interactions
*   **P-glycoprotein Inhibitors:** Co-administration with drugs that inhibit P-gp (e.g., verapamil, Pharmacology/Jignotes/Cvs-Antiarrythmic Drugs/Quinidine, [[cyclosporine]], [[clarithromycin]], [[ketoconazole]]) drastically increases the bioavailability of loperamide and allows it to cross the blood-brain barrier. This can result in dangerous central opioid agonism (e.g., severe respiratory depression) and fatal cardiovascular toxicity.

### Mnemonic for Loperamide
**LOPER**
*   **L** - **L**ow blood-brain barrier penetration (effluxed by P-gp)
*   **O** - **O**pioid agonist (acts on mu-opioid receptors)
*   **P** - **P**eristalsis reduced (increases intestinal transit time)
*   **E** - **E**xtra high doses cause CNS depression and cardiac arrhythmias 
*   **R** - **R**isk of toxic megacolon (Avoid in IBD)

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
