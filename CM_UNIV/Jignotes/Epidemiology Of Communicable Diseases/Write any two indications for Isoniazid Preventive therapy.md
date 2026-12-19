---
status: pending
tags: []
subject: Community medicine
topic: Epidemiology Of Communicable Diseases
up: 181
---

# Write any two indications for Isoniazid Preventive therapy

### **Indications for Isoniazid Preventive Therapy (IPT)**

Although only two are asked, here is the complete, exam-ready list of the primary indications for Isoniazid (INH) Preventive Therapy in Tuberculosis (TB) control:

1.  **Asymptomatic Child Contacts:** All asymptomatic close household contacts **<u>under 6 years of age</u>** of a smear-positive pulmonary TB case. This must be given irrespective of their prior BCG vaccination or nutritional status, but *only after* active TB disease has been firmly ruled out.
2.  **People Living with HIV (PLHIV):** IPT is globally recommended to prevent incident TB among HIV-infected individuals. It is specifically indicated for HIV-infected children who have had known exposure to an infectious TB case or who are Tuberculin Skin Test (TST) positive (<u>></u>5 mm induration) without active disease. 
3.  **Children on Immunosuppressive Therapy:** All TST-positive children who are currently receiving immunosuppressive treatments (e.g., children suffering from nephrotic syndrome, acute leukemia, etc.).
4.  **Newborns of TB-Infected Mothers:** Any child born to a mother who was diagnosed with active TB during her pregnancy must receive INH prophylaxis for 6 months, provided congenital TB has been explicitly ruled out.

---

### **💡 Mnemonic to Remember IPT Indications**

To remember who needs Isoniazid prophylaxis, just remember to protect their **"CHIN"**!

*   **C** - **<u>C</u>**ontacts (Asymptomatic household contacts under 6 years of age)
*   **H** - **<u>H</u>**IV-infected individuals (PLHIV)
*   **I** - **<u>I</u>**mmunosuppressed children (TST positive)
*   **N** - **<u>N</u>**ewborns of mothers with active TB during pregnancy

---

### **🩺 Clinical Relevance**

*   **Mechanism of Protection:** Isoniazid is currently the most effective bactericidal anti-TB drug available for prophylaxis. It serves a dual purpose: it protects against the *reactivation* of latent TB into active disease and prevents *re-infection* in susceptible persons exposed to open TB cases.
*   **Resistance Concerns:** Providing IPT, particularly to people living with HIV, **does not** increase the risk of developing INH-resistant TB later on. Therefore, the fear of developing drug resistance should never be a barrier to providing IPT to eligible patients.
*   **Dosage:** The recommended dose of INH for chemoprophylaxis in children is **10 mg/kg/day** administered daily for 6 months.

> [!warning] Diagram Alert
> A clinical decision flowchart showing the screening pathway for Isoniazid Preventive Therapy, branching by patient category (Under-6 contacts, PLHIV, Immunosuppressed, Newborns), leading to the rule-out of active TB and the commencement of the 6-month INH regimen.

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
