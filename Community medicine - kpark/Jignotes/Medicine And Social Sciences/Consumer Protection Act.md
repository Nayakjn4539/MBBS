---
status: pending
tags: []
subject: Community medicine - kpark
topic: Medicine And Social Sciences
up: 140.03
Date: 2026-05-13
Time: 01:53
video link:
---
# **Consumer Protection Act (COPRA), 1986**

The **Consumer Protection Act (COPRA)** of 1986 is a comprehensive piece of legislation enacted by the Indian Parliament to provide a forum for the speedy, efficacious, and economic redressal of consumer grievances, including those against medical services.

### **Why was it needed in Healthcare?**

- **Alternative to Civil Courts**: Traditionally, aggrieved patients had to approach civil courts, which involved heavy court fees and long, delayed verdicts.
- **Quick Redressal**: COPRA mandates that decisions should ideally be taken within **3 to 6 months**.
- **No Court Fees & Self-Representation**: A person can plead their own case without hiring an advocate, and there is no court fee required.

---

### **The Six Rights of the Consumer**

COPRA formally recognizes six fundamental rights of a consumer:

1. Right to **S**afety
2. Right to be **I**nformed
3. Right to **C**hoose
4. Right to be **H**eard
5. Right to seek **R**edressal
6. Right to consumer **E**ducation

> **Mnemonic to remember the 6 Consumer Rights:** **"S-I-C-H-R-E"** $\rightarrow$ ***S***ir ***I***s ***C***atching ***H***uge ***R***ed ***E***lephants! (_Safety, Informed, Choose, Heard, Redressal, Education_)

---

### **Consumer Dispute Redressal Agencies (Monetary Limits)**

If a patient or their relatives feel there has been medical negligence, they can file a complaint containing case details, an expert opinion or certificate from a doctor of the concerned specialty, and the compensation demanded. The tier of the court depends on the compensation claimed:

- **District Consumer Court / Forum**: Compensation claims up to **Rs. 20 Lakhs**.
- **State Commission**: Compensation claims from **Rs. 20 Lakhs to Rs. 1 Crore**.
- **National Commission**: Compensation claims **above Rs. 1 Crore**.

---

### **Applicability to the Medical Profession (Landmark Judgment)**

The inclusion of medical services under COPRA was cemented by the landmark Supreme Court judgment in the case of **Indian Medical Association vs. VP Shantha and others** (November 13, 1995).

**Key Rulings on Applicability:**

- **Covered under the Act**:
    - Services rendered by a medical practitioner under a _contract for service_ (exercising professional skill and discretion rather than just obeying master-servant orders).
    - Hospitals and nursing homes where all or some patients pay charges. Here, even the patients receiving _free_ services are considered consumers under the Act.
    - Services covered by a medical insurance policy or where medical expenses are borne by an employer.
- **NOT Covered under the Act**:
    - Services rendered _totally free of charge_ to ALL patients (e.g., Government hospitals, PHCs, dispensaries), even if a token registration fee is paid.
    - Services rendered under a _contract of personal service_ (a pure master-servant relationship).
    - Charitable dispensaries offering free service to everyone.

---

### **Rights of the Patient**

As consumers of healthcare, patients have specific rights that doctors and hospitals must respect:

1. **Right to Information**: On healthcare services, diagnosis, and available treatments.
2. **Right to Know**: Information about the professionals involved in their care.
3. **Right to Safety**: Protection from errors and malpractice.
4. **Right to Confidentiality**: Ensuring privacy during treatment.
5. **Right to Emergency Care**: Prompt treatment in emergencies without denial.
6. **Right to Medical Records**: Getting copies of their medical records.
7. **Right to Informed Consent**: Prior to specific treatments or tests.
8. **Right to Refuse**: The choice to refuse participation in human experimentation and research.
9. **Right to Rules**: Being informed about hospital rules and regulations applicable to them.
10. **Right to Second Opinion**: To choose and seek a second opinion regarding the disease.
11. **Right to Complain**: To seek redressal and have compensation within a reasonably short time.

> **Clinical Relevance** Understanding COPRA is vital for every practicing physician. To prevent being successfully sued for medical negligence under COPRA, a doctor must strictly adhere to standard treatment protocols, maintain thorough and legible medical records, obtain proper written _informed consent_ before procedures, and ensure transparent communication with patients and their families regarding prognosis and treatment costs. While the Medical Council of India (MCI) handles ethical jurisdiction (e.g., cancelling a doctor's registration temporarily or permanently), the Consumer Courts have the power to award heavy **monetary compensation** to the aggrieved patient.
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
