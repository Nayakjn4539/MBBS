---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Peptic Ulcer
up: 783
---

# Anti Helicobacter Pylori Drugs

### Overview of *Helicobacter pylori*

*   [[Helicobacter pylori]] (*H. pylori*) is a gram-negative spiral bacillus uniquely adapted to survive in the hostile, acidic environment of the stomach.
*   It attaches to the surface epithelium beneath the gastric mucus layer.
*   It possesses high **urease activity**, which produces ammonia. This ammonia maintains a neutral microenvironment around the bacteria and promotes the back diffusion of H+ ions, directly damaging the mucosal cells.

### Role in Peptic Ulcer Disease

*   Infection with Helicobacter pylori is one of the two main causes of [[peptic ulcer disease]] (the other being the use of NSAIDs or NSAIDs).
*   Up to 90% of patients with a [[duodenal ulcer]] or gastric ulcer test positive for *H. pylori*.
*   Infection is also associated with chronic atrophic gastritis, [[gastric adenocarcinoma]], and gastric B-cell lymphoma (MALT lymphoma).
*   Eradicating the infection results in rapid healing of active ulcers and significantly lowers recurrence rates (less than 15% compared to 60%-100% per year with acid-reducing therapy alone).

### Principles of Anti-*H. pylori* Therapy

*   **Combination Therapy:** Any single antibiotic is ineffective against *H. pylori*, and resistance develops rapidly (especially to [[metronidazole]] and [[clarithromycin]]). Thus, combinations of 2 to 4 drugs are always recommended.
*   **Role of Acid Suppression:** [[Proton pump inhibitors]] (PPIs) are an integral component of eradication regimens. Acid suppression enhances the effectiveness of antibiotics by altering the acidic environment and increasing antibiotic stability (e.g., the activity of [[amoxicillin]] and clarithromycin is pH-dependent). Optimal benefits are seen when the gastric pH is maintained above 5 for at least 16-18 hours per day, which typically requires twice-daily PPI dosing.

### Objectives of Combination Therapy

The primary goals of combining antimicrobial agents with acid-suppressing drugs are:
1.  To eradicate the Helicobacter pylori infection.
2.  To promote rapid ulcer healing.
3.  To prevent ulcer relapse.
4.  To prevent or delay the development of resistant organisms.

### Drugs Used for Eradication

The clinically active agents against *H. pylori* include:

*   **Proton Pump Inhibitors (PPIs):** [[Omeprazole]], [[Lansoprazole]], [[Pantoprazole]], [[Rabeprazole]], [[Esomeprazole]].
*   **Antimicrobial Agents:** 
    *   Amoxicillin
    *   Clarithromycin
    *   Metronidazole or [[Tinidazole]]
    *   [[Antibacterials that Cause misreading of m-RNA|Tetracycline]]
    *   [[Levofloxacin]]
*   **Mucosal Protective Agents:** [[Bismuth subsalicylate]] or [[Colloidal bismuth subcitrate]].

### Treatment Regimens

Eradication regimens usually last for 7 to 14 days, with 14-day therapies providing the highest eradication rates (typically 70-90%). 

#### 1. Standard Triple Therapy
This is the preferred first-line treatment when clarithromycin resistance rates are low and the patient has no prior exposure to macrolide antibiotics.

| Drug Category | Drug Name & Dose | Frequency |
| :--- | :--- | :--- |
| **PPI** | Omeprazole 20 mg OR Lansoprazole 30 mg OR Pantoprazole 40 mg | Twice daily |
| **Antibiotic 1** | Amoxicillin 1 g | Twice daily |
| **Antibiotic 2** | Clarithromycin 500 mg | Twice daily |

*Note: In penicillin-allergic patients, Metronidazole (500 mg twice daily) is substituted for Amoxicillin*.

#### 2. Bismuth Quadruple Therapy
This is a recommended first-line option, particularly attractive for patients with previous macrolide exposure, those allergic to penicillin, or in areas with high clarithromycin resistance.

| Drug Category | Drug Name & Dose | Frequency |
| :--- | :--- | :--- |
| **PPI** | Standard dose (e.g., Omeprazole 20 mg) | Twice daily |
| **Bismuth Compound** | Bismuth subsalicylate 300 mg | Four times daily |
| **Antibiotic 1** | Metronidazole 250 mg | Four times daily |
| **Antibiotic 2** | Tetracycline 500 mg | Four times daily |

#### 3. Sequential Therapy
Used if the patient does not tolerate triple therapy or as an alternative first-line approach.

*   **Days 1-5:** PPI + Amoxicillin 1 g (both twice daily)
*   **Days 6-10:** PPI + Clarithromycin 500 mg + Tinidazole or Metronidazole 500 mg (all twice daily)

#### 4. Levofloxacin-based Triple Therapy (Salvage Therapy)
Used primarily as a salvage therapy if first-line treatments fail.

| Drug Category | Drug Name & Dose | Frequency |
| :--- | :--- | :--- |
| **PPI** | Standard dose | Twice daily |
| **Antibiotic 1** | Amoxicillin 1 g | Twice daily |
| **Antibiotic 2** | Levofloxacin 500 mg | Once daily |

### Commercial Anti-*H. pylori* Kits
Several fixed-dose combination kits are available to improve patient compliance (typically one kit taken in two divided doses daily):
*   **HP-KIT / OMXITIN:** Omeprazole 20 mg (2 caps) + Amoxicillin 750 mg (2 tabs) + Tinidazole 500 mg (2 tabs).
*   **PYLOKIT / HELIGO:** Lansoprazole 30 mg (2 caps) + Clarithromycin 250 mg (2 caps) + Tinidazole 500 mg (2 tabs).

> [!warning] Diagram Alert
> Flowchart depicting the step-wise selection of H. pylori eradication regimens based on patient allergies and prior macrolide exposure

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
