---
status: pending
tags: []
subject: Community Medicine
topic: OCCUPATIONAL HEALTH
up: 359
---

# Define Ergonomics. Discuss the importance of preplacement examination with suitable example

### Ergonomics

The term **Ergonomics** is derived from the Greek words *'Ergon'* meaning **work** and *'Nomos'* meaning **law**.

*   **Definition:** It is defined as the application of scientific information concerning objects, systems, and the environment for human use. In simple terms, it means **"Fitting the job to the worker"**.
*   **Objective:** The main object of [[Community Medicine/Jignotes/OCCUPATIONAL HEALTH/Ergonomics]] is to achieve the best mutual adjustment of man and his work for the improvement of human efficiency and well-being.
*   **Scope:** It involves designing machines, tools, equipment, manufacturing processes, the layout of workspaces, and the environment to suit the physiological and psychological capabilities of the worker.

> [!warning] Diagram Alert
> A flow chart depicting the interaction between "Man", "Machine", and "Environment" to achieve "Productivity" and "Safety"

---

### Pre-placement Examination

The [[Pre-placement Examination]] (formerly known as pre-employment examination) is the **foundation** of an efficient occupational health service. It is conducted at the time of employment before the worker actually starts the job.

**Components:**
1.  Worker's medical, family, occupational, and social history.
2.  Thorough physical examination.
3.  Biological and radiological examinations (e.g., Chest X-ray, ECG, Vision testing, Urine and blood exams).

#### Importance of Pre-placement Examination

The primary purpose is **NOT** to reject a worker, but to ensure safety and efficiency.

1.  **Right Man in the Right Job:** The main aim is to place the worker in a job suited to their physical and mental capacities. This is the practical application of Ergonomics.
2.  **Baseline Data:** It serves as a useful **benchmark** for future comparison. If a worker develops a condition later, the initial record proves whether the disease was pre-existing or occupationally acquired.
3.  **Safety:** It prevents the worker from undertaking hazardous tasks that would endanger their own life or the lives of others.
4.  **Productivity:** A worker who is physically fit for the specific task will have higher efficiency and work output.

> **Mnemonic for Importance: BASE**
> *   **B** - **B**enchmark for future comparison
> *   **A** - **A**djustment of worker to job (Ergonomics)
> *   **S** - **S**afety of worker and co-workers
> *   **E** - **E**fficiency in production

#### Suitable Examples

It is medically risky to employ men suffering from certain diseases in specific occupations. The examination helps filter these high-risk pairings:

| **Condition/Disability** | **Unsuitable Occupation/Hazard** | **Reason/Risk** |
| :--- | :--- | :--- |
| **Color Blindness / Poor Vision** | Driver, Pilot, Railway Signalman | High risk of accidents due to inability to distinguish signals. |
| **Potential Hernia** | Weight lifting, Heavy manual labor | Risk of strangulation or worsening of hernia. |
| **Healed or Active Tuberculosis** | Silica industry (Mining, Pottery, Sandblasting) | High risk of reactivating TB or developing [[Occupational Hazards\|Silico-tuberculosis]]. |
| **Asthma / Dermatitis** | Dyes and Chemical industries | Hypersensitivity can lead to severe allergic reactions or occupational asthma. |
| **Anemia / Hypertension** | Lead industry (Battery manufacturing) | Lead poisoning exacerbates anemia and hypertension. |
| **Kidney / Liver Disease** | Solvents industry | Compromised organs cannot detoxify industrial solvents effectively. |

**Clinical Relevance:**
If a worker with a history of **Epilepsy** is employed as a machine operator or at heights (scaffolding), a seizure during work could be fatal. A pre-placement exam identifies this risk, allowing the worker to be placed in a safer ground-level clerical job instead.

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
