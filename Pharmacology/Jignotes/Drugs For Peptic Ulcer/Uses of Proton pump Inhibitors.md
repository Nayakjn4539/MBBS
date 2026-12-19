---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Peptic Ulcer
up: 771
---

# Uses of Proton pump Inhibitors

### Uses of [[Proton Pump Inhibitors]] (PPIs)

Proton pump inhibitors (PPIs) are the most powerful acid suppressive agents available in clinical practice. Important examples include [[omeprazole]], [[esomeprazole]], [[lansoprazole]], [[pantoprazole]], [[rabeprazole]], and [[dexlansoprazole]].

> [!warning] Diagram Alert
> Flowchart demonstrating the sites and mechanism of action of Proton Pump Inhibitors on the H+/K+-ATPase pump in the gastric parietal cell

**Mnemonic to remember uses of PPIs: "HANG PSZ"**
*   **H** - Helicobacter pylori eradication
*   **A** - [[Aspiration pneumonia]] (Prophylaxis)
*   **N** - NSAID-induced ulcers
*   **G** - [[Gastro-oesophageal reflux Disease|Gastroesophageal reflux disease]] (GERD)
*   **P** - [[Peptic ulcer disease]] & Bleeding peptic ulcer
*   **S** - Stress ulcers
*   **Z** - [[Zollinger-Ellison syndrome]]

#### 1. Peptic Ulcer Disease (PUD)
*   **Healing:** PPIs are superior to [[H2 receptor antagonists]] as they have a rapid onset of action, inhibit all phases of gastric acid secretion, and cause faster ulcer healing. 
*   **Duration of therapy:** [[Duodenal ulcers]] typically require 4 weeks of therapy, while gastric ulcers require 6 to 8 weeks for complete healing.
*   **Maintenance:** Lower doses (e.g., omeprazole 20 mg daily) are utilized as maintenance therapy to prevent ulcer relapse.

#### 2. Bleeding Peptic Ulcer
*   **Mechanism:** Gastric acid enhances clot dissolution and promotes bleeding. Maximal acid suppression using intravenous PPIs elevates gastric pH, which facilitates clot formation and prevents rebleeding.
*   **Regimen:** High-dose intravenous PPI therapy (such as pantoprazole or esomeprazole 80 mg bolus followed by 8 mg/hr continuous intravenous infusion for 3 days) is the preferred treatment after therapeutic [[Pharyngeal Pouch and Zenker's Diverticulum#Endoscopy|endoscopy]].

#### 3. Gastroesophageal Reflux Disease (GERD)
*   PPIs are the drugs of choice for the treatment of gastroesophageal reflux disease, especially for severe and frequent heartburn or erosive esophagitis that is complicated or unresponsive to H2 blockers.
*   Higher doses or twice-daily dosing are generally required compared to the standard doses used for peptic ulcer treatment.

#### 4. Helicobacter pylori Infection
*   PPIs are an integral component of combination therapy designed to eradicate [[Helicobacter pylori]].
*   Eradication is essential to promote rapid ulcer healing, prevent relapse, and reduce the risk of [[gastric adenocarcinoma]] and gastric B-cell lymphoma.
*   They are utilized in a 1-to-2 week regimen of triple therapy or quadruple therapy alongside antimicrobial agents (e.g., [[amoxicillin]], [[clarithromycin]], [[metronidazole]]) and bismuth compounds.

#### 5. NSAID-Induced Ulcers
*   PPIs are the preferred choice for both the treatment and the prevention of recurrence of NSAID-associated gastric ulcers and duodenal ulcers.
*   They effectively facilitate ulcer healing and decrease complications (like perforation and hemorrhage) even in patients who must continue their NSAID therapy.

#### 6. Zollinger-Ellison Syndrome & Hypersecretory States
*   PPIs are the mainstay of treatment for pathological hypersecretory conditions, most notably Zollinger-Ellison syndrome, which is caused by a gastrinoma (a gastrin-secreting tumor).
*   **Dosage:** High oral doses (e.g., 60-120 mg/day given in divided doses) are usually needed to adequately suppress gastric acid to normal limits and achieve complete symptomatic relief.

#### 7. Stress Ulcers & Erosive Gastritis
*   Acutely stressful events (e.g., severe burns, trauma, hepatic coma, [[Acute renal failure|renal failure]]) often precipitate gastric erosions and bleeding due to mucosal ischemia and acid damage.
*   Intravenous PPIs or those given via a nasogastric tube are highly effective as prophylactic therapy and for the management of acute stress ulcers in the intensive care unit.

#### 8. Aspiration Pneumonia Prophylaxis
*   Preoperative administration of PPIs serves as an effective alternative to H2 receptor antagonists for preventing the aspiration of acidic gastric contents during prolonged anesthesia and surgery.

#### 9. Non-Ulcer Dyspepsia
*   PPIs are widely used to provide relief in functional or non-ulcer dyspepsia, particularly benefiting patients presenting with epigastric pain and heartburn.

### Summary Table of Common PPIs and Selected Daily Dosages

| **Drug Name** | **Standard Daily Dose (PUD)** | **Routes of Administration** |
| :--- | :--- | :--- |
| **Omeprazole** | 20 mg once daily | Oral |
| **Esomeprazole** | 40 mg once daily | Oral, Intravenous |
| **Lansoprazole** | 30 mg once daily | Oral, Intravenous |
| **Pantoprazole** | 40 mg once daily | Oral, Intravenous |
| **Rabeprazole** | 20 mg once daily | Oral, Intravenous |
| **Dexlansoprazole** | 30 - 60 mg once daily | Oral |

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
