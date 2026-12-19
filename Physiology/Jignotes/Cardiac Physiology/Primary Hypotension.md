---
status: pending
tags: []
subject: Physiology
topic: Cardiac Physiology
up: 200
---

# Primary Hypotension

### Definition and Classification of Hypotension

Hypotension is a pathophysiological state characterized by an abnormally low systemic arterial pressure that leads to inadequate tissue perfusion. It is functionally classified into acute and chronic forms.

*   **Acute Hypotension:** A sudden, rapid drop in [[blood pressure]] often associated with circulatory collapse. Common causes include hemorrhagic shock, [[cardiogenic shock]], anaphylactic shock, and acute vasovagal syncope.
*   **Chronic Hypotension:** A persistent state of low blood pressure. 
    *   **Primary Hypotension:** A chronic, often idiopathic or constitutional state of low blood pressure without a specific, identifiable underlying systemic disease.
    *   **[[Secondary Hypotension]]:** Chronic low blood pressure caused by an identifiable underlying pathology (e.g., [[adrenal insufficiency]], severe [[heart failure]]).

### Postural (Orthostatic) Hypotension
Orthostatic hypotension (or [[postural hypotension]]) is the most common form of hypotension. It occurs when a patient experiences a significant drop in blood pressure upon standing from a supine or sitting position. 

#### Physiological Basis of Postural Adaptation
Normally, transitioning to an upright posture causes blood to pool in the lower extremities due to gravity, reducing [[venous return]] and [[cardiac output]]. This transient drop in blood pressure is immediately sensed by baroreceptors in the carotid sinus and aortic arch.
1.  **Sensory Input:** Decreased stretch on baroreceptors reduces the firing rate of the [[glossopharyngeal nerve]] and vagus nerve to the nucleus tractus solitarius (NTS) in the medulla.
2.  **Central Integration:** The cardioinhibitory center is inhibited, and the vasomotor center (specifically the rostral ventrolateral medulla) is stimulated.
3.  **Motor Output:** This triggers rapid [[Autonomic Nervous System|sympathetic nervous system]] activation and parasympathetic nervous system withdrawal.
4.  **Effector Response:** Increased heart rate, increased myocardial contractility, and systemic vasoconstriction quickly restore arterial pressure.

> [!warning] Diagram Alert
> Schematic representation of the baroreceptor reflex regulating blood pressure during postural changes

#### Pathophysiology of Orthostatic Hypotension
Orthostatic hypotension primarily occurs due to **sympathetic insufficiency** or impaired reflex adaptations to gravity. The system fails to mount an adequate compensatory vasoconstriction and tachycardic response upon standing.

It is clinically subdivided into acute and chronic forms:
*   **Acute Postural Hypotension:** Occurs transiently due to factors like dehydration, hypovolemia, or prolonged bed rest (loss of adaptations to gravity).
*   **Chronic Primary Postural Hypotension:** Often due to idiopathic autonomic failure where the sympathetic nervous system slowly degenerates without other widespread neurological diseases.
*   **Chronic Secondary Postural Hypotension:** Occurs secondary to specific, identifiable systemic diseases or interventions that damage autonomic pathways:
    *   **Multiple System Atrophy (Shy-Drager Syndrome):** A neurodegenerative disorder characterized by the loss of preganglionic autonomic neurons in the spinal cord and brainstem. It leads to severe orthostatic hypotension alongside Parkinsonism and cerebellar ataxia.
    *   **Autonomic Neuropathy:** Seen in diseases affecting peripheral and spinal nerve tracts, such as [[syringomyelia]], [[tabes dorsalis]], subacute combined degeneration of spinal cord, and [[diabetes mellitus]].
    *   **[[General Medicine/Jignotes/Endocrine/Pheochromocytoma]]:** Surprisingly, patients with this catecholamine-secreting tumor can experience postural hypotension. Chronic hypersecretion of [[catecholamines]] leads to down-regulation of [[adrenergic receptors]], blunting the normal baroreceptor response to standing.
    *   **Pharmacological Causes:** Patients receiving sympatholytic drugs (e.g., alpha-blockers, beta-blockers).
    *   **Surgical Causes:** Patients who have undergone a surgical sympathectomy.

### Clinical Features
Due to the failure of the [[Omega-3 Fatty Acid#Cardiovascular System|cardiovascular system]] to maintain adequate cerebral blood flow against gravity, patients with hypotension typically present with:
*   **Dizziness** and **Lightheadedness** upon standing
*   **Dimness of vision**
*   **[[Syncope]]** (fainting or transient loss of consciousness)
*   Generalized weakness and fatigue

### Mnemonic for Causes of Chronic Secondary Postural Hypotension
**"SAD PANS"**
*   **S**hy-Drager syndrome (Multiple System Atrophy)
*   **A**utonomic neuropathy (e.g., diabetes, syringomyelia)
*   **D**rugs (sympatholytic drugs)
*   **P**heochromocytoma (due to receptor down-regulation)
*   **A**nemia/Addison's disease
*   **N**eurological degeneration (tabes dorsalis)
*   **S**ympathectomy (surgical)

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
