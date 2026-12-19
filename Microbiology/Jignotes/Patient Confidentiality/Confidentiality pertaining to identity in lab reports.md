---
status: pending
tags: []
subject: Microbiology
topic: Patient Confidentiality
up: 318
---

### Confidentiality Pertaining to Identity in Lab Reports

**Background and Psychosocial Context**
* Dealing with infectious diseases that carry significant social stigma, such as [[HIV  AIDS|HIV infection]] and [[AIDS]], requires strict adherence to patient confidentiality.
* Because such diseases are life-long and outcomes can be severe or fatal, affected individuals often face significant psychosocial issues, including the fear of being discriminated against or socially outcast.
* Due to these moral, ethical, and legal implications, standard practices in the microbiology laboratory must adapt to protect the identity of the patient.

**The 3Cs of Sensitive Testing**
Before performing and reporting any sensitive laboratory test, healthcare workers and laboratory personnel must strictly maintain the following three principles (the "3Cs"):

| Principle | Description |
| :--- | :--- |
| **[[Consent]]** | Written informed consent must be obtained from the patient prior to conducting the test. The patient must be fully explained the nature of the test being performed. |
| **Confidentiality** | The privacy of the test result must be absolutely protected to prevent unwarranted disclosure of the patient's status. |
| **Counselling** | Pre-test and post-test counselling must be provided to motivate the individual, induce behavioral change, and help them comfortably disclose the status to their spouse or family. |

*Mnemonic:* Remember the **3Cs** for handling sensitive patient testing: **C**onsent, **C**onfidentiality, and **C**ounselling.

**Formatting the Laboratory Report**
To maintain strict confidentiality, the actual report form released by the laboratory must omit specific identifiers and trigger words that could compromise the patient's identity or reveal their disease status to unauthorized individuals. 

*   **Omission of Identity:** The actual patient name must **not** be written on the report form. 
*   **Omission of Diagnosis Terminology:** Explicit terms indicating the disease state, such as "HIV positive", should **not** be written on the document. 

> [!warning] Diagram Alert
> Flowchart showing the blinded/coded pathway of generating a laboratory report using unique patient identification numbers instead of names to ensure absolute confidentiality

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
