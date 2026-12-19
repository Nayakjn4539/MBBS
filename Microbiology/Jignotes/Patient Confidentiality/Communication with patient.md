---
status: pending
tags: []
subject: Microbiology
topic: Patient Confidentiality
up: 319
---

# Communication with patient

### Patient Confidentiality and Communication in Infectious Diseases

The diagnosis of sexually transmitted and life-long infectious diseases, particularly [[HIV  AIDS|HIV/AIDS]], involves profound moral, ethical, legal, and `psychosocial issues. Because the disease has no cure, is invariably fatal, and carries significant social stigma, individuals may fear being discriminated against or socially outcast. Therefore, strict protocols must be adhered to regarding [[patient communication]] and `patient confidentiality`.

#### The 3Cs Protocol

When performing diagnostic tests for highly stigmatized infections like HIV, healthcare professionals must strictly follow the **3Cs protocol** to ensure ethical patient management.

- **[[Consent]]**: `Written consent must be obtained from the patient before the test is performed. The healthcare provider must clearly explain the nature of the test and the implications of the procedure to the patient.
- **Confidentiality**: Maintaining the absolute secrecy of a positive test result is mandatory. To protect the patient's identity and medical status, the patient's name or explicit terms like "HIV positive" must **not** be written on the `report form.
- **Counselling**: Effective communication is critical. `Counselling` must be provided to help the patient cope with the diagnosis, motivate the individual to disclose their status to their spouse or family members, and induce necessary `behavioral changes to prevent further transmission.

> [!warning] Diagram Alert
> flowchart illustrating the 3cs protocol: consent before testing, confidentiality during reporting, and counselling after diagnosis

#### Summary of the 3Cs Protocol

| Component           | Action Required                                                                  | Primary Goal                                                   |
| :------------------ | :------------------------------------------------------------------------------- | :------------------------------------------------------------- |
| **Consent**         | Obtain `written consent` after thoroughly explaining the test.                   | Respect `patient autonomy and ensure complete understanding.   |
| **Confidentiality** | Omit the patient's name and the words "HIV positive" from the `report form`.     | Prevent social stigma and protect `patient privacy.            |
| **Counselling**     | Discuss results, motivate family disclosure, and encourage `behavioral changes`. | Provide psychosocial support and prevent disease transmission. |

**Mnemonic for Patient Communication in HIV Testing:**
Remember the core pillars of communication as the **3 C's**:

- **C**onsent (Ask and explain first)
- **C**onfidentiality (Protect the identity on reports)
- **C**ounselling (Talk, support, and educate)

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
