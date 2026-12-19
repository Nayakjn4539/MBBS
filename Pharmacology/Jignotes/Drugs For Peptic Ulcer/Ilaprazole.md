---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Peptic Ulcer
up: 769
---

# Ilaprazole

Ilaprazole is a highly effective medication belonging to the class of Proton-Pump Inhibitors (PPIs), which are considered the most powerful inhibitors of gastric acid secretion. It is utilized in the pharmacological management of [[peptic ulcer disease]] and other hypersecretory conditions.

#### Pharmacodynamics and Mechanism of Action
Because it belongs to the PPIs, the mechanism of action of ilaprazole involves the targeted disruption of the final step in the production of gastric acid:
1. **Prodrug Absorption:** Ilaprazole is administered as an inactive prodrug. It is absorbed in the small intestine and enters the systemic circulation. 
2. **Cellular Diffusion:** From the [[blood]], the drug diffuses into the [[parietal cells]] of the stomach.
3. **Activation in Acidic Medium:** The drug concentrates in the highly acidic canaliculi of the parietal cells, where it undergoes a chemical conversion into its active, charged form known as sulphenamide.
4. **Irreversible Blockade:** The active sulphenamide forms a covalent bond with the sulfhydryl (SH) group of the proton pump (H+, K+-ATPase enzyme). This irreversible inactivation effectively suppresses both basal (fasting) and stimulated acid secretion. 

> [!warning] Diagram Alert
> Pathway showing the absorption of PPI prodrugs, their accumulation in the parietal cell canaliculi, conversion to sulphenamide, and covalent binding to the H+, K+-ATPase pump

#### Clinical Pharmacology and Potency
* **Enhanced Potency:** The defining pharmacological characteristic of ilaprazole is that it is significantly more potent than [[omeprazole]], which is the prototype drug of the PPIs class. 
* **Duration of Action:** While the plasma half-life of PPIs is generally short, the acid suppression lasts for up to 24 hours due to the irreversible nature of the proton pump inhibition.

#### Administration Guidelines
* **Timing of Dose:** Ilaprazole (like all PPIs) should be administered orally approximately 30 minutes before a meal.
* **Rationale:** Food intake stimulates the secretion of acid into the canaliculi, which is an absolute requirement for the activation of the prodrug. However, the presence of food in the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]] decreases the systemic absorption of the drug, necessitating the strict 30-minute pre-meal window. 

#### Therapeutic Indications
As a potent member of the PPIs, ilaprazole is indicated in the management of conditions requiring profound acid suppression:
* **Peptic Ulcer Disease**: For the rapid healing of both gastric ulcers and [[duodenal ulcers]].
* **[[Gastro-oesophageal reflux Disease|Gastroesophageal Reflux Disease]] (GERD)**: To alleviate symptoms and heal erosive esophagitis.
* **[[Helicobacter pylori]] Eradication**: Used as a core component of combination regimens (alongside antibiotics like [[amoxicillin]], [[clarithromycin]], or [[metronidazole]]) to eradicate the bacteria and prevent ulcer relapse.

#### Mnemonic
To remember the key distinction of this specific drug within its class:
**I**laprazole is the **I**mproved **O**meprazole (**I**ncreased potency).

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
