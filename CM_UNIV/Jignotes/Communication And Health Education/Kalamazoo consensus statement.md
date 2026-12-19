---
status: Exam2
tags: []
subject: Community medicine
topic: Communication And Health Education
up: 597
---

# Kalamazoo consensus statement

### **<u>Kalamazoo Consensus Statement in Health Communication</u>**

*(Note: The specific details of the Kalamazoo Consensus Statement are not present in the provided sources, so you may want to independently verify this information. However, it perfectly aligns with the principles of effective two-way health communication, counseling, and doctor-patient relationships emphasized throughout your source materials).*

**1. Core Concept**
The Kalamazoo Consensus Statement is a globally recognized framework that outlines the essential elements of effective, patient-centered physician-patient communication. It shifts the dynamic from a traditional, authoritative approach to a collaborative, democratic (two-way) partnership. 

**2. The Seven Essential Communication Tasks**

| Step | Core Task | Actionable Strategy |
| :--- | :--- | :--- |
| **1** | **<u>B</u>**uild the relationship | Establish rapport, greet the patient warmly, show empathy, and build mutual trust. |
| **2** | **<u>O</u>**pen the discussion | Elicit the patient's primary concerns and set a mutual agenda for the visit. |
| **3** | **<u>G</u>**ather information | Use a mix of open-ended and closed-ended questions to explore the clinical problem. |
| **4** | **<u>U</u>**nderstand patient's perspective | Explore the psychosocial impact of the illness on the patient (their beliefs, fears, and expectations). |
| **5** | **<u>S</u>**hare information | Provide clear, jargon-free medical information using language the patient can easily comprehend. |
| **6** | **<u>R</u>**each agreement | Collaborate on a diagnostic/treatment plan, ensuring the patient's active participation and consent. |
| **7** | **<u>P</u>**rovide closure | Summarize the visit, confirm the agreed-upon plan, ask if there are final questions, and schedule follow-up. |

**Mnemonic for the 7 Tasks:**
> **"<u>B</u>ig <u>O</u>striches <u>G</u>ather <u>U</u>nder <u>S</u>hady <u>R</u>ed <u>P</u>arasols"** 
> *(**B**uild, **O**pen, **G**ather, **U**nderstand, **S**hare, **R**each, **P**rovide)*

**3. Clinical Relevance in Medical Practice**
*   **Enhanced Adherence:** When patients are actively involved in the *Reach agreement* phase, their compliance with dietary changes, medications, and lifestyle modifications drastically improves. 
*   **Diagnostic Accuracy:** Effectively *Gathering information* and *Understanding the patient's perspective* uncovers hidden psychosocial determinants of health that a purely biomedical approach might miss.
*   **Reduced Malpractice Claims:** Building a strong relationship and sharing information transparently minimizes misunderstandings, which are the root cause of most medical grievances and Consumer Protection Act (COPRA) lawsuits.

**4. Integration with Other Communication Models**
While the Kalamazoo framework outlines the *entire* clinical encounter, specific scenarios require specialized public health and clinical tools:
*   **GATHER Approach (Used extensively in Family Planning & Counseling):** 
    *   **G**reet, **A**sk, **T**ell, **H**elp, **E**ducate/Explain, **R**eturn for follow-up.
*   **SPIKES Protocol (Used for Breaking Bad News, e.g., Cancer or HIV diagnosis):** 
    *   **S**etting up the interview, **P**erceptions of the patient, **I**nvitation to explain, **K**nowledge sharing, **E**motions (addressing them with empathy), **S**ummary & Strategy.

> [!warning] Diagram Alert
> A circular flowchart showing the continuous, two-way interactive nature of the 7 Kalamazoo communication tasks between the doctor and the patient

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
