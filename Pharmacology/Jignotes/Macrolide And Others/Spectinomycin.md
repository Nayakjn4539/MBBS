---
status: pending
tags: []
subject: Pharmacology
topic: Macrolide And Others
up: 999
---

# Spectinomycin

> [!warning] Diagram Alert
> diagram showing the binding of spectinomycin to the 30s bacterial ribosomal subunit to halt protein synthesis

**Mechanism of Action**
*   **Target:** Spectinomycin selectively binds to the **30S ribosomal subunit** of the bacterial ribosome.
*   **Action:** It acts as a protein synthesis inhibitor by interfering with the translation of [[Transcription|messenger RNA]] (mRNA) into essential proteins. 
*   **Effect:** Unlike the closely related aminoglycoside antibiotics which are bactericidal, spectinomycin is strictly **bacteriostatic** (it inhibits bacterial growth and replication but does not directly kill the pathogen).

**Antibacterial Spectrum**
*   Demonstrates targeted activity predominantly against **Gram-negative bacteria**.
*   Highly specific and potent against **[[Neisseria gonorrhoeae]]** (the causative agent of [[gonorrhea]]).

**Pharmacokinetics & Dosage**
| Pharmacokinetic Parameter | Description |
| :--- | :--- |
| **Route of Administration** | Administered via deep **intramuscular injection** (IM). |
| **Standard Dosage** | Typically given as a **2 g single dose**. |

**Clinical Indications**
*   **[[Gonococcal Infections]]:** Spectinomycin is primarily reserved as a specialized, alternative therapy for the treatment of uncomplicated gonorrhea in patients who have a documented, severe hypersensitivity or allergy to **beta-lactam antibiotics** (e.g., [[penicillins]] or cephalosporins like ceftriaxone). 

**Adverse Effects**
Spectinomycin is generally well tolerated as a single-dose therapy, but patients may experience:
*   **Injection site reactions:** Pain, soreness, and induration at the site of the intramuscular injection.
*   Mild systemic symptoms: Fever, chills, or nausea.

***

### 🧠 Mnemonic for Spectinomycin

Remember **SPEC**tinomycin for **SPEC**ific situations:
*   **S** - **Sexually transmitted infections** (Specific for Gonorrhea)
*   **P** - **Penicillin allergy** (Used when patients are allergic to beta-lactam antibiotics)
*   **E** - **Eighty** minus 50 = **30S ribosomal subunit** (Target site for protein synthesis inhibition)
*   **C** - **Cheek** injection (Administered as a 2 g single intramuscular injection in the gluteal muscle)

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
