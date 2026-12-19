---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Peptic Ulcer
up: 765
---

# Esomeprazole

Esomeprazole is a highly potent anti-secretory agent belonging to the class of proton-pump inhibitors (PPIs). It is the S-isomer of [[omeprazole]] and is widely used in the management of acid-peptic disorders. 

### Mechanism of Action
Like all proton-pump inhibitors, esomeprazole acts on the final step of gastric acid secretion. 
*   **Prodrug State:** It is administered as an inactive prodrug.
*   **Absorption & Distribution:** It is absorbed in the small intestine, enters the bloodstream, and diffuses into the [[parietal cells]] of the stomach.
*   **Activation:** The drug concentrates in the highly acidic canaliculi of the parietal cells, where the acidic pH converts it into its active, charged form known as sulphenamide (or sulfenamide).
*   **Target Binding:** The active sulphenamide binds covalently to the sulfhydryl (SH) group of the proton pump (H+, K+-ATPase enzyme) located on the luminal surface of the cell.
*   **Effect:** This covalent binding causes irreversible inactivation of the proton pump, profoundly suppressing both basal and stimulated gastric acid secretion (by 80% to 98%). 

> [!warning] Diagram Alert
> Flowchart demonstrating the systemic absorption of esomeprazole, its concentration in the acidic canaliculi of parietal cells, conversion to sulphenamide, and covalent binding to the H+, K+-ATPase pump

### Pharmacokinetics
*   **Bioavailability:** Esomeprazole possesses a higher oral bioavailability than omeprazole, ranging from 81% to 98% (average 89%).
*   **Food Interactions:** Food decreases the absorption of PPIs. Therefore, it should be administered orally about 30 minutes before meals.
*   **Formulations:** It is available in enteric-coated preparations or combined with [[sodium bicarbonate]] to prevent premature degradation by gastric acid in the stomach. Intravenous (i.v.) formulations are also available.
*   **Plasma Binding & Metabolism:** It is highly bound to [[plasma proteins]] (95-97%). It is extensively metabolized in the liver primarily by CYP2C19 and CYP3A4 isoenzymes.
*   **Hepatic Impairment:** Clearance is substantially reduced in patients with severe hepatic disease; therefore, dose reduction is recommended in these patients.
*   **Duration of Action:** Despite a short plasma half-life (1-1.5 hours), the acid suppression lasts up to 24 hours due to the irreversible nature of the proton pump inhibition. 

### Therapeutic Uses and Dosages

| Indication | Dosage Regimen |
| :--- | :--- |
| **[[Peptic ulcer disease]]** | 20-40 mg orally once or twice a day for 4 to 8 weeks. |
| **[[Gastro-oesophageal reflux Disease\|Gastroesophageal reflux disease]]** (**GERD**) | 20-40 mg orally per day. It is the drug of choice for erosive esophagitis. |
| **Acute bleeding peptic ulcer** | 80 mg i.v. bolus over 30 minutes, followed by 8 mg/hr continuous i.v. infusion for 72 hours, then 40 mg orally. |
| **Eradication of *[[Helicobacter pylori]]*** | 40 mg daily (or 20 mg twice a day) as part of triple therapy (with [[amoxicillin]] and [[clarithromycin]]) for 10-14 days. |
| **NSAID-associated gastric ulcers** | Used for both healing and prevention of recurrence in patients who must continue NSAID therapy. |
| **[[Zollinger-Ellison syndrome]]** | High doses are used to manage this pathological hypersecretory condition. |

### Adverse Effects
Esomeprazole is generally very well tolerated. Minor, common side effects include nausea, headache, [[Epidemiology & control of acute diarrheal disease\|diarrhea]], [[Chronic abdominal pain|abdominal pain]], and dizziness. However, long-term continuous use presents specific risks. 

**Mnemonic to remember long-term adverse effects of PPIs: "PPIS"**
*   **P** - **[[Pneumonia]]** (reduced gastric acidity allows pathogen overgrowth).
*   **P** - **Pseudomembranous enterocolitis** (increased risk of *[[Clostridium difficile]]* infection).
*   **I** - **[[Glomerulonephritis#Interstitial Nephritis|Interstitial nephritis]]** / **I**ron, [[Calcium]], and **Cyanocobalamin deficiency** ([[vitamin B12 deficiency]]).
*   **S** - **Skeletal fractures** (increased incidence of [[osteoporosis]]-related fractures of the hip, wrist, or spine).

### Drug Interactions
*   **Loss of Efficacy with Acid Reducers:** Esomeprazole requires an acidic environment in the canaliculi for activation. Co-administration with antacids or [[H2 receptor antagonists]] reduces its efficacy.
*   **Enzyme Inhibition:** Like omeprazole, it inhibits hepatic microsomal enzymes (especially CYP2C19), which can decrease the clearance and increase the toxicity of other drugs metabolized by this pathway.
*   **[[Clopidogrel]] Interaction:** There is a potential (though clinically controversial) interaction where esomeprazole may inhibit the bioactivation of clopidogrel, reducing its antiplatelet efficacy.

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
