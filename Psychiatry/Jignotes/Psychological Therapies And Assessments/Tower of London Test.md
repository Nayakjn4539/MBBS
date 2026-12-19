---
status: pending
tags: []
subject: Psychiatry
topic: Psychological Therapies And Assessments
up: 261
---

# Tower of London Test

# Tower of London Test (TOL)

The **Tower of London test** is a prominent neuropsychological assessment tool utilized primarily to evaluate specific brain functions and localize neurological deficits. It is widely used in psychiatric and neurological settings to measure higher-order cognitive capabilities.

## Core Purpose and Brain Localization

*   **Primary Function:** The test is specifically designed to assess **executive functioning** and **planning** capabilities.
*   **Brain Localization:** It directly targets and evaluates the functioning of the **Frontal Lobe** (specifically the prefrontal cortex), which is the command center for complex problem-solving.
*   **Clinical Utility:** The TOL is frequently included in a comprehensive battery of tests to identify baseline neurological deficits. For example, it is highly useful in pre-operative evaluations for patients with brain tumors to establish their baseline cognitive status and executive capacity before undergoing surgery.

## Mechanism of the Test

The test presents a visuospatial problem-solving task that requires foresight, strategic planning, and impulse control.

1.  **The Setup:** The patient is presented with a **Baseline** arrangement of objects (usually colored beads or disks placed on pegs of varying heights) and a specific **Target** arrangement.
2.  **The Goal:** The objective is to rearrange the baseline configuration to perfectly match the target configuration using the **least number of moves** possible.
3.  **What it Measures:** By tracking the number of moves taken, rule violations, and the time required to complete the task, the clinician can accurately gauge the patient's ability to formulate a goal, plan a sequence of actions, and execute them efficiently without impulsive errors. 

## Understanding Executive Functioning

To fully grasp what the Tower of London test evaluates, it is essential to understand **Executive Functions**. These are higher-order cognitive processes mediated primarily by the prefrontal lobes and their extensive interconnections with other brain regions. 

The test isolates the following components of executive control:
*   **Volition:** Formulating a goal, having the motivation to achieve it, and being aware of one's ability to do so.
*   **Planning:** Identifying and organizing the specific sequential steps needed to reach the target goal.
*   **Purposive Action:** Initiating the first move, maintaining the strategy, switching tactics if an error is made, and stopping actions when the goal is reached.
*   **Execution:** Self-monitoring, self-correcting, and controlling the spatial-temporal aspects of the hand movements during the test.

## Memory Aid / Mnemonic

To easily remember the function and localization of the Tower of London test for your exams, use the mnemonic **TOWER**:

*   **T**hink ahead (*Assesses foresight and planning*)
*   **O**rganize moves (*Goal is the least number of moves to the target*)
*   **W**orking memory (*Patient must keep the target rules in mind*)
*   **E**xecutive function (*The core cognitive domain tested*)
*   **R**egion: Frontal Lobe (*The anatomical localization*)

## Comparison with Other Neuropsychological Tests

The Tower of London is often administered alongside other neuropsychological tests to obtain a complete, multidimensional picture of brain functioning. Here is a comparison with other notable tests used in similar psychiatric and neurological contexts.

| Test Name | Primary Lobe Assessed | Key Cognitive Domains Evaluated | Clinical Focus |
| --- | --- | --- | --- |
| **Tower of London Test** | Frontal Lobe | • Executive function<br>• Strategic Planning<br>• Task Execution | • Reaching a target configuration<br>• Utilizing the least number of moves |
| **Wisconsin Card Sorting Test (WCST)** | Frontal Lobe | • Abstract thinking<br>• Set-shifting (changing of rules)<br>• Adaptability | • Testing ability to shift cognitive strategies<br>• Assessing perseverance and flexibility |
| **Bender Gestalt Test** | Parietal / Occipital Lobes | • Visuomotor coordination<br>• Visuoperception | • Drawing and copying geometric cards<br>• Spatial deficit identification |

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
