---
status: pending
tags: []
subject: Anesthesia
topic: Airway Management
up: 19
---

# Cormack-Lehane Scoring System

## Purpose and Overview
The Cormack-Lehane scoring system is an essential intraoperative assessment tool used by anesthesiologists to grade the degree of visibility of the laryngeal structures (specifically the glottic opening) after direct laryngoscopy. Unlike the Mallampati score, which is a preoperative bedside assessment of the oropharyngeal space, the Cormack-Lehane score is determined *dynamically* while performing the laryngoscopy procedure. It helps in grading the actual anatomical difficulty of visualizing the airway and predicting the complexity of endotracheal intubation.

## The Four Grades of Laryngoscopic View
The system categorizes the laryngoscopic view into four distinct grades based on what anatomic structures are visible to the proceduralist:

*   **Grade I:** 
    *   *Visualized:* The entire laryngeal aperture is clearly visible. Most or all of the glottic opening can be seen.
    *   *Explanation:* This is the ideal view. The vocal cords, arytenoids, and the entire glottic opening are fully exposed, making endotracheal intubation straightforward.
*   **Grade II:** 
    *   *Visualized:* Only the posterior portion of the glottic opening (or laryngeal aperture) is visible.
    *   *Explanation:* The anterior commissure of the vocal cords is hidden behind the epiglottis, but the posterior cords and arytenoid cartilages are seen. Intubation is usually successful but may require minor adjustments, such as optimal positioning, external laryngeal manipulation (e.g., BURP maneuver), or the use of an intubating stylet or bougie.
*   **Grade III:** 
    *   *Visualized:* Only the epiglottis is seen. No part of the glottis or vocal cords can be visualized.
    *   *Explanation:* The proceduralist can only see the epiglottis flapping over the airway. Blindly passing a tube under the epiglottis using a gum-elastic bougie may be attempted, but this grade signifies a definitively difficult intubation scenario.
*   **Grade IV:** 
    *   *Visualized:* No recognizable airway structures are visible. Even the epiglottis is out of sight.
    *   *Explanation:* Only the soft palate or tongue base is visualized. This is a completely "blind" airway and represents a severely difficult or failed direct laryngoscopy. Immediate alternative airway management strategies must be employed.

## Easy Mnemonic: The A-B-C-D of Cormack-Lehane
To quickly recall the structures visible in each grade, remember the **A-B-C-D** rule:
*   **A** - **A**ll of it (Grade I: Complete glottis visible)
*   **B** - **B**ack only (Grade II: Only the posterior/back portion of the glottis visible)
*   **C** - **C**artilage only (Grade III: Only the epiglottis cartilage is seen)
*   **D** - **D**isappeared! (Grade IV: No airway structures seen)

## Summary Table for Quick Revision

| Grade | Structures Visualized | Clinical Implication & Intubation Difficulty |
|---|---|---|
| **Grade I** | Complete glottic opening | <br> * Easy intubation <br> * Standard direct laryngoscopy technique is sufficient |
| **Grade II** | Posterior glottis only | <br> * Mildly difficult <br> * May need stylet, bougie, or external laryngeal manipulation |
| **Grade III** | Epiglottis only (no glottis) | <br> * Difficult intubation <br> * High risk of failure with direct laryngoscopy |
| **Grade IV** | No airway structures (no epiglottis) | <br> * Extremely difficult <br> * Very high risk for "cannot intubate" situation |

## Clinical Significance and Management
*   **Predicting Difficult Intubation:** Grades III and IV are formally classified as difficult intubations. A Grade III or IV view is an independent risk factor for difficult intubation and requires immediate recognition and pivoting to secondary airway plans.
*   **Alternative Strategies for Grades III and IV:**
    *   *Video Laryngoscopy:* Video laryngoscopes (like the C-MAC or GlideScope) can help obtain a view of the larynx by providing indirect visualization without needing to align the oral, pharyngeal, and tracheal axes. Video laryngoscopy is strongly recommended as a rescue modality, with studies reporting intubation success rates of 94% to 99% after a failed direct laryngoscopy. 
    *   *Use of Adjuncts:* In a Grade II or Grade III view, passing an intubating stylet or gum-elastic bougie under the epiglottis can facilitate successful intubation.
    *   *Supraglottic Airway Devices (SADs):* If intubation fails and the patient becomes difficult to ventilate via mask, devices like the Laryngeal Mask Airway (LMA) or Intubating LMA (ILMA) should be placed rapidly to ensure oxygenation. These can serve as a bridge to ventilation or act as a conduit for fiberoptic intubation.
*   **Documentation:** It is a professional standard to document the Cormack-Lehane grade in the anesthetic record after every intubation attempt. If a patient presents as a Grade III or IV, this information must be relayed to the patient postoperatively and documented clearly so future anesthesia providers can prepare accordingly for an anticipated difficult airway.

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
