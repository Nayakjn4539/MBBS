---
status: pending
tags: []
subject: Pharmacology
topic: Antiepileptics
up: 424
---

# Perampanel

### Mechanism of Action
Perampanel is a first-in-class, selective, non-competitive AMPA receptor antagonist. 
*   **Target:** It targets the AMPA receptor (α-amino-3-hydroxy-5-methyl-4-isoxazolepropionic acid receptor), which is an ionotropic glutamate receptor located on the post-synaptic membrane.
*   **Effect on Neurons:** By blocking this receptor, it reduces fast excitatory signaling mediated by the excitatory neurotransmitter glutamate.
*   **Difference from NMDA antagonists:** While NMDA antagonists only shorten the duration of repetitive neuronal discharges, AMPA receptor antagonists like perampanel completely prevent repetitive neuronal firing.
*   **Seizure Control:** It has a much greater inhibitory effect on seizure propagation (the spread of abnormal electrical activity) than it does on seizure initiation.

> [!warning] Diagram Alert
> mechanism of action of perampanel acting as a noncompetitive antagonist at the post-synaptic AMPA glutamate receptor, showing blockage of sodium influx and reduced excitatory post-synaptic potential

### Pharmacokinetics
*   Perampanel possesses a notably long half-life.
*   This extended half-life is clinically advantageous as it enables **once-daily dosing**, which greatly improves patient compliance. 

### Clinical Indications
Perampanel is primarily used as an adjunctive treatment (add-on therapy). It is approved for the management of:
*   Focal seizures (including refractory partial seizures).
*   Generalized tonic-clonic seizures (GTCS).

### Adverse Effects and Warnings
The most notable and heavily tested side effect profile of perampanel revolves around its severe neuropsychiatric effects. 
*   **Black Box Warning:** It carries a strict warning for severe psychiatric reactions and behavioral reactions.
*   **Specific Symptoms:** Patients may exhibit extreme aggression, hostility, irritability, anger, and alarming homicidal ideation. 
*   Close monitoring of the patient's mood and behavior is mandatory upon initiation and dosage titration.

### Mnemonic for Perampanel
To remember the high-yield facts for your exams, use the mnemonic **PANEL**:

| Letter | Association | Explanation |
| :--- | :--- | :--- |
| **P** | **P**sychiatric reactions | Boxed warning for aggression, anger, and homicidal ideation. |
| **A** | **A**MPA receptor antagonist | Selective, non-competitive blocker of the AMPA receptor. |
| **N** | **N**ot a monotherapy | Used as an adjunctive treatment for focal and GTCS. |
| **E** | **E**xcitatory spread blocked | Prevents seizure propagation and repetitive neuronal firing. |
| **L** | **L**ong half-life | Allows for convenient once-daily dosing. |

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
