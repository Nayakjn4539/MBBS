---
status: pending
tags: []
subject: Community medicine
topic: Occupational Health
up: 536
---

# What do you mean by Preplacement examination of workers

### **Pre-placement Examination in Occupational Health**

**Definition**
A pre-placement examination is the comprehensive medical evaluation of a worker conducted at the time of employment, *prior* to assigning them a specific job. It is considered the foundation of an efficient occupational health service.

**Core Principle**
The central philosophy behind this examination is **Ergonomics**—which simply means *"fitting the right man to the right job"*. 

**Key Epidemiological Characteristics**
*   **Timing:** Done *before* placing a person in a job.
*   **Frequency:** Performed only *once* per employment.
*   **Level of Prevention:** It falls under the **Primary level of prevention**.

---

#### **Objectives and Purpose**
1.  **Job Adaptation:** To adapt the job to the worker and the worker to the job, ensuring that a fresh recruit is given a role suited to their physical and mental abilities.
2.  **Efficiency & Safety:** To allow the worker to perform their duties efficiently without detriment to their own health or safety, thereby decreasing workplace accidents. 
3.  **Baseline Benchmarking:** It serves as a highly useful benchmark/baseline record for future comparisons and subsequent epidemiological studies.
4.  **Job Satisfaction:** Placing a worker in a medically fit role enhances job satisfaction and maximizes overall output.

---

#### **Components of the Examination**
A standard pre-placement examination is not a simple check-up. It involves a rigorous workup:
*   **Detailed History Taking:** Eliciting the worker's medical, family, occupational, and social history.
*   **Thorough Physical Examination:** A complete head-to-toe clinical assessment.
*   **Battery of Investigations:** 
    *   <u>Radiological:</u> Chest X-ray.
    *   <u>Biological & Physiological:</u> Blood tests, urine examination, Electrocardiogram (ECG), and vision testing.
    *   <u>Specific Tests:</u> Tailored tests to rule out diseases endemic to the area of work.

---

### **Mnemonics**
To easily recall the core concepts and components of a Pre-placement Examination, use the mnemonic **"RIGHT"**:
*   **R** - **R**ecord baseline data (Acts as a benchmark for the future)
*   **I** - **I**nvestigations are mandatory (X-ray, ECG, Blood, Urine)
*   **G** - **G**ather detailed history (Medical, social, occupational)
*   **H** - **H**ealth protection (Falls under Primary Prevention)
*   **T** - **T**he *Right man for the Right job* (Core principle of Ergonomics)

---

### **Clinical Relevance: Job Assignment Contraindications**
An essential part of the pre-placement examination is identifying pre-existing conditions that make certain occupational hazards exponentially more dangerous. Based on the examination, workers with specific ailments must *not* be placed in corresponding hazardous environments. 

| **Occupational Hazard** | **Undesirable Pre-existing Conditions (Contraindications for placement)** |
| :--- | :--- |
| **Lead exposure** | Anaemia, Hypertension, Nephritis, Peptic ulcer |
| **Dyes** | Asthma, Precancerous lesions, Skin, bladder, and kidney diseases |
| **Solvents** | Liver and kidney disease, Dermatitis, Alcoholism |
| **Silica dust** | Active or healed pulmonary tuberculosis, Chronic lung diseases |
| **Radium and X-rays** | Any blood disease, signs of general ill-health |
| **Heavy Manual Labor (Weight lifting)** | Potential or existing Hernia |
| **Driving / Transport** | Colour blindness, Poor visual acuity |

*Funny Mnemonic for Lead Contraindications:*
Think of Lead (Pb) as a heavy, stressful metal. If you work with Lead, **"A**lways **H**ate **N**asty **P**lumbism!"
*   **A** - **A**naemia
*   **H** - **H**ypertension
*   **N** - **N**ephritis
*   **P** - **P**eptic ulcer

---

> [!warning] Diagram Alert
> A flowchart illustrating the Pre-placement Examination process. Top box: "New Recruit arrives". Three branching arrows below it pointing to: "Detailed History (Medical/Occupational/Social)", "Thorough Physical Exam", and "Investigations (ECG, X-Ray, Blood/Urine)". These three boxes converge down into a decision diamond: "Is the worker medically fit for the proposed hazard?". Two arrows exit the diamond. The 'Yes' arrow leads to a green box: "Assign to specific job (Primary Prevention)". The 'No' arrow leads to a red box: "Reject from specific hazard & re-assign to safe alternative (Ergonomics)".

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
