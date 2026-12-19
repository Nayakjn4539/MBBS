---
status: pending
tags: []
subject: Dermatology
topic: Diagnostic Techniques
up: 14
---

# Patch Testing and Photopatch Testing

### Patch Testing

#### Core Concept and Indications
*   **Purpose:** Used to detect hypersensitivity to a specific substance in contact with the skin, establishing the diagnosis of [[allergic contact dermatitis]].
*   **Clinical Utility:** It is a confirmatory and diagnostic tool, but its results are rarely helpful if they stand alone; interpretation must always occur within the framework of the patient's history and physical examination. 
*   **Standard of Care:** Patch testing is highly recommended in all patients presenting with chronic hand eczema.
*   **Mucosal Symptoms:** It is also useful in determining the cause of oral signs and symptoms (e.g., swelling, burning, or the appearance of oral lichen planus), even though the oral mucosa is generally more resistant to primary irritants and allergic reactions than the skin.

#### Procedure and Timeline
1.  **Application:** Suspected antigens or a standard battery of common allergens are prepared in standardized dilutions and applied to the skin under occlusion.
2.  **Anatomic Site:** The upper back is the standard and preferred location. If only one or two substances are being tested, the upper outer arm may occasionally be used. 
3.  **Removal:** The patches are left in place for exactly 48 hours. They must be removed sooner if the patient experiences severe itching or burning at the site.
4.  **Reading the Results:**
    *   **First Reading:** Performed at 48 hours, immediately or shortly after patch removal.
    *   **Second Reading:** Evaluated again at day 4 or 5 (96 hours) because many true positive delayed hypersensitivity reactions do not manifest earlier.
    *   **Late Reading:** Certain allergens, most notably [[neomycin]], can take up to day 7 to show a reaction. Patients must be advised to return if a delayed reaction erupts.

> [!warning] Diagram Alert
> Timeline flowchart showing patch test application at Day 0, removal and first reading at Day 2 (48 hours), second reading at Day 4-5 (96 hours), and a final late reading at Day 7 for delayed allergens like neomycin

#### Clinical Interpretation and Grading
A true positive allergic reaction is typically indicated by the presence of erythematous papules and vesicles accompanied by [[edema]]. The degree of inflammation dictates the clinical grading.

| Clinical Findings | Grading | Interpretation |
| :--- | :---: | :--- |
| Normal skin | 0 | No reaction |
| Minimal macular erythema | ? | Doubtful reaction |
| Erythema and edema | 1+ | Weak reaction |
| Erythema, papules, edema, and vesicles | 2+ | Strong reaction |
| Erythema, papules, and bullae | 3+ | Extreme reaction |
| Cauterization / Burn | IR | Irritant reaction |

*Mnemonic to remember Grading Severity:* **N**o **D**oubt **W**e **S**ee **E**xtreme **I**rritation (Normal=0, Doubtful=?, Weak=1+, Strong=2+, Extreme=3+, Irritant=IR).

#### Special Considerations and Diagnostic Pitfalls
*   **Irritant vs. Allergic Pustules:** Occasionally, tests for potassium iodide, [[nickel]], or [[mercury]] will produce pustules at the site of application. If there is no accompanying erythema, this reaction holds no clinical significance for allergy and is merely an irritant effect.
*   **Excited skin syndrome ("Angry Back"):** Strong patch test reactions can induce a state of regional skin hyperirritability. This causes adjacent test sites that would otherwise be negative to falsely appear as weakly positive. Therefore, weakly positive tests in the immediate vicinity of a violent reaction do not prove true sensitivity.

---

### Photopatch Testing

#### Core Concept and Indications
*   **Purpose:** Performed specifically to establish the causative antigen in cases of suspected photoallergic contact dermatitis.

#### Procedure
*   The suspected antigens are applied under occlusion exactly as in routine patch testing, but **two identical sets** of patches are placed on the patient's back.
*   After the 48-hour application period, the patches are removed. One set of the application sites is shielded, while the other set is exposed to UVA radiation.

> [!warning] Diagram Alert
> Illustration of a patient's back showing two identical vertical columns of patch test arrays; one column is covered with an opaque shield while the other is exposed to a targeted UVA light source

#### Interpretation
Comparing the reactions at the unexposed sites versus the UVA-exposed sites allows the physician to differentiate between a standard contact allergy, a strict photoallergy, or a photoaggravated allergy.

| Reading at Unexposed Site | Reading at UVA-Exposed Site | Diagnosis / Interpretation |
| :---: | :---: | :--- |
| Negative (–) | Negative (–) | No allergy |
| Negative (–) | Positive (++) | Photocontact allergy |
| Positive (++) | Positive (++) | Contact allergy |
| Positive (+) | Strongly Positive (+++) | Contact allergy with photoaggravation |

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
