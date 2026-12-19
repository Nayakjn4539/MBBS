---
status: pending
tags: []
subject: Dermatology
topic: Psychodermatoses
up: 316
---

# Factitious Dermatitis

### Factitious Dermatitis (Dermatitis Artefacta)

**Definition and Terminology**
*   **Factitious dermatitis**: A broad term applied to self-inflicted skin lesions created with the intent to elicit sympathy, escape responsibility, or collect disability insurance.
*   **Dermatitis artefacta**: A specific subset of factitious disease where the patient operates with an unconscious goal of gaining attention and assuming the "sick patient role".
*   **Malingering**: Refers to cases where the self-inflicted injury is carried out specifically for conscious material gain, such as escaping responsibility or collecting insurance payouts.

| Condition | Intent / Goal | Primary Objective |
| :--- | :--- | :--- |
| **Dermatitis artefacta** | Unconscious | Gaining attention and assuming the sick patient role. |
| **Malingering** | Conscious / Calculated | Material gain (e.g., escaping duties, insurance money). |

**Epidemiology and Demographics**
*   **Gender:** Women are affected three times more often than men.
*   **Age:** The condition most commonly presents in adults in midlife.
*   **Social Status:** The vast majority of affected individuals have multiple lesions and are frequently unemployed or on sick leave.

**Clinical Presentation**
*   **History:** Patients typically present with a "hollow" history, being mysteriously unable to detail how the skin lesions appeared or evolved. 
*   **Morphology:**
    *   Lesions typically possess a distinctive, geometric, and bizarre appearance.
    *   Their shape and arrangement are highly unusual and generally not encountered in other naturally occurring dermatoses.
*   **Distribution (The "Handedness" Clue):**
    *   Lesions are distributed on parts of the body that are easily reached by the patient's own hands.
    *   They tend to be linear and arranged regularly and symmetrically.
    *   *Crucial Clinical Clue:* Lesions are rarely seen on the right hand, right wrist, or right arm unless the patient is left-handed, as the dominant hand is used to inflict the damage.
*   **Mechanism of Injury:** Lesions are provoked by mechanical means (such as picking or scratching) or through the application or injection of chemical irritants and caustics.

> [!warning] Diagram Alert
> Line drawing of a human body highlighting accessible zones (anterior thighs, non-dominant forearm, face, anterior trunk) and "spared" zones (mid-back, dominant hand) to visually demonstrate the characteristic distribution of self-inflicted lesions

**Differential Diagnosis**
While the bizarre geometry often sets it apart, it can strongly mimic other severe skin conditions.
*   **[[Adnexal Tumours|Pyoderma gangrenosum]]**: This is the most difficult diagnosis to exclude when considering factitial disease. The clinical lesions of factitious dermatitis can be strikingly similar to pyoderma gangrenosum, evolving from small papulopustules into non-healing ulcerations.
*   *Diagnostic Pearl:* Histologic evaluation of factitial lesions often simply shows a suppurative dermatitis because the injected or applied caustic substance may not leave specific or definitive histologic markers. 

**Management**
*   Because the condition involves self-inflicted harm driven by complex psychological factors, consultation with an experienced psychiatrist is prudent and highly recommended. 

**Mnemonic for Factitious Dermatitis:**
Remember the word **ART** to spot a self-inflicted **Dermatitis artefacta**:
*   **A**ccessible areas only (spares the dominant hand and unreachable zones like the mid-back).
*   **R**ectangular, geometric, or bizarre shapes (doesn't fit natural disease patterns).
*   **T**ale is hollow (vague history, lacking evolutionary details of the rash).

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
