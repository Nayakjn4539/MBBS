---
status: pending
tags: []
subject: Community medicine
topic: Aetcom
up: 644
---

# Define fiduciary duty. Give examples of boundary crossing

*Please note: The explicit definitions of fiduciary duty and the exact terms "boundary crossing" and "boundary violation" are derived from standard medical ethics (AETCOM) literature outside the provided text, and you may want to independently verify this information. The examples of boundary violations, however, are strictly based on the professional misconduct guidelines detailed in the provided materials.*

### **Fiduciary Duty in the Doctor-Patient Relationship**

**Fiduciary duty** refers to the legal and ethical obligation of a physician to act primarily in the best interest of their patient, placing the patient's welfare above the physician's own personal or financial interests. It is built entirely on trust and confidence. 

The doctor-patient relationship is one where complex social factors are implicated. A patient comes unbidden to a doctor and enters voluntarily into a contract, agreeing to follow the doctor's advice. Because the doctor possesses technical superiority, advanced knowledge, and skill, they naturally exercise an authoritative role over the patient. This inherent power imbalance is exactly why a fiduciary duty is legally and morally required to prevent exploitation.

---

### **Boundary Crossing vs. Boundary Violation**

In the context of the doctor-patient relationship, boundaries establish the safe space where professional care occurs. 

> [!warning] Diagram Alert
> Flowchart showing the spectrum of the doctor-patient relationship: Strict Professional Boundaries ➔ Boundary Crossing (Benign) ➔ Boundary Violation (Exploitative/Harmful)

| Feature | **Boundary Crossing** | **Boundary Violation** |
| :--- | :--- | :--- |
| **Definition** | A benign, non-exploitative deviation from traditional therapeutic boundaries. | A harmful, exploitative breach of professional boundaries. |
| **Impact on Patient** | Often harmless; may even enhance the therapeutic alliance. | Extremely harmful; exploits the patient's vulnerability and trust. |
| **Examples** | • Accepting a small, inexpensive token of appreciation (e.g., a thank-you card). <br>• A comforting pat on the back for a grieving patient. | • See the detailed list below under "Professional Misconduct". |

---

### **Examples of Boundary Violations (Professional Misconduct)**

Under the **MCI Act 1956**, major boundary violations and instances of professional misconduct (infamous conducts) include the following unethical practices:

1. **<u>Sexual & Interpersonal Exploitation</u>**: 
   * Committing **adultery or improper conduct** with a patient.
2. **<u>Breach of Confidentiality</u>**: 
   * **Disclosing the secrets** of a patient without their permission, unless required by a court of law, in cases of notifiable diseases, or where there is a serious risk to the community.
   * Publishing photographs or case reports of patients without written permission.
3. **<u>Financial & Professional Exploitation</u>**:
   * Using **touts or agents** for procuring patients.
   * Claiming to be a specialist without having a special qualification in that branch.
   * Issuing certificates of efficiency in modern medicine to unqualified/non-medical persons.
4. **<u>Clinical Violations & Lack of Consent</u>**:
   * Undertaking procedures like *in-vitro* fertilization (IVF) or artificial insemination without the informed consent of the female patient, her spouse, and the donor.
   * Performing or enabling an unqualified person to perform an abortion or illegal operation lacking medical/surgical indications.
   * Violating ICMR guidelines in clinical drug trials involving human volunteers.
5. **<u>Administrative Violations</u>**:
   * Non-maintenance of medical records (for 3 years) and **refusing to provide medical records** to the patient within 72 hours of request.

---

### **Mnemonic to Remember Boundary Violations**
To easily recall the examples of boundary violations and professional misconduct under the MCI Act, remember the funny mnemonic **"BAD DOCTOR"**:

*   **B** - **B**reach of secrets (disclosing patient secrets)
*   **A** - **A**dultery or improper conduct with a patient
*   **D** - **D**oing illegal operations or abortions
*   **D** - **D**isplaying unusually large signboards/unethical advertising
*   **O** - **O**btaining patients via touts or agents
*   **C** - **C**ertificates issued falsely to unqualified persons
*   **T** - **T**rials violating ICMR guidelines
*   **O** - **O**mitting written informed consent (e.g., in IVF)
*   **R** - **R**efusing to provide medical records within 72 hours

---

### **Clinical Relevance**
Maintaining strict boundaries and fulfilling the fiduciary duty is crucial in clinical practice. The patient enters into an emotional and intellectual communication plane with the physician. If a physician uses their "authoritative role" to commit boundary violations (such as financial or sexual exploitation), it irreparably damages the therapeutic alliance, violates the Consumer Protection Act (COPRA), and destroys the community's trust in the healthcare system.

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
