---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Peptic Ulcer
up: 766
---

# Lansoprazole

Lansoprazole is a highly effective proton pump inhibitor (PPI) widely utilized in the treatment of acid-peptic disease, including [[peptic ulcer disease]] and [[Gastro-oesophageal reflux Disease|gastroesophageal reflux disease]]. 

### Mechanism of Action (Pharmacodynamics)
* Lansoprazole is administered as an inactive prodrug.
* After oral administration, it is absorbed in the small intestine, enters the bloodstream, and diffuses into the [[parietal cells]] of the stomach.
* Within the highly acidic environment of the secretory canaliculi, it is converted into its active, charged form known as a sulphenamide.
* The active sulphenamide binds covalently with the sulfhydryl (SH) groups of the H+,K+-ATPase (the proton pump), leading to irreversible inactivation of the enzyme.
* Because it targets the final step of acid secretion, it potently inhibits both fasting and stimulated gastric acid secretion.

> [!warning] Diagram Alert
> Flowchart illustrating the absorption of Lansoprazole, its conversion to the active sulphenamide form in the acidic canaliculi of parietal cells, and its irreversible covalent binding to the H+,K+-ATPase proton pump

### Pharmacokinetics
* **Absorption:** It demonstrates higher oral bioavailability compared to [[omeprazole]]. Because food stimulates the gastric acid required for its activation but simultaneously decreases its absorption, lansoprazole should be taken orally approximately 30 minutes before a meal.
* **Duration of Action:** Despite having a short plasma half-life of roughly 1.5 hours, the suppression of gastric acid persists for up to 24 hours due to the irreversible nature of the proton pump inhibition.
* **Formulations:** It is available in enteric-coated oral formulations (to prevent premature destruction by gastric acid) and parenteral (IV) formulations for severe cases.
* **Metabolism & Excretion:** The drug is extensively metabolized in the liver, and its metabolites are excreted in the urine. Clearance is substantially reduced in severe hepatic disease, mandating a dose reduction in these patients.

### Clinical Indications and Dosage
Lansoprazole is the drug of choice for various hypersecretory and acid-related conditions.

| Clinical Indication | Standard Dosage | Clinical Notes |
| :--- | :--- | :--- |
| **Peptic Ulcer Disease** | 30 mg once daily | Requires 4 weeks of therapy for [[duodenal ulcers]] and 6-8 weeks for gastric ulcers. |
| **Gastroesophageal Reflux Disease (GERD)** | 30 mg once daily | Highly effective for healing erosive esophagitis and providing rapid symptom relief. |
| **Helicobacter pylori infection** | 30 mg twice daily | Used in combination regimens (e.g., with [[amoxicillin]] 1g BD + [[clarithromycin]] 500 mg BD or [[tinidazole]] 500 mg BD) for 10-14 days to eradicate the bacteria. |
| **[[Zollinger-Ellison syndrome]]** | 60 mg once daily | High-dose oral PPI therapy is required; doses can be titrated upward depending on patient response to control hyperchlorhydria. |
| **NSAID-induced gastric ulcers** | 30 mg once daily | Approved for the treatment and prophylaxis of ulcer recurrence in patients who must continue NSAID therapy. |

### Adverse Effects
Lansoprazole is generally very safe and well-tolerated, with a low incidence of adverse effects.
* **Common Side Effects (3-5%):** Include nausea, loose stools, [[Epidemiology & control of acute diarrheal disease\|diarrhea]], headache, [[Chronic abdominal pain|abdominal pain]], and dizziness.
* **Infrequent Side Effects:** Skin rashes (1.5% incidence), leucopenia, and hepatic dysfunction.

### Special Populations
* **Pregnancy:** It is considered one of the safest [[proton pump inhibitors]] to prescribe during pregnancy for women suffering from intractable acid reflux or complicated reflux disease.
* **Hepatic Impairment:** Requires careful dose adjustment due to significantly decreased drug clearance in patients with severe [[Chronic Liver Disease|liver disease]].

### Mnemonic for Lansoprazole Indications
To easily remember the key uses of **LANSOPRAZOLE**, remember the acronym **H-PANG**:
* **H** - [[Helicobacter pylori]] eradication.
* **P** - Peptic ulcer disease.
* **A** - Acid reflux (Gastroesophageal reflux disease).
* **N** - NSAID-induced gastric ulcers (treatment and prevention).
* **G** - Gastrinoma (Zollinger-Ellison syndrome).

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
