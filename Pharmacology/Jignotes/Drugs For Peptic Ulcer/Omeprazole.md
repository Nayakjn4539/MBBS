---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Peptic Ulcer
up: 763
---

# Omeprazole

Omeprazole is a potent proton pump inhibitor (PPI) and the prototype drug of its class. It is the most powerful inhibitor of gastric acid secretion available and is extensively used in the management of various acid-peptic diseases.

#### Mechanism of Action
Omeprazole is formulated as an inactive prodrug. Because it degrades rapidly at low pH, it is administered orally as enteric-coated granules or capsules.
1. **Absorption and Distribution:** Following oral administration, the drug is absorbed in the small intestine and enters the systemic blood circulation.
2. **Cellular Uptake:** It diffuses into the [[parietal cells]] of the stomach.
3. **Activation:** It concentrates in the highly acidic canaliculi of the parietal cells, where it is converted into its active, charged form known as sulphenamide.
4. **Irreversible Inhibition:** Sulphenamide binds covalently to the sulfhydryl group (SH group) of the H+,K+-ATPase enzyme (the proton pump) on the luminal surface of the gastric mucosa. 
5. **Secretory Arrest:** This irreversible interaction completely inactivates the proton pump, resulting in an 80% to 98% suppression of both basal and stimulated gastric acid secretion. 

*Note: Because it requires active acid secretion for its activation in the canaliculi, omeprazole should be administered 15 to 30 minutes before meals, as food stimulates acid secretion.*

> [!warning] Diagram Alert
> mechanism of action of omeprazole detailing absorption into parietal cells and irreversible binding of sulphenamide to the proton pump

#### Pharmacokinetics
| Pharmacokinetic Parameter | Description |
| :--- | :--- |
| **Formulation** | Administered as enteric-coated granules or with [[sodium bicarbonate]] to prevent degradation by gastric acid. |
| **Half-life** | Short plasma half-life of approximately 1 hour. |
| **Duration of Action** | Extremely long duration of action (2 to 3 days) despite short half-life, due to the irreversible covalent binding to the proton pump and accumulation in the canaliculi. |
| **Metabolism** | Extensively metabolized in the liver by the cytochrome P450 system, primarily by CYP2C19 and CYP3A4. |
| **Steady State** | Antisecretory effects increase with daily dosage, reaching a plateau after 3 to 5 days of therapy. |

#### Therapeutic Uses
Omeprazole is highly efficacious in conditions requiring profound reduction of gastric acidity.

*   **[[Peptic Ulcer Disease]] (PUD):** It promotes faster healing and more rapid symptom relief of [[duodenal ulcers]] and gastric ulcers compared to H2-receptor antagonists.
*   **[[Gastro-oesophageal reflux Disease|Gastroesophageal Reflux Disease]] (GERD):** Drug of choice for symptom relief, healing of erosive esophagitis, and prevention of complications like [[Barrett's esophagus]].
*   **Helicobacter pylori Infection:** Used as a core component of triple or quadruple therapy regimens for eradication, which promotes rapid ulcer healing and prevents relapse.
*   **NSAID-induced Ulcers:** Drug of choice for the healing and prevention of gastric ulcers and duodenal ulcers associated with continued use of NSAIDs.
*   **[[Zollinger-Ellison Syndrome]]:** High-dose therapy effectively controls the profound gastric hypersecretion associated with gastrinoma tumors.
*   **Stress Ulcer Prophylaxis & [[Aspiration Pneumonia]]:** Used in critically ill patients and given preoperatively to reduce the risk of aspiration of acidic contents.

**Mnemonic for Therapeutic Uses: P-A-G-E-S**
*   **P**eptic Ulcer Disease
*   **A**spiration Pneumonia Prophylaxis
*   **G**ERD
*   **E**radication of H. pylori
*   **S**tress Ulcers & **S**ecretory conditions (Zollinger-Ellison)

#### Triple Therapy Regimen for H. pylori Eradication
| Drug Name | Standard Dose |
| :--- | :--- |
| **Omeprazole** | 20 mg twice daily |
| **[[Amoxicillin]]** | 1000 mg (1 g) twice daily (or 750 mg depending on regimen) |
| **[[Clarithromycin]]** | 500 mg twice daily |

*(Treatment is typically prescribed for 10 to 14 days.)*

#### Adverse Effects
Omeprazole is generally very well tolerated, with minimal adverse effects occurring in standard short-term use. However, long-term acid suppression carries specific risks.

**Short-Term Effects:**
*   Nausea, [[Epidemiology & control of acute diarrheal disease|diarrhea]], or loose stools.
*   Headache and dizziness.
*   Abdominal pain, muscle pain, and joint pain.

**Long-Term/Severe Risks:**
*   **[[Osteoporosis]] and Fractures:** Increased incidence of osteoporosis-related fractures of the hip, wrist, or spine with prolonged, high-dose use.
*   **[[Vitamin B12 Deficiency]] (Cyanocobalamin deficiency):** Chronic acid suppression impairs the cleavage of [[Vitamin B12]] from dietary proteins.
*   **Infections:** Diminished gastric acid barrier increases susceptibility to respiratory infections and enteric infections, including [[Clostridium difficile]] and staphylococcal enterocolitis.
*   **[[Glomerulonephritis#Interstitial Nephritis|Interstitial Nephritis]]:** A rare but documented risk.

#### Drug Interactions
*   **Enzyme Inhibition:** Omeprazole strongly inhibits the hepatic microsomal enzyme CYP2C19. 
*   **[[Clopidogrel]]:** By inhibiting CYP2C19, omeprazole can prevent the conversion of the antiplatelet agent clopidogrel into its active metabolite, potentially leading to drug failure.
*   **Reduced Clearance of Other Drugs:** It can decrease the metabolism of drugs like [[Warfarin Sodium|warfarin]], [[phenytoin]], and [[Anticonvulsants#Diazepam|diazepam]], increasing their plasma concentration and risk of toxicity.
*   **Altered Absorption:** The reduction in gastric acidity can decrease the absorption of drugs that require an acidic environment, such as [[ketoconazole]] and [[itraconazole]].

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
