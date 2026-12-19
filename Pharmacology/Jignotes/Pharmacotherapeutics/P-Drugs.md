---
status: pending
tags: []
subject: Pharmacology
topic: Pharmacotherapeutics
up: 49
---

# P-Drugs

### Concept of P-Drugs

**P-Drugs**, also known as **Personal drugs** or **Primary drugs**, represent a carefully selected, concise list of medications (typically 40-60) that a physician uses routinely in daily practice. 

*   **Rationale:** The field of [[Principal Cells#Pharmacology|pharmacology]] has grown so extensively that it taxes human memory to remember the details of thousands of available drugs. In daily practice, it is far more practical and safe for a physician to become highly proficient in using a select few primary drugs.
*   **Required Knowledge:** For every **P-drug** on their list, the prescriber must be thoroughly familiar with its dose, formulations, duration of treatment, [[drug interactions]], and precautions.

### Selection Criteria for P-Drugs

When building a list of **P-drugs**, physicians evaluate available options using the **STEP criteria**. 

**Mnemonic:** Remember **STEP** to select the best **P-drug**!
*   **S** - **Safety**
*   **T** - **Tolerability**
*   **E** - **Efficacy**
*   **P** - **Price** (Cost)

| Criteria | Description |
| :--- | :--- |
| **Safety** | The drug must have a favorable risk-benefit ratio with minimal severe **[[Oral Contraceptive Pills#Adverse Effects\|adverse effects]]**. |
| **Tolerability** | The drug should be easily tolerated by the patient, ensuring better **compliance**. |
| **Efficacy** | The drug must be highly effective in achieving the desired **therapeutic objective**. |
| **Price** | The treatment should be cost-effective and affordable for the patient. |

### P-Treatment

For any given illness, the treatment of first choice is known as the **P-treatment**. It is determined by evaluating the **therapeutic objective** against the **safety**, **efficacy**, and cost of the available options.

### Steps for Rational Prescribing using P-Drugs

> [!warning] Diagram Alert
> flowchart showing the step by step process of rational prescribing starting from diagnosis to monitoring the treatment

The application of **P-drugs** follows a structured, logical sequence defined by the **[[World Health Organization#World Health Organization|World Health Organization]]** for good prescribing:

1.  **Establish the Diagnosis:** Accurately define the patient's problem before initiating therapy.
2.  **Specify the Therapeutic objective:** Define what needs to be achieved, such as curing an **[[Hospital Infection Control\|infection]]** or providing palliation in **[[Molecualr Basis of Cancer|cancer]]**.
3.  **Select the P-drug / P-treatment:** Choose the most appropriate drug from your personal list and verify its suitability for the specific patient.
4.  **Start the Treatment:** Write a clear **prescription** with the right **dose** for the right length of time. Caution must be taken to avoid overprescribing or undertreatment.
5.  **Educate the Patient:** Provide relevant information regarding the **medication**, including its **[[Bicarbonate Buffer#Mechanism of Action|mechanism of action]]**, potential **adverse effects**, and explicit dosage instructions. 
6.  **Monitor the Treatment:** Follow up to ensure the treatment was effective, safe, and that the patient had good **compliance**.
    *   *Passive monitoring:* Instructing the patient on what to do if there is **[[Folate#Toxicity|toxicity]]** or no response.
    *   *Active monitoring:* Scheduling follow-up visits to check if the **therapeutic objective** was met.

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
