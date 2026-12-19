---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Constipation And Diarrhoea
up: 855
---

# PEG solution

### **Classification and Overview**
Polyethylene glycol (PEG) is a biologically inert, non-absorbable polymer that is primarily classified and utilized as an **osmotic laxative**. In clinical practice, it is most frequently administered as an iso-osmotic PEG solution (often formulated with added [[Normal maintenance fluid and electrolyte requirements|electrolytes]]) to prevent fluid and electrolyte shifts during bowel evacuation.

### **Mechanism of Action**
*   **Osmotic Fluid Retention:** PEG acts locally within the gastrointestinal tract by exerting strong osmotic pressure. It retains and sequesters fluid within the intestinal lumen, which softens the stool, increases stool volume, and stretches the bowel wall to stimulate peristalsis.
*   **Biologically Inert:** Because the polymer is large and non-absorbable, it is not metabolized by colonic bacteria and does not enter the systemic circulation, significantly minimizing systemic toxicity.

> [!warning] Diagram Alert
> Flowchart demonstrating the osmotic retention of fluid in the gut lumen by PEG molecules, leading to increased bowel motility and subsequent laxation

### **Therapeutic Uses**
#### **1. Gastrointestinal Management**
*   **Bowel Cleansing:** High-volume PEG solution is the standard of care for rapid and complete bowel preparation prior to endoscopic procedures (such as a colonoscopy) or radiological imaging (such as an abdominal X-ray). 
*   **Constipation:** It is widely prescribed as a safe and effective osmotic agent among the array of available [[laxatives]] and cathartics for the symptomatic relief of acute or chronic constipation.

#### **2. Toxicology and Poisoning**
*   **Whole Bowel Irrigation:** A balanced solution of polyethylene glycol and electrolytes is administered via a nasogastric tube to physically flush the entire gastrointestinal tract. This intervention is particularly beneficial in the emergency management of specific [[poisoning]] cases, such as an overdose involving sustained-release drug preparations or heavy metals like [[iron]].

### **Pharmacological Applications: PEGylation**
Beyond its direct application as a laxative, the conjugation of a PEG polymer to other therapeutic drugs (a structural modification known as pegylation) is utilized to intentionally alter their pharmacokinetic properties:
*   **Limiting CNS Penetration:** Conjugating a PEG polymer to the opioid antagonist [[naloxone]] creates the drug Naloxegol. The addition of the PEG chain limits the drug's permeability across the Blood-Brain Barrier. This structural change creates a peripherally restricted mu opioid receptor (MOR) antagonist that effectively treats **opioid-induced constipation** without reversing the patient's central analgesia or precipitating central opioid withdrawal.
*   **Prolonging Drug Action:** Attaching large, inert PEG molecules to systemic proteins (such as [[interferons]] or pegloticase) slows their tissue absorption, decreases renal clearance, and shields them from enzymatic degradation. This provides higher and more prolonged serum concentrations, permitting less frequent dosing intervals.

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
