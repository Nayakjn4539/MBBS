---
status: pending
tags: []
subject: Physiology
topic: Electrocardiography
up: 267
---

# Sick Sinus Syndrome

**Sick Sinus Syndrome** (also known as **Bradycardia-Tachycardia Syndrome** or **Sinus Node Dysfunction**) is a collection of heart rhythm disorders characterized by abnormalities in the sinoatrial node (**SA node**), which is the natural pacemaker of the heart. This dysfunction leads to alternating periods of abnormally slow and fast heart rates.

#### Etiology and Pathophysiology
The fundamental defect lies in the inability of the SA node to generate or transmit appropriate [[Action Potential|action potentials]] to maintain a normal sinus rhythm.

*   **Age and Degeneration:** It is relatively uncommon overall but is most frequently seen in individuals older than 50 years. It typically results from the age-related fibrotic degeneration of the SA node and surrounding atrial tissues.
*   **Genetic Mutations:** Pathological mutations in the **HCN4 gene** have been linked to this condition. This gene encodes the channel responsible for the **funny current** (**if current**) in cardiac pacemaker cells. 
    *   *Mechanism:* The mutation causes marked changes in the voltage dependence of the channel, requiring a much greater degree of hyperpolarization to open. This mimics the inhibitory effect of [[acetylcholine]], delaying spontaneous depolarization and underlying profound [[Abnormal Sinus Rhythms#Sinus Bradycardia|sinus bradycardia]].
*   **Secondary Causes:** Can also be exacerbated or unmasked by cardio-depressant drugs, such as beta blockers.

#### Clinical Presentation & Hemodynamics
Patients often present with symptoms related to impaired hemodynamics and decreased [[cardiac output]].

*   **Profound Bradycardia:** The slow heart rate limits the capacity of the ventricles to fill adequately during prolonged diastole (sometimes restricted by a noncompliant pericardium).
*   **Reduced Cardiac Output:** Because the severely slow heart rate cannot be sufficiently compensated by an increased stroke volume, the overall cardiac output drops substantially.
*   **Symptoms:** This resulting poor systemic and cerebral perfusion frequently leads to fatigue, weakness, [[syncope]] (fainting), and lightheadedness. 

#### Electrocardiographic (ECG) Findings
The electrocardiogram (**ECG**) findings in Sick Sinus Syndrome are highly variable and episodic, primarily reflecting the unpredictable automaticity of the failing SA node. 

> [!warning] Diagram Alert
> ECG tracing showing alternating periods of severe sinus bradycardia, sinus pauses, and sudden episodes of supraventricular tachycardia characteristic of bradycardia-tachycardia syndrome

| ECG Manifestation | Description |
| :--- | :--- |
| **Sinus Bradycardia** | A consistently slow sinus rhythm (typically < 60 beats/min) that is inappropriate for the patient's level of physiological demand. |
| **Tachycardias** | Sudden onset of fast heart rates, often presenting as supraventricular tachycardia or [[atrial fibrillation]]. |
| **Bradycardia-Tachycardia Syndrome** | The hallmark alternating pattern: a burst of [[tachycardia]] that suddenly terminates, followed by a prolonged sinus pause before a slow sinus rhythm finally resumes. |

#### Management and Treatment
Treatment relies on addressing both the fast and slow components of the syndrome to restore adequate tissue perfusion and prevent syncope.

1.  **Medication:** The tachycardic episodes are frequently managed with antiarrhythmic medications or rate-controlling drugs. 
2.  **Artificial Pacemaker:** Because medications used to treat the tachycardia can further suppress the SA node and worsen the [[bradycardia]], the definitive treatment for the marked bradycardic component is the surgical implantation of an **electronic pacemaker**. This device takes over the electrical pacing of the heart to ensure the heart rate does not drop below a safe lower limit.

#### Mnemonic for Sick Sinus Syndrome
To remember the core features and management of Sick Sinus Syndrome, use the mnemonic **SICK**:
*   **S** - **SA node** degeneration (most common in >50 years)
*   **I** - **Intermittent** arrhythmias (alternating bradycardia and tachycardia)
*   **C** - **Cardiac output** decreases (leading to syncope) / **Channel mutation** (HCN4)
*   **K** - **Keep pacing** (Requires an artificial pacemaker for definitive treatment)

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
