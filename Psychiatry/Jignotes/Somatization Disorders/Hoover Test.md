---
status: pending
tags: []
subject: Psychiatry
topic: Somatization Disorders
up: 88
---

# Hoover Test

# Hoover's Test (Hoover's Sign)

**Core Concept and Clinical Significance**
Hoover's test is a critical physical examination maneuver used in psychiatry and neurology to differentiate between genuine, neurologically-based motor weakness (organic paralysis) and psychological or functional weakness. In the context of psychiatry, it is a hallmark test for diagnosing **Functional Neurological Symptom Disorder (Conversion Disorder)**. 

The primary goal of the test is to demonstrate *internal inconsistency*—showing that a physical deficit present during voluntary assessment disappears when the affected muscles are engaged involuntarily as part of a reflex or stabilizing movement. 

### Underlying Physiological Principle
The test relies on the physiological principle of synergistic movement (the crossed extensor reflex). When a person attempts to forcefully flex one hip (lift one leg against resistance), the contralateral leg reflexively and involuntarily extends (pushes downward) to stabilize the pelvis and body. 

### Step-by-Step Procedure
1. Have the patient lie supine in a comfortable, relaxed position.
2. The examiner places their hand directly underneath the heel of the patient's *paralyzed or paretic (affected)* leg.
3. The examiner then instructs the patient to lift their *unparalyzed (unaffected)* leg straight up against the downward resistance provided by the examiner's other hand.
4. Focus your attention on the hand placed under the *affected* heel to feel for any downward pressure.

### Interpretation of Hoover's Test

| Clinical Finding | Diagnostic Implication | Pathophysiological Explanation |
| :--- | :--- | :--- |
| **Downward pressure IS felt** under the paralyzed heel | **Psychological / Functional Paralysis**<br>*(Positive Hoover's Sign)* | <ul><li>Points toward Conversion Disorder / Somatization.</li><li>The patient is unconsciously engaging the paralyzed leg to stabilize their pelvis while trying to lift the good leg.</li><li>This demonstrates that the weakness of hip extension returns to normal strength when triggered involuntarily by contralateral hip flexion.</li></ul> |
| **Downward pressure IS NOT felt** under the paralyzed heel | **Organic / Neurological Paralysis**<br>*(Negative Hoover's Sign)* | <ul><li>Points toward a true structural central or peripheral nervous system lesion.</li><li>The genuine motor deficit prevents the affected leg from extending and pushing down, even when the reflex is triggered.</li></ul> |

### Important Clinical Context: Functional Neurological Symptom Disorder (Conversion Disorder)
*   **Incompatibility with Neurological Disease:** Diagnosis of Conversion Disorder cannot be made simply because test results are normal or symptoms seem "bizarre." There must be clear, positive clinical findings—like a positive Hoover's sign—that prove the symptom is fundamentally incompatible with known neurological disease pathways. 
*   **Absence of Conscious Faking:** It is crucial to remember that patients with Conversion Disorder or Somatic Symptom Disorders are *not* consciously faking their paralysis. The downward push of the heel is an involuntary motor reflex; the paralysis experienced by the patient is genuinely felt and highly distressing. If the patient is consciously faking the illness for external incentives, the diagnosis is *Malingering*, and if faking to assume the sick role, it is *Factitious Disorder*.

### Easy-to-Remember Mnemonics

**The "HOOVER" Acronym:**
*   **H**and under the affected heel.
*   **O**bserve the opposite leg lifting.
*   **O**rganic paralysis = zero pressure.
*   **V**erifies functional/conversion disorder if pressure is felt.
*   **E**xtension of the affected leg is an involuntary reflex.
*   **R**esistance applied to the good leg triggers it.

**The "Fake vs. Nerve" Rhyme:**
*   *If the heel pushes down, the mind wears the crown* (Psychological/Functional).
*   *If the heel stays light, the nerve lost the fight* (Organic/Neurological).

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
