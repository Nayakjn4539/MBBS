---
status: pending
tags: []
subject: Pathology
topic: Hemodynamic Disorders
up: 94
---

# Neurogenic Shock

*(Note: The provided sources classify neurogenic shock as a variant of the broader [[shock]] syndrome. The general definition of shock is drawn from the sources, while the specific pathophysiological details and clinical features of neurogenic shock are supplemented with standard external medical knowledge to provide a comprehensive, exam-ready response.)*


## Definition
*   **Shock** is broadly defined as a clinical state of cardiovascular collapse characterized by inadequate perfusion of cells and tissues, resulting in [[Postural Hypotension|hypotension]] and cellular hypoxia. If left uncompensated, this leads to impaired [[cellular metabolism]] and death.
*   **Neurogenic shock** is a specific distributive variant of shock caused by the sudden loss of sympathetic vasomotor tone, leading to massive generalized vasodilation and subsequent pooling of blood in the peripheral venous system.

## Aetiology (Causes)
The primary triggers involve disruption of the [[Autonomic Nervous System|sympathetic nervous system]] pathways:
*   **Spinal cord injury**: Especially severe trauma at or above the level of T6.
*   **Spinal anesthesia** or **epidural anesthesia**: Upward migration of anesthetic agents blocking sympathetic ganglia.
*   **[[Traumatic brain injury]]**: Direct damage to the vasomotor center in the medulla oblongata.
*   **Severe CNS depression**: Due to specific drugs (e.g., [[barbiturates]], narcotics) or extreme emotional distress/pain (often overlapping with vasovagal syncope).

> [!warning] Diagram Alert
> Anatomical diagram of the spinal cord highlighting the T6 level and the sympathetic outflow tracts affected in neurogenic shock

## Pathogenesis
The core mechanism revolves around the loss of sympathetic regulation over blood vessel caliber and heart rate.

1. **Disruption of sympathetic outflow**: The inciting event blocks signals from the vasomotor center to the peripheral blood vessels and the heart.
2. **Unopposed parasympathetic tone**: The vagus nerve (cranial nerve X) remains intact, driving uninhibited parasympathetic responses.
3. **Massive vasodilation**: Rapid loss of vascular resistance in both arterioles and venules.
4. **Peripheral pooling of blood**: Blood stagnates in the highly compliant [[Duplex doppler ultrasound#Venous System|venous system]].
5. **Decreased [[venous return]]**: Markedly reduced preload to the heart.
6. **Decreased [[cardiac output]]**: Consequent to low preload and unopposed vagal-induced [[bradycardia]].
7. **Tissue hypoperfusion**: Ultimately resulting in cellular hypoxia and cardiovascular collapse.

> [!warning] Diagram Alert
> Flowchart illustrating the step-by-step pathogenesis of neurogenic shock from sympathetic loss to cellular hypoxia

## Clinical Features
The clinical presentation of neurogenic shock is highly unique compared to other forms of shock:
*   **Hypotension**: Due to massive systemic vasodilation and decreased cardiac output.
*   **Bradycardia**: *A classic defining feature.* While most shock states present with tachycardia (as a compensatory mechanism), neurogenic shock presents with a dangerously low heart rate due to unopposed vagal tone and loss of sympathetic cardiac stimulation.
*   **Warm, flushed, and dry skin**: Peripheral vasodilation causes blood to pool in the cutaneous beds, making the extremities warm and dry. This contrasts sharply with the cold, clammy skin seen in [[hypovolemic shock]].
*   **[[Hypothermia]]**: Prolonged [[cutaneous vasodilation]] leads to excessive heat loss to the environment, resulting in a drop in core body temperature.

### 💡 Mnemonic for Neurogenic Shock Features
Remember the acronym **BRAIN**:
*   **B** - **Bradycardia** (unopposed parasympathetic tone)
*   **R** - **Red and warm skin** (due to peripheral vasodilation)
*   **A** - **Autonomic dysregulation** (loss of sympathetic tone)
*   **I** - **Injury** (typically spinal cord at T6/above, or medullary damage)
*   **N** - **Neurologic deficit** (associated motor/sensory loss depending on the injury)

## Comparison: Neurogenic vs. Hypovolemic Shock

| Feature | Neurogenic Shock | Hypovolemic Shock |
| :--- | :--- | :--- |
| **Primary Defect** | Loss of sympathetic tone (massive vasodilation) | Loss of circulating blood volume |
| **Heart Rate** | **Decreased** (Bradycardia) | Increased ([[Tachycardia]]) |
| **Skin Appearance** | Warm, flushed, and dry | Cold, pale, and clammy |
| **Cardiac Output** | Decreased | Decreased |
| **Systemic Vascular Resistance (SVR)**| Markedly Decreased | Increased (compensatory) |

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
