---
status: pending
tags: []
subject: Physiology
topic: Cardiac Physiology
up: 202
---

# Postural Hypotension

### Postural Hypotension (Orthostatic Hypotension)

**Definition**
Postural hypotension, also widely known as orthostatic hypotension, is defined as a sudden and significant decrease in systemic blood pressure below the critical level upon standing up, which is not adequately corrected by the body's neural mechanisms back to the physiological range. It is the most common form of [[Postural Hypotension|hypotension]].

**Pathophysiology**
*   **Normal Physiological Response to Standing:** When a person stands, gravity causes blood to pool in the lower extremities. This leads to a diminished intracardiac blood volume and a transient drop in [[blood pressure]]. This drop is immediately sensed by baroreceptors (located in the carotid sinus and aortic arch), which trigger the [[baroreceptor reflex]]. The reflex compensates by increasing sympathetic nerve activity and decreasing vagal tone, which induces vasoconstriction and increases heart rate to successfully restore blood pressure.
*   **Mechanism of Postural Hypotension:** In individuals with postural hypotension, there is a distinct impairment in these reflex adaptations to gravity. The failure of the [[Autonomic Nervous System|sympathetic nervous system]] to adequately discharge and trigger compensatory vasoconstriction results in a sustained drop in blood pressure upon standing.

> [!warning] Diagram Alert
> flowchart showing the normal baroreceptor reflex response to standing versus the failure of sympathetic compensation in postural hypotension

**Causes of Postural Hypotension**
The condition predominantly occurs due to autonomic insufficiency (failure of the autonomic nervous system) or interventions that blunt sympathetic tone.

| Category | Specific Causes / Conditions | Pathophysiological Basis |
| :--- | :--- | :--- |
| **Autonomic Neuropathy** | Severe [[Diabetes Mellitus]] | Degeneration of autonomic nerve fibers impairs normal reflex vasoconstriction. |
| **Neurological / Spinal Cord Lesions** | [[Neurosyphilis]] ([[Tabes dorsalis]]), [[Syringomyelia]], Subacute combined degeneration of the spinal cord | Damage to neural pathways disrupts the afferent or efferent limbs of the baroreceptor reflex. |
| **Neurodegenerative Disorders** | Multiple System Atrophy (MSA), Shy-Drager syndrome | Loss of preganglionic autonomic neurons in the spinal cord and brainstem leads to severe autonomic failure. |
| **Pharmacological** | Sympatholytic drugs | Medications that block sympathetic nerve activity prevent the necessary compensatory vasoconstriction. |
| **Surgical** | Sympathectomy | Physical severing of sympathetic nerves removes the efferent neural pathway required for [[blood pressure regulation]]. |
| **Endocrine** | [[General Medicine/Jignotes/Endocrine/Pheochromocytoma]] | Chronic excessive catecholamine secretion causes downregulation of [[adrenergic receptors]], blunting the reflex response to standing. |
| **Environmental / Physical** | Prolonged bed rest, Weightlessness (e.g., astronauts in space) | Loss of normal gravitational adaptation and impaired baroreceptor reflex sensitivity. |

**Mnemonic to remember the causes of Postural Hypotension:**
**"STAND"**
*   **S**ympathectomy / Sympatholytic drugs
*   **T**abes dorsalis (Neurosyphilis)
*   **A**utonomic neuropathy (Severe Diabetes Mellitus)
*   **N**eurodegenerative diseases (Shy-Drager syndrome / Multiple System Atrophy)
*   **D**ecreased gravity adaptation (Astronauts, prolonged bed rest)

**Clinical Features**
Because the body fails to maintain adequate blood pressure against gravity, there is a transient but significant reduction in cerebral blood flow. This inadequate perfusion of the brain manifests as:
*   **Dizziness** or lightheadedness.
*   **Dimness of vision**.
*   **Fainting** or [[Syncope]] (often presenting as postural syncope).

**Management & Physiological Basis of Treatment**
While treatment is primarily dependent on addressing the underlying cause, general strategies for managing neurogenic syncope and postural hypotension include:
*   **Avoidance of triggers:** Preventing dehydration and avoiding sudden postural changes.
*   **Dietary modifications:** Increased dietary salt intake to expand overall [[Blood Volume Measurement|blood volume]].
*   **Pharmacotherapy:** Administration of [[mineralocorticoids]] to promote sodium and water retention, thereby expanding [[Normal maintenance fluid and electrolyte requirements|extracellular fluid volume]] and supporting blood pressure.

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
