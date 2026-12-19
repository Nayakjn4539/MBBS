---
status: pending
tags: []
subject: Microbiology
topic: Patient Confidentiality
up: 317
---

# Consent

### Context of Patient Confidentiality and Consent
The diagnosis of [[HIV  AIDS|HIV]] and [[AIDS]] involves unique moral, ethical, legal, and psychosocial issues compared to other infectious diseases. Because the disease is life-long, outcomes are often fatal, transmission is mainly through sexual contact, and no cure or vaccine currently exists, individuals infected with HIV face immense social stigma. Patients often develop a fear of being discriminated against and socially outcasted. Therefore, special precautions and ethical guidelines must be strictly adhered to during [[HIV  AIDS\|HIV testing]].

### The 3Cs Framework
To address the psychosocial and ethical challenges of an HIV diagnosis, healthcare providers must follow a specific set of guidelines. 

*Mnemonic:* Remember the **3Cs** of HIV Testing: **C**onsent, **C**onfidentiality, and **C**ounseling.

> [!warning] Diagram Alert
> flowchart showing the step by step process of the 3Cs in hiv testing starting from pre test consent to post test counseling

#### 1. Consent
Before conducting any diagnostic test for HIV, explicit consent must be obtained from the patient.
*   **Format:** Consent must be obtained in a written format.
*   **Patient Education:** The healthcare provider must thoroughly explain the nature of the diagnostic test being performed so the patient understands the process and implications.

#### 2. Confidentiality
Protecting the patient's identity and medical information is a mandatory obligation.
*   **Result Protection:** Maintaining the confidentiality of a positive test result is an absolute must.
*   **Documentation Rules:** To protect privacy, the patient's name should not be written on the report form, nor should the specific phrase "HIV positive" be documented on it. 

#### 3. [[Methods of Communication|Counseling]]
Counseling provides the necessary psychological support and guides the patient's future actions following their HIV status determination.
*   **Post-test Counseling:** If a patient tests positive, proper counseling must be provided.
*   **Disclosure Motivation:** The counselor must motivate the individual to safely disclose their status to their spouse or family members.
*   **Behavioral Change:** Counseling aims to induce a behavioral change in the patient to prevent further transmission of the virus.

### Summary of HIV Testing Ethics

| Ethical Principle | Key Action Required | Primary Goal |
| :--- | :--- | :--- |
| **Consent** | Obtain written permission after explaining the test. | Ensure patient autonomy and understanding. |
| **Confidentiality** | Do not write the patient name or "HIV positive" on reports. | Prevent discrimination and protect patient privacy. |
| **Counseling** | Provide psychosocial support and encourage family disclosure. | Induce behavioral change and manage emotional impact. |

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
