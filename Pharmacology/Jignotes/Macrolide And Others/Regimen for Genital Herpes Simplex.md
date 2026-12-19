---
status: pending
tags: []
subject: Pharmacology
topic: Macrolide And Others
up: 1019
---

# Regimen for Genital Herpes Simplex

### Principles of Pharmacotherapy for Genital Herpes

[[Genital herpes]] is a sexually transmitted viral infection primarily caused by [[Herpes simplex virus]] (HSV) types 1 and 2. While antiviral medications do not cure the infection or eradicate the latent virus, they are highly effective at reducing the severity, duration, and frequency of clinical outbreaks. 

The therapeutic approach utilizes three primary oral nucleoside analogues: [[Acyclovir]], [[Valacyclovir]], and [[Famciclovir]]. Systemic oral therapy is significantly more effective than topical treatments for managing genital HSV infection.

> [!warning] Diagram Alert
> Flowchart illustrating the decision tree for treating Genital Herpes Simplex, branching into First Clinical Episode, Episodic Therapy for Recurrences, and Chronic Suppressive Therapy

### Core Antiviral Agents

*   **Acyclovir**: The prototypic antiherpetic agent. It requires frequent daily dosing due to its relatively lower oral bioavailability (~20%) compared to its prodrugs.
*   **Valacyclovir**: An ester prodrug of Acyclovir with significantly improved oral bioavailability (~70%), allowing for less frequent dosing schedules.
*   **Famciclovir**: An ester prodrug of Penciclovir with high oral bioavailability and a prolonged intracellular half-life, making it highly effective for both acute and suppressive therapy.

> **Mnemonic for Genital Herpes Drugs:**
> **VAF** (Viruses Are Frustrating)
> **V** = Valacyclovir
> **A** = Acyclovir
> **F** = Famciclovir

### Clinical Treatment Regimens

Management is divided into three distinct clinical scenarios: the initial primary infection, episodic therapy for recurrent outbreaks, and chronic suppressive therapy for frequent recurrences.

#### 1. First Clinical Episode (Primary Genital Herpes)
The initial outbreak is typically the most severe. Treatment aims to accelerate healing, reduce viral shedding, and minimize systemic symptoms.

*   **Acyclovir**: 200 mg given 5 times a day, OR 400 mg taken TDS (three times daily) for 10 days.
*   **Famciclovir**: 250 mg taken TDS (three times daily) for 5 to 10 days.
*   **Valacyclovir**: 0.5 to 1 g taken BD (twice daily) for 3 to 10 days.

#### 2. Episodic Therapy for Recurrent Genital Herpes
For episodic therapy to be most effective, patients should initiate treatment at the earliest prodromal sign of an outbreak. Patient-initiated therapy significantly reduces healing time and symptom duration.

*   **Acyclovir**: 200 mg given 5 times a day for 5 days, OR 400 mg taken TDS for 5 days. Alternatively, a higher dose of 800 mg taken BD for 5 days can be utilized.
*   **Famciclovir**: 125 mg or 250 mg taken BD for 5 days.
*   **Valacyclovir**: 0.5 to 1 g taken BD for 3 to 5 days.

#### 3. Chronic Suppressive Therapy
Suppressive therapy is indicated for patients with frequent recurrences (generally advocated for patients experiencing > 8 recurrences per year). It reduces the frequency of outbreaks and lowers (though does not completely eliminate) the risk of disease transmission to uninfected sexual partners. Treatment is typically evaluated after 1 year to assess the ongoing need for suppression.

*   **Acyclovir**: 400 mg taken BD for up to 1 year.
*   **Famciclovir**: 250 mg taken BD for up to 1 year.
*   **Valacyclovir**: 0.5 to 1 g taken BD (or OD depending on clinical response).

### Regimen Summary Table

| Clinical Scenario | Drug | Dosage and Frequency | Duration |
| :--- | :--- | :--- | :--- |
| **First Episode** | Acyclovir | 200 mg 5x/day *OR* 400 mg TDS | 10 days |
| | Famciclovir | 250 mg TDS | 5–10 days |
| | Valacyclovir | 0.5–1 g BD | 3–10 days |
| **Recurrent (Episodic)** | Acyclovir | 200 mg 5x/day *OR* 400 mg TDS *OR* 800 mg BD | 5 days |
| | Famciclovir | 125 mg BD *OR* 250 mg BD | 5 days |
| | Valacyclovir | 0.5–1 g BD | 3–10 days |
| **Suppressive Therapy** | Acyclovir | 400 mg BD | Up to 1 year |
| | Famciclovir | 250 mg BD | Up to 1 year |

### Special Clinical Considerations

*   **Immunocompromised Patients**: Patients with compromised immune systems (e.g., those with [[HIV  AIDS|HIV infection]]) generally require higher doses or prolonged courses of therapy. For example, Famciclovir can be escalated to 500 mg BD for suppression of recurrent genital HSV in these patients.
*   **Renal Function**: Clearance of these nucleoside analogues (particularly Acyclovir) is primarily via renal excretion; therefore, appropriate dose reductions are essential in patients with renal impairment to prevent toxicity, such as crystalluria leading to [[Acute renal failure|renal failure]]. 
*   **Transmission Risk**: Patients must be counseled that while chronic suppressive therapy reduces viral shedding and the rate of recurrences, it does not totally prevent transmission of the virus to sexual partners.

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
