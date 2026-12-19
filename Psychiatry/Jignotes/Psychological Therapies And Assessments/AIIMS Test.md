---
status: pending
tags: []
subject: Psychiatry
topic: Psychological Therapies And Assessments
up: 260
---

# AIIMS Test

# Psychological Therapies and Assessments: Brain Function Assessment

## The AIIMS Test
The **AIIMS Test** is an important neuropsychological test battery utilized in clinical psychiatry and neurology to systematically evaluate cognitive and neurological impairments. 

### Core Purpose and Clinical Application
* **Brain Function Analysis:** It is a comprehensive battery of tests specifically designed to assess the overall *functioning of the brain and its specific lobes*.
* **Pre-Operative Baseline:** Its most notable clinical application is identifying *pre-operative baseline neurological deficits*, especially in patients suffering from brain tumours. By establishing this detailed baseline prior to surgery, clinicians can accurately measure post-operative cognitive decline, track recovery, and localize structural damage.

## Other Major Comprehensive Neuropsychological Batteries
The AIIMS test is typically categorized alongside other major, standardized comprehensive batteries that serve similar holistic brain assessment functions.
* **NIMHANS Test:** Another major Indian neuropsychological test battery.
* **Halstead-Reitan Test:** A universally recognized, highly complex battery covering the entire spectrum of information processing and cognition.
* **Luria-Nebraska Test:** Assesses a wide range of sensory-motor, perceptual, and cognitive domains.

*Mnemonic to remember the major comprehensive brain batteries:*
**H-A-L-N** (Think: "**H**alf **A** **L**eft **N**euron")
* **H**alstead-Reitan
* **A**IIMS Test
* **L**uria-Nebraska
* **N**IMHANS Test

## Specific Tests for Localized Brain Functions
Along with comprehensive batteries like the AIIMS test, highly specific tests are used to target distinct areas of the brain, particularly the frontal lobe and visual-motor pathways.

### 1. Tower of London Test
* **Target Area:** Frontal lobe.
* **Function:** Tests *executive functioning* and *planning*.
* **Mechanism:** Patients must rearrange a set of coloured rings or beads on pegs to match a target configuration using the *least number of moves*.

### 2. Wisconsin Card Sorting Test (WCST)
* **Target Area:** Frontal lobe functioning.
* **Function:** Assesses *abstract thinking, planning, and execution*.
* **Key Feature—Set Shifting:** It specifically tests the patient's ability to demonstrate *set-shifting*, which is the adaptability to changing rules. For example, a patient may be asked to sort cards by colour, but must adapt seamlessly when the rule suddenly changes to sorting by the number of shapes. 
* **Clinical Indicator:** Performance is significantly impaired in neurological disorders, as patients will demonstrate *perseveration* (inability to shift away from the old rule).

### 3. Bender Gestalt Test
* **Function:** A *visuomotor* and *visuoperception* test.
* **Mechanism:** The patient is presented with cards containing specific geometric pictures and is asked to physically draw or copy them.

## Summary Table: Neuropsychological Assessments for Brain Function

| Test Name | Primary Target / Function | Key Clinical Notes |
| :--- | :--- | :--- |
| **AIIMS Test** | Whole brain and individual lobes | Essential for establishing *pre-operative baseline neurological deficits*, particularly in brain tumour patients. |
| **Tower of London** | Frontal Lobe | Tests executive function and planning by having the patient achieve a target configuration in minimum moves. |
| **Wisconsin Card Sorting** | Frontal Lobe | Assesses abstract thinking, planning, execution, and *set-shifting* (adaptability to changing rules). |
| **Bender Gestalt Test** | Visuomotor / Visuoperception | Patient copies geometric shapes to test visual-motor coordination and spatial perception. |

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
