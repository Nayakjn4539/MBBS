---
status: pending
tags: []
subject: Physiology
topic: Cardiac Physiology
up: 201
---

# Secondary Hypotension

### Definition of Secondary Hypotension

Secondary hypotension is a sustained or acute decrease in systemic arterial pressure that occurs as a consequence of another underlying disease, condition, or medication. Unlike primary forms, managing secondary hypotension relies on identifying and treating the precipitating pathology or adjusting the offending pharmacological agents.

### Chronic Secondary Postural (Orthostatic) Hypotension

Orthostatic hypotension is characterized by a significant drop in [[blood pressure]] upon assuming an upright posture due to impaired reflex adaptations to gravity. When this results from an identifiable external or systemic cause, it is termed **chronic secondary postural hypotension**.

The classical causes of this condition include:

*   **Endocrine disorders:**
    *   **[[adrenocortical hypofunction - Addison's disease|Addison's disease]]:** Loss of [[mineralocorticoids]] results in contraction of [[Normal maintenance fluid and electrolyte requirements\|extracellular fluid volume]], producing circulatory hypovolemia and a subsequent drop in blood pressure. The loss of [[cortisol]] also decreases the vasopressor response to [[catecholamines]], causing a drop in peripheral vascular resistance.
    *   **[[General Medicine/Jignotes/Endocrine/Pheochromocytoma]]:** Paradoxically, this tumor causing hypersecretion of catecholamines can lead to orthostatic hypotension. The excessive catecholamine levels cause a downregulation of [[adrenergic receptors]], blunting the normal baroreceptor response to blood shifts when standing.
    *   **Other Endocrine Causes:** [[Diabetes mellitus]], [[myxedema]], and [[Hypopituitarism]].
*   **Autonomic neuropathy:** 
    *   Pathological nerve damage disrupts the efferent sympathetic signals required to maintain vascular tone.
    *   Specific central and peripheral neuropathies causing this include [[syringomyelia]], [[tabes dorsalis]], and [[Vitamin B12 Deficiency#Subacute Combined Degeneration of the Spinal Cord|subacute combined degeneration of the spinal cord]].
*   **Pharmacological Agents:** 
    *   Patients receiving sympatholytic drugs or other medications used to treat [[chronic hypertension]]. These drugs directly interfere with the sympathetic reflex adaptations needed to preserve pressure upon standing.
*   **Surgical Interventions:** 
    *   Surgical sympathectomy removes the anatomical neural pathways required for maintaining vascular resistance and [[venous return]].

> [!warning] Diagram Alert
> Flowchart demonstrating the pathophysiological pathways leading from endocrine disorders and autonomic neuropathies to the development of chronic secondary postural hypotension

---

### Acute Secondary Hypotension 

Acute and severe secondary hypotension often manifests as [[shock]], a syndrome characterized by inadequate tissue perfusion and decreased [[cardiac output]]. 

#### 1. Neurogenic Causes
Profound acute hypotension can occur due to loss of vasomotor tone (known as [[neurogenic shock]]). Common precipitating factors include:
*   **Deep general anesthesia:** Depresses the vasomotor center enough to cause vasomotor paralysis.
*   **Spinal anesthesia:** Blocks sympathetic nervous outflow from the spinal cord.
*   **Brain damage:** Brain concussions, contusions of the basal regions, or prolonged brain ischemia (>5–10 minutes) can totally inactivate the vasomotor neurons in the brain stem.

#### 2. Reflex-Mediated Hypotension
*   **[[Adverse events following immnunization|Vasovagal syncope]]:** Prolonged upright posture, pooling of blood in the lower extremities, and diminished intracardiac blood volume trigger paradoxical [[bradycardia]] and decreased myocardial contractility, resulting in sudden, marked hypotension.
*   **Bezold-Jarisch reflex:** Activation of chemosensitive vagal C fibers in the cardiopulmonary region (often during myocardial ischemia or reperfusion) causes profound [[Postural Hypotension|hypotension]], bradycardia, and brief apnea.

#### 3. Hypovolemic & Distributive Causes
*   **[[Hypovolemic shock]]:** Decreased [[Blood Volume Measurement|blood volume]] stemming from acute hemorrhage, severe burns, or metabolic diseases (e.g., severe [[adrenal insufficiency]]) causing catastrophic drops in arterial pressure. 

---

### Summary Table: Mechanisms of Secondary Hypotension

| Category | Specific Etiology | Pathophysiological Mechanism |
| :--- | :--- | :--- |
| **Endocrine** | Addison's disease | Reduced mineralocorticoids leading to hypovolemia; decreased receptor sensitivity. |
| **Endocrine** | Pheochromocytoma | Receptor downregulation secondary to extreme catecholamine levels blunts the [[baroreceptor reflex]]. |
| **Neurological** | Tabes dorsalis, Syringomyelia | Interruption of the autonomic reflex arcs required for maintaining vascular tone upon standing. |
| **Iatrogenic / Drugs** | Sympatholytic drugs | Pharmacological blockade of alpha-adrenergic receptors or beta-adrenergic receptors. |
| **Reflex-Mediated** | Bezold-Jarisch reflex | Pathological stimulation of cardiopulmonary mechanoreceptors leading to withdrawal of sympathetic tone. |

> **Mnemonic for Causes of Chronic Secondary Postural Hypotension:**
> Remember the acronym **S A D E S**:
> **S** - Surgical sympathectomy
> **A** - Autonomic neuropathy (e.g., tabes dorsalis)
> **D** - Drugs (sympatholytic drugs)
> **E** - Endocrine disorders (Addison's disease, diabetes)
> **S** - Subacute combined degeneration of the spinal cord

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
