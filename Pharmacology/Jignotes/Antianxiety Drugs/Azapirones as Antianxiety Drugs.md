---
status: pending
tags: []
subject: Pharmacology
topic: Antianxiety Drugs
up: 526
---

# Azapirones as Antianxiety Drugs

### **Overview**
Azapirones are a distinct class of nonbenzodiazepine antianxiety drugs (anxiolytics) that are devoid of the typical central nervous system depressant effects seen with older agents.
*   **Examples:** Buspirone (prototype), Gepirone, and Ipsapirone.

### **Mechanism of Action**
The mode of action of azapirones is fundamentally different from traditional anxiolytics like [[benzodiazepines]]:
*   **Primary Target:** They act primarily as partial agonists at presynaptic 5-HT1A receptors, which leads to a decreased release of [[serotonin]] in the [[central nervous system]].
*   **Secondary Targets:** They also display affinity for D2 dopamine receptors (where they act as antagonists) and 5-HT2A serotonin receptors.
*   **GABA System:** Importantly, they do not interfere with GABAergic transmission or directly affect the GABAA receptors.

### **Pharmacokinetics**
*   **Absorption:** Rapidly absorbed following oral administration.
*   **Bioavailability:** Very low (< 5%) due to extensive first-pass metabolism in the liver.
*   **Metabolism & Excretion:** Metabolized into an active metabolite and excreted via both urine and feces.
*   **Half-life (tÂ½):** Approximately 2 to 3.5 hours.

### **Clinical Uses**
*   **Generalized Anxiety Disorder (GAD):** Buspirone is primarily indicated for the chronic treatment of mild to moderate generalized anxiety disorder. 
*   **Delayed Efficacy:** It has a remarkably slow onset of action, typically requiring 2 to 6 weeks of continuous therapy to demonstrate full anxiolytic efficacy.
*   **Not for Acute Anxiety:** Because of its delayed onset, it is *ineffective* for short-term, "as-needed" (PRN) use, or for acute anxiety states such as panic attacks.

### **Adverse Effects & Drug Interactions**
Azapirones are generally well-tolerated with a low frequency of adverse effects.
*   **Common Side Effects:** Dizziness, nausea, headache, nervousness, light-headedness, and abdominal discomfort.
*   **Lack of CNS Depression:** They lack significant sedative, hypnotic, or cognitive-impairing effects. Furthermore, they do *not* potentiate the CNS depression caused by alcohol or other CNS depressants.
*   **Drug Interactions:** Co-administration with monoamine oxidase inhibitors (MAOIs) can cause an elevation in [[blood pressure]].
*   **Caution:** Although patients usually remain alert, those operating heavy machinery or driving motor vehicles should still be advised with caution.

### **Comparison: Azapirones vs. Benzodiazepines**
To understand the unique profile of azapirones, it is best to compare the prototype Buspirone with Benzodiazepines.

| Feature | Buspirone (Azapirones) | Benzodiazepines |
| :--- | :--- | :--- |
| **Primary Receptor** | 5-HT1A receptors, D2 dopamine receptors | GABAA receptors |
| **Onset of Action** | Delayed (2-6 weeks) | Quick / Immediate |
| **Sedation** | Minimal to none | Yes |
| **Muscle Relaxant Effect** | No | Yes |
| **Anticonvulsant Effect** | No | Yes |
| **Tolerance** | Unlikely | Can develop over time |
| **Dependence & Abuse Liability**| Unlikely (safe for elderly and those with abuse history) | High potential |
| **Efficacy in Panic Attacks** | Not effective | Highly effective |

> **Mnemonic:** 
> Think of **BUS**pirone like waiting for a city **BUS**: 
> It takes a while to arrive (**delayed onset** of 2-6 weeks), but it's a very safe ride (no **sedation**, no **dependence**, no **muscle relaxant** or **anticonvulsant** effects).

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
