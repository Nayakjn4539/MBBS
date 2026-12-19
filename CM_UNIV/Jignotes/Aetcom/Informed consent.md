---
status: pending
tags: []
subject: Community medicine
topic: Aetcom
up: 649
---

# Informed consent

# **Informed Consent in Medical Practice and Research**

**Informed consent** is the process by which a patient or research participant voluntarily confirms their willingness to participate in a trial or undergo a specific medical intervention, after having been fully informed of all aspects of the intervention that are relevant to their decision. It is the ultimate expression of individual autonomy and human rights in the modern medical and research landscape.

### **Core Elements of Informed Consent**
To be considered legally and ethically valid, informed consent must fulfill specific criteria. 

**Mnemonic to remember the 5 core elements:** 
👉 **C**ats **D**on't **U**sually **V**alue **C**onsent
1. **<u>C</u>apacity (Competence):** The individual must be of sound mind and legal age to make medical decisions. Minors or lunatics require the written consent of a legal guardian.
2. **<u>D</u>isclosure:** The physician/researcher must disclose all relevant information, including the purpose, procedures, potential dangers, and adverse effects.
3. **<u>U</u>nderstanding:** The patient must fully comprehend the information provided. Using the vernacular (local) language for consent forms is imperative to ensure understanding.
4. **<u>V</u>oluntariness:** The decision must be made freely, without any coercion, inducement, or outside pressure.
5. **<u>C</u>onsent (Authorization):** The actual signing of the document or explicit verbal agreement to proceed.

> [!warning] Diagram Alert
> Flowchart illustrating the sequential process of obtaining Informed Consent: 1. Information Disclosure -> 2. Assessing Patient Comprehension -> 3. Determining Decision-Making Capacity -> 4. Ensuring Voluntariness -> 5. Final Documentation and Signatures

### **Informed Consent in Clinical Practice (Patient Rights)**
*   **Fundamental Right:** Every patient possesses the explicit **Right to informed consent** before undergoing specific treatments, diagnostic tests, and digitalization of medical records.
*   **Right to Refusal:** Patients retain the absolute right to refuse participation in human experimentations, clinical research, or medical interventions at any point.
*   **Special Scenarios:**
    *   *Assisted Reproductive Technology (ART):* Undertaking *in-vitro* fertilization (IVF) or artificial insemination strictly requires the informed consent of the female patient, her spouse, and the donor.
    *   *Medical Termination of Pregnancy (MTP):* The consent of the woman alone is required if she is 18 years or above. If she is a minor (<18 years) or mentally ill, the written consent of her legal guardian is mandatory.

### **Informed Consent in Medical Research and Trials**
Ethical considerations are extremely rigid in intervention studies and clinical trials.
*   **ICMR Guidelines:** The Indian Council of Medical Research dictates the **Principle of voluntariness, informed consent, and community agreement**, meaning subjects must be fully apprised of the research impact and risks.
*   **Full Disclosure:** Participants must be clearly told about the study's objectives, the salient features of the methodology, expected adverse reactions, and whether a placebo effect is involved.
*   **Institutional Ethics Committee (IEC):** Reviewing, approving, and continuously monitoring the methods and materials used for obtaining and documenting informed consent is the primary responsibility of the IEC/Institutional Review Board (IRB).

### **Professional Misconduct (Medical Council of India Act)**
The Medical Council of India (MCI) explicitly outlines actions that constitute *infamous conduct* or professional misconduct. Violating consent protocols can lead to the temporary or permanent erasure of a doctor's name from the medical register.
*   **Not taking written consent** prior to required procedures.
*   Violating existing ICMR guidelines regarding clinical drug trials or research involving patients/volunteers.
*   Performing IVF or artificial insemination without fully informed consent from all involved parties.

### **Checklist for a Valid Informed Consent Document**
| Component | Details Required in the Document |
| :--- | :--- |
| **Purpose & Procedure** | Why the intervention/research is being done and exactly what it entails. |
| **Risks & Discomforts** | Full disclosure of potential adverse reactions, hazards, and side effects. |
| **Alternatives** | Informing the patient of other available, scientifically sound treatment options. |
| **Confidentiality** | Assurance that the identity and medical records of the subject will be kept strictly private. |
| **Right to Withdraw** | Explicit statement that the patient can withdraw their consent at any time without compromising their routine medical care. |

### **Clinical Relevance**
A meticulously obtained informed consent serves a dual purpose. Clinically, it breaks down emotional barriers, bridges the social distance between the doctor and the patient, and establishes a strong foundation of mutual trust. Medicolegally, it acts as the primary shield for physicians against allegations of medical negligence or malpractice under the **Consumer Protection Act (CPA)**, proving that the patient was fully aware of the inherent risks of the treatment.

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
