---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Constipation And Diarrhoea
up: 856
---
# Conditions and Choice of Purgatives

### General Principles of Management
Before initiating pharmacological therapy for [[constipation]], it is essential to assess the causative factors. Initial management should always prioritize non-drug measures:
*   High dietary fiber intake (20–35 g daily).
*   Adequate fluid intake.
*   Regular physical exercise.
*   Establishment of regular bowel habits and training.

If these lifestyle modifications fail, specific purgatives (also known as [[laxatives]]) are chosen based on the underlying clinical condition.

---

### Conditions and Choice of Purgatives

#### 1. Spastic Constipation (Irritable Bowel)
In this condition, the stools are hard, rounded, stone-like, and difficult to pass.
*   **First-line therapy:** Bulk-forming agents such as ispaghula or other soluble fibres taken over weeks to months.
*   **Contraindications:** [[Stimulant purgatives]] are strictly contraindicated as they can exacerbate bowel spasms and discomfort.

#### 2. Atonic Constipation (Sluggish Bowel)
Mostly seen in cases of advanced age, debility, or laxative abuse.
*   **First step:** Reassurance and non-drug measures (fluids, exercise, fiber).
*   **Second step:** If non-drug measures fail, use bulk-forming agents or osmotic laxatives (e.g., [[lactulose]] or [[magnesium hydroxide]]).
*   **Third step:** Stimulant laxatives (e.g., [[bisacodyl]] or [[senna]]) should be reserved only for patients who show an unsatisfactory response or have poor compliance with bulk/osmotic agents. They should be used at the lowest effective dose for the shortest period to prevent laxative dependence.

#### 3. Bedridden Patients
Patients immobilized due to conditions like [[Myocardial Infarction)|myocardial infarction]], [[Stroke and Rheumatic Heart Disease|stroke]], fractures, or postoperative states often develop sluggish bowel movements.
*   **Prophylaxis (Prevention):** Administer bulk-forming agents on a regular schedule. Alternatively, use [[docusates]], lactulose, or [[liquid paraffin]].
*   **Treatment (Acute):** An enema (soap-water enema or glycerine enema) is the preferred choice. Oral stimulant laxatives like bisacodyl or senna may also be used.

#### 4. Opioid-Induced Constipation (OIC)
[[Opioid analgesics]] decrease propulsive activity and intestinal secretions, leading to severe constipation. 
*   **First-line standard management:** A combination of a stimulant laxative (e.g., senna or bisacodyl) or osmotic laxatives (e.g., lactulose, sorbitol).
*   **Targeted therapy (Refractory OIC):** Peripherally acting mu opioid receptor antagonists (PAMORAs) are highly effective as they target the gut receptors without crossing the Blood-Brain Barrier, thus preserving central [[analgesia]]. 
    *   *Examples:* Methylnaltrexone (subcutaneous), Naloxegol (oral), and Naldemedine (oral).
    *   *Other options:* [[Lubiprostone]] (a chloride channel activator) is also approved for OIC.

#### 5. Bowel Cleansing (Preparation for Procedures)
Emptying the bowel is necessary before radiological imaging, [[Pharyngeal Pouch and Zenker's Diverticulum#Endoscopy|endoscopy]] (e.g., colonoscopy), or gastrointestinal surgery.
*   **Drugs of choice:** High-dose osmotic laxatives like polyethylene glycol (PEG) solutions, or stimulant laxatives such as bisacodyl and [[sodium picosulfate]].

#### 6. Hepatic Encephalopathy
In patients with severe [[Chronic Liver Disease\|liver disease]], accumulation of [[ammonia]] leads to [[Urea Cycle|encephalopathy]].
*   **Drug of choice:** Lactulose. It lowers the colonic pH, trapping ammonia as non-absorbable ammonium ions ($NH_4^+$), and acts as an osmotic laxative to flush it out.

---

> [!warning] Diagram Alert
> Flowchart showing the step-wise approach to the management of constipation based on etiology and patient profile

---

### Summary Table: Clinical Choice of Purgatives

| Clinical Condition | Preferred Purgative/Laxative | Drugs to Avoid / Notes |
| :--- | :--- | :--- |
| **Spastic Constipation** | Ispaghula, soluble fibres | Avoid Stimulant laxatives |
| **Atonic Constipation** | Bulk-forming agents, Lactulose, Magnesium hydroxide | Stimulant laxatives only if refractory |
| **Bedridden Patients (Prevention)** | Bulk-forming agents, Docusates, Lactulose | Ensure adequate hydration |
| **Bedridden Patients (Treatment)** | Enema (soap-water/glycerine), Bisacodyl | Short-term use only |
| **Opioid-Induced Constipation** | Senna, Lactulose, Methylnaltrexone, Naloxegol | Ensure blood-brain barrier is intact if using PAMORAs |
| **Bowel Cleansing (Endoscopy)** | Polyethylene glycol (PEG), Sodium picosulfate | Requires large volume fluid intake |
| **Hepatic Encephalopathy** | Lactulose | Decreases colonic ammonia absorption |

---

### 🧠 Mnemonic for Remembering Purgative Indications
**"S.O.S. for Constipation"**
*   **S**pastic bowel $\rightarrow$ **S**oluble fibers (Ispaghula)
*   **O**pioid-induced $\rightarrow$ **O**pioid antagonists (Methylnaltrexone) or **O**smotics
*   **S**luggish/Atonic bowel $\rightarrow$ **S**tart with bulk, shift to **S**timulants only if needed.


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
