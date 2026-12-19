---
status: pending
tags: []
subject: Psychiatry
topic: Depressive Disorders
up: 27
---

# Omega Sign

# Objective Signs of Depression: The Omega Sign

The Omega sign is a classical, objective physical manifestation of severe depression that is visibly apparent on a patient's face. During the General Appearance and Behavior assessment of the Mental Status Examination, recognizing this sign provides the clinician with an objective confirmation of the patient's internal psychological turmoil, bypassing the need for subjective reporting.

## Clinical Description and Historical Context

*   **Historical Discovery:** The Omega sign was famously described by the naturalist Charles Darwin, who observed it as a defining facial marker of profound grief and melancholia.
*   **Visual Appearance:** The sign presents as a distinct, fixed **omega-shaped (Ω) folding of the skin**.
*   **Anatomical Location:** It is located directly at the root of the nose, specifically in the glabellar region between the eyebrows. 
*   **Clinical Significance:** Depressed patients often exhibit restricted or blunted affect, but the presence of the Omega sign serves as a reliable *objective* sign of a depressive disorder, differentiating it from patients who might be masking their symptoms.

## Pathophysiology: The Musculature Involved

The formation of the Omega sign is not a voluntary facial expression, but rather a sustained, tension-driven posture caused by prolonged emotional distress. 

1.  **The Corrugator Muscles:** The sign is specifically caused by the chronic, involuntary contraction of the **corrugator muscles** (specifically the *corrugator supercilii*).
2.  **Mechanism of Action:** When a patient experiences persistent psychological pain, the corrugator muscles continuously draw the eyebrows together and downward. 
3.  **Resulting Wrinkle:** This unrelenting muscle tension puckers the surrounding tissue at the root of the nose, folding the skin into the characteristic Greek letter Omega (Ω).

## Associated Objective Facial Sign: Veraguth's Fold

When examining a patient's face for the Omega sign, psychiatrists simultaneously look for another highly correlated objective marker of depression known as Veraguth's fold.

*   **Described By:** The Swiss neurologist Otto Veraguth.
*   **Visual Appearance:** It presents as **triangular or diagonal folds**.
*   **Anatomical Location:** These distinct folds appear in the inner corners of the **upper eyelid**.
*   **Musculature Involved:** Veraguth's fold is caused by the sustained, involuntary contraction of the **palpebral muscles** (the muscles responsible for eyelid movement).

## Summary: Objective Facial Signs of Depression

| Feature | The Omega Sign | Veraguth's Fold |
| --- | --- | --- |
| **Discoverer** | Charles Darwin | Otto Veraguth |
| **Visual Presentation** | <ul><li>Omega-shaped (Ω) skin fold</li><br><li>Located at the root of the nose</li></ul> | <ul><li>Triangular or diagonal skin folds</li><br><li>Located in the upper eyelid</li></ul> |
| **Pathophysiology** | <ul><li>Involuntary muscle tension</li><br><li>Contraction of **Corrugator** muscles</li></ul> | <ul><li>Involuntary muscle tension</li><br><li>Contraction of **Palpebral** muscles</li></ul> |

## High-Yield Mnemonics

To easily remember these specific signs, their locations, and the corresponding muscles for your exams, use the following memory aids:

**For the Omega Sign:**
***O***h ***M***y ***G***od, ***C***rying ***C***onstantly!
*   ***O***h ***M***y ***G***od = **Omega** Sign
*   ***C***rying ***C***onstantly = **Corrugator** muscle **Contraction**

**For Veraguth's Fold:**
***V***ery ***P***rolonged ***T***ears!
*   ***V***ery = **Veraguth's** fold
*   ***P***rolonged = **Palpebral** muscle contraction
*   ***T***ears = **Triangular** folds in the upper eyelid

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
