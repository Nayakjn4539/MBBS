---
status: pending
tags: []
subject: Psychiatry
topic: Somatization Disorders
up: 89
---

# Abductor Test

# Abductor Test in Somatization and Conversion Disorders

## Clinical Context and Significance
In psychiatric and neurological evaluations, distinguishing between a true organic nerve deficit and a functional, psychological presentation is a critical diagnostic step. The **Abductor Test** is a specialized, rapid bedside clinical examination technique used to differentiate between **Psychological Paralysis** (seen in Conversion Disorder / Functional Neurological Symptom Disorder) and **Neurological Paralysis** (seen in organic brain or spinal cord lesions). 

Patients with Conversion Disorder subconsciously convert psychological stress into bizarre, unexplainable motor or sensory symptoms. Because the actual motor pathways in the brain and spinal cord are perfectly intact, the body's natural, involuntary stabilizing reflexes remain fully operational. The Abductor Test exploits these intact involuntary reflexes to reveal internal physical inconsistencies.

## The Physiological Principle
The test relies on **synergistic muscle contraction**. When a person attempts to forcefully move one limb, the contralateral (opposite) limb must automatically and involuntarily fire its corresponding muscles to stabilize the pelvis and keep the body anchored. 
*   *If the paralysis is psychological:* The subconscious mind believes the leg cannot move, but the physiological stabilizing reflex is still intact. The supposedly "paralyzed" muscle will inadvertently fire when distracted by the effort of the healthy leg. 
*   *If the paralysis is neurological:* The physical nerve connection is severed or damaged. No matter how hard the patient tries to stabilize their pelvis, the muscle physically cannot receive the signal to contract.

## How to Perform the Abductor Test
1.  Have the patient lie supine (flat on their back) on the examination table.
2.  The examiner places their hands firmly against the lateral (outer) aspects of both of the patient's legs.
3.  Instruct the patient to **abduct both legs outward** against the examiner's physical resistance.
4.  Carefully feel for muscle tension and contraction in the limb that the patient claims is paralyzed.

## Interpreting the Results

| Examination Finding | Diagnostic Indication | Clinical Explanation |
| :--- | :--- | :--- |
| **Muscle Tension is Felt** | **Psychological Paralysis** (Conversion Disorder) | The motor pathways are anatomically intact.<ul><li>Even though the patient cannot *voluntarily* move the leg, the involuntary synergistic stabilizing reflex causes the abductor muscles to fire.</li><li>The presence of muscle tension confirms the functional nature of the paralysis.</li></ul> |
| **No Muscle Tension is Felt** | **Neurological Paralysis** (Organic Cause) | The motor pathways are anatomically damaged (e.g., stroke, nerve lesion).<ul><li>The nerve simply cannot transmit the signal to the muscle.</li><li>The abductor muscles remain completely flaccid despite the effort exerted by the contralateral leg.</li></ul> |

## The Companion Assessment: Hoover's Test
The Abductor Test is frequently performed alongside **Hoover's Test**, which is the most famous sister test utilizing the exact same principle of synergistic movement, but focusing on hip extension rather than abduction.

*   **The Procedure:** The examiner cups their hand underneath the heel of the patient's *paralyzed* leg. The patient is then asked to actively lift their *unparalyzed* (healthy) leg straight up into the air against resistance.
*   **The Interpretation:** 
    *   *Psychological Paralysis:* Downward pressure is felt on the examiner's hand. As the patient struggles to lift the healthy leg, the "paralyzed" leg automatically pushes down into the bed to leverage the pelvis. 
    *   *Neurological Paralysis:* No downward pressure is felt, confirming an organic motor deficit.

## Exam-Ready Mnemonic

To easily remember how to interpret functional motor tests like the Abductor and Hoover's tests, remember that in Conversion Disorder, the body always reveals the **F.A.C.T.S.**

*   **F**eel for Tension: Your hands are your best diagnostic tool to detect hidden muscle contractions.
*   **A**bductor & Hoover: The two primary bedside tests for functional lower limb paralysis.
*   **C**onversion Disorder: The diagnosis when neurological pathophysiology is clearly incompatible with the physical findings.
*   **T**ension Present = Psychological: If the muscle fires, the nerve is intact. 
*   **S**ynergistic Movement: The underlying physiological principle that makes these tests foolproof.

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
