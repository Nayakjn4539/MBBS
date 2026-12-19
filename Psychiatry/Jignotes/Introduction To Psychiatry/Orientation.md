---
status: pending
tags: []
subject: Psychiatry
topic: Introduction To Psychiatry
up: 9
---

# Orientation

# Assessment of Orientation in Psychiatry

**Orientation** is a crucial component of the cognitive (neuropsychiatric) assessment within the Mental Status Examination (MSE). It is defined as a patient's awareness of and ability to correctly identify their relationship to their current environment, specifically evaluating three domains: **Time**, **Place**, and **Person**. 

### The Domains of Orientation

To assess orientation, you must ask direct, standardized questions. A patient who successfully answers these questions is described as being "oriented to time, place, and person". 

| Domain | Clinical Assessment Questions | Diagnostic Considerations |
| :--- | :--- | :--- |
| **Time** | <ul><li>What is the current time?</li><li>What is today's date, day, month, and year?</li><li>What is the current season?</li><li>How long have you been in the hospital?</li></ul> | Disorientation to time is usually the *first* domain to be impaired in cognitive decline or acute confusion. Evaluate if the patient behaves as though they are oriented to the present. |
| **Place** | <ul><li>Where are you right now?</li><li>What building is this?</li><li>What city and country are we in?</li></ul> | Disorientation to place usually follows disorientation to time. |
| **Person** | <ul><li>What is your name?</li><li>Who am I? (identifying the examiner)</li><li>Can you identify the roles of the people around you (e.g., doctors, nurses, family members)?</li></ul> | This is the most resilient domain. The loss of orientation to person indicates severe cognitive impairment or a profound dissociative state. |

### Chronological Loss of Orientation

When a patient experiences a cognitive decline or an acute confusional state, the orientation domains are almost universally lost in a specific, predictable order. 

**Mnemonic to remember the order of loss:** 
**T**ime **P**asses **P**eople 
1. **T**ime (Lost First)
2. **P**lace (Lost Second)
3. **P**erson (Lost Last)

*Clinical Pearl:* Because orientation to person is the last to be lost, greater clinical significance and severity are attached to difficulties concerning "person" than "time" or "place".

### Clinical Significance and Differential Diagnosis

Any disturbance in orientation (disorientation) often points toward an underlying organic psychiatric disorder or severe psychological stress. 

*   **Delirium:** Orientation is *grossly and acutely disturbed*. Disorientation to time usually occurs first, followed by place, and later person. This is often accompanied by a clouded or wandering sensorium and decreased attention span.
*   **Dementia:** Orientation is *usually normal in the early stages* and typically only becomes grossly disturbed in the late stages of the disease. 
*   **Organic Amnestic Syndrome (e.g., Korsakoff's Syndrome):** Profound impairment in recent memory severely impacts the patient's ability to retain new information, leading directly to disorientation in time and place.
*   **Non-Organic/Psychiatric Disorders:** Impairment in orientation can occasionally be observed in severe mood disorders, anxiety disorders, factitious disorders, conversion disorder, and personality disorders, particularly during periods of intense physical or environmental stress.
*   **Pediatric Considerations:** When examining children, the assessment must be adjusted for age and developmental level. Very young children naturally may not know the exact date, the year, or the specific name of the clinic. However, profound impairments in age-appropriate orientation can reflect underlying neurologic damage, low intelligence, or a severe thought disorder.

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
