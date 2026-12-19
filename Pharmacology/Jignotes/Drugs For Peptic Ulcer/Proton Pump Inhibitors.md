---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Peptic Ulcer
up: 762
---

# Proton Pump Inhibitors

### Proton Pump Inhibitors (PPIs)

**Overview and Examples**
Proton Pump Inhibitors are the most potent and effective agents available for the suppression of gastric acid secretion. 

Important drugs in this class include:
* [[Omeprazole]]
* [[Esomeprazole]]
* [[Lansoprazole]]
* [[Pantoprazole]]
* [[Rabeprazole]]
* [[Dexlansoprazole]]

*Mnemonic to remember the common PPIs: "POLER" (Pantoprazole, Omeprazole, Lansoprazole, Esomeprazole, Rabeprazole).*

**Mechanism of Action**
* **Prodrug Nature:** PPIs are administered as inactive prodrugs. They are weak bases that are absorbed in the small intestine, enter the systemic circulation, and then readily diffuse into the [[parietal cells]] of the stomach.
* **Activation:** Inside the highly acidic environment of the parietal cell canaliculi (pH < 2), the drug becomes protonated and gets converted into its active, charged form—a sulfenamide derivative.
* **Irreversible Inhibition:** The active sulfenamide binds covalently to the sulfhydryl (SH) group of the proton pump (H+, K+-ATPase) located on the luminal surface of the parietal cell. This irreversibly inactivates the enzyme.
* **Complete Suppression:** Because they act at the final common pathway of acid secretion, they are the most powerful inhibitors of both basal and stimulated (by histamine, gastrin, acetylcholine) gastric acid secretion.

> [!warning] Diagram Alert
> Flowchart illustrating the absorption, systemic circulation, accumulation in the acidic canaliculi of the parietal cell, activation to sulfenamide, and the final irreversible blockade of the H+, K+-ATPase pump

**Pharmacokinetics**
* **Formulation:** PPIs are rapidly degraded by gastric acid. To prevent premature destruction in the stomach, they are formulated as enteric-coated granules or mixed with [[sodium bicarbonate]].
* **Administration Timing:** They should be administered orally about 30 minutes before meals. Food stimulates acid secretion (which is necessary to activate the accumulated PPI in the canaliculi) but physically decreases the absorption of the drug from the gut.
* **Half-life vs. Duration of Action:** Despite a very short plasma half-life (~1 to 2 hours), the duration of acid suppression lasts for 24 to 48 hours. This is due to the irreversible nature of the proton pump inhibition.
* **Steady State Kinetics:** Because a single dose only inhibits the actively secreting pumps present at that moment, it takes about 3 to 4 days of daily administration to achieve maximum acid suppression (80–98%). Once the drug is stopped, acid secretion resumes gradually over 3 to 4 days as new H+, K+-ATPase enzymes are synthesized.
* **Metabolism & Excretion:** PPIs are highly plasma protein bound and are extensively metabolized in the liver by the cytochrome P450 system (primarily CYP2C19 and CYP3A4). Metabolites are excreted mainly in the urine. Dose reduction is generally recommended for Esomeprazole and Lansoprazole in patients with severe hepatic disease.

**Therapeutic Uses**
* **[[Peptic Ulcer Disease]] (PUD):** PPIs are superior to [[H2 receptor antagonists]] in providing rapid pain relief and faster ulcer healing. Standard therapy typically requires 4 weeks for duodenal ulcers and 6 to 8 weeks for gastric ulcers.
* **[[Gastro-oesophageal reflux Disease|Gastroesophageal Reflux Disease]] (GERD):** Drugs of choice for both symptom relief and healing of erosive esophagitis.
* **Bleeding Peptic Ulcers:** High-dose IV PPI therapy (e.g., Pantoprazole, Esomeprazole) is indicated. Acid enhances clot dissolution; therefore, profound acid suppression facilitates clot formation and prevents rebleeding following therapeutic endoscopy.
* **H. pylori Eradication:** A cornerstone component of triple or quadruple therapy regimens, combined with antibiotics (e.g., [[Amoxicillin]], [[Clarithromycin]], [[Metronidazole]]) to heal the ulcer and prevent recurrence.
* **NSAID-Induced Ulcers:** Drugs of choice for the healing and prophylaxis of gastric and duodenal ulcers in patients who must continue NSAID therapy.
* **[[Zollinger-Ellison Syndrome]]:** A pathological hypersecretory state caused by a gastrinoma. High-dose oral PPIs (e.g., 60–120 mg/day) are the drugs of choice to control symptoms and heal ulcers.
* **Stress Ulcers Prophylaxis:** IV formulations are highly effective in preventing gastric erosions and hemorrhage in critically ill intensive care patients.
* **Prophylaxis of [[Aspiration Pneumonia]]:** Administered preoperatively to reduce the acidity of gastric contents in patients undergoing prolonged anesthesia.

**Adverse Effects**
While PPIs are exceptionally safe for short-term use, chronic continuous administration has raised several safety concerns.

| Category | Adverse Effects |
| :--- | :--- |
| **Common / Short-Term** | Nausea, loose stools/diarrhea, abdominal pain, headache, dizziness, muscle and joint pain. Rarely, skin rashes and hepatic dysfunction. |
| **Nutritional Deficiencies (Long-Term)** | Prolonged acid suppression can impair the absorption of crucial nutrients, leading to [[Vitamin B12 deficiency]] (cyanocobalamin), Iron deficiency, [[Hypomagnesemia]], and [[Hypocalcemia]]. |
| **Infectious Complications (Long-Term)** | Loss of the gastric acid barrier increases susceptibility to enteric infections like [[Clostridium difficile]] ([[pseudomembranous colitis]]) and community-acquired [[pneumonia]]. |
| **Skeletal Complications (Long-Term)** | Associated with an increased incidence of [[osteoporosis]]-related fractures (hip, wrist, and spine). |
| **Renal Complications (Long-Term)** | Increased risk of acute [[Glomerulonephritis#Interstitial Nephritis\|interstitial nephritis]] and progression to chronic kidney disease. |

**Drug Interactions** #pgpharm 
* **Interaction with Antacids and H2 blockers:** Because PPIs require an acidic environment in the parietal cell canaliculi to be converted into their active form, administering them with drugs that profoundly elevate gastric pH can paradoxically reduce their efficacy.
* **CYP Enzyme Inhibition:** Omeprazole is a notable inhibitor of CYP2C19. This can inhibit the hepatic conversion of [[Clopidogrel]] (a prodrug) into its active antiplatelet metabolite, potentially increasing the risk of adverse cardiovascular events.
* **pH-Dependent Absorption:** By raising the intragastric pH, PPIs significantly decrease the absorption of certain drugs that require an acidic environment to dissolve, such as [[Ketoconazole]] and [[Itraconazole]].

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
