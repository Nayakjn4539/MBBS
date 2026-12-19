---
status: pending
tags: []
subject: Pharmacology
topic: Anticancer Drugs
up: 1316
---

# Rituximab

### Classification and Overview
Rituximab is a targeted anticancer drug classified as a chimeric (murine/human) monoclonal antibody (IgG1). It is primarily directed against the CD20 antigen, a cell-surface marker universally expressed on normal and malignant [[B-lymphocytes]] and plasma cells. 

### Mechanism of Action
The binding of Rituximab to the CD20 antigen triggers the destruction of B cells through three primary synergistic mechanisms:
1. **Antibody-dependent cellular cytotoxicity (ADCC):** The Fc portion of the bound antibody attracts immune effector cells (like [[natural killer cells]] and [[macrophages]]) which lyse the target B cell.
2. **Complement-dependent cytotoxicity (CDC):** The binding activates the complement cascade, leading to the formation of a membrane attack complex that lyses the cell.
3. **Induction of [[Apoptosis]]:** Transmembrane signaling upon CD20 cross-linking directly induces programmed cell death.

> [!warning] Diagram Alert
> Mechanism of action of Rituximab showing its binding to the CD20 receptor on a B cell, leading to ADCC, CDC, and direct apoptosis

### Pharmacokinetics and Administration
* **Route:** Administered via slow intravenous infusion.
* **Dosing Protocol:** Usually given weekly for 4 weeks as a single agent, followed by 6-month maintenance doses. In combination therapy, it is administered every 3-4 weeks.
* **Pharmacodynamic Effect:** Causes a rapid depletion of both circulating and tissue-based [[B cells]] within the first 3 weeks of administration.
* **Recovery:** Sustained B-cell depletion lasts for 6 to 9 months post-treatment, with median B-cell levels returning to normal by roughly 12 months.

### Therapeutic Indications

| Category | Specific Indications | Notes |
| :--- | :--- | :--- |
| **Hematological Malignancies** | [[Non-Hodgkin lymphoma]] (NHL)<br>[[Chronic lymphocytic leukemia]] (CLL)<br>[[Cutaneous B-Cell Lymphomas\|B-cell lymphomas]] | Used as a single agent or in combination with cytotoxic [[Chemotherapy of Multi-bacillary Leprosy\|chemotherapy]]. Significantly improves survival in both initial therapy and relapsed cases. |
| **[[Autoimmune Diseases]]** | [[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis]]<br>[[Multiple sclerosis]] (off-label) | Utilized to diminish autoantibody production by depleting the offending B-cell populations. |

### Combination Chemotherapy Regimen
Rituximab is the foundational biologic in the highly effective **R-CHOP regimen**, which is the gold standard for treating non-Hodgkin lymphoma.

> **Mnemonic for R-CHOP Regimen:**
> * **R** = **Rituximab** (Targets CD20)
> * **C** = **[[Cyclophosphamide]]** (Alkylating agent)
> * **H** = **Hydroxydaunorubicin** / **[[Doxorubicin]]** (Anthracycline antibiotic)
> * **O** = **Oncovin** / **[[Vincristine]]** (Microtubule inhibitor)
> * **P** = **Prednisone** / **[[Prednisolone]]** (Glucocorticoid)

### Adverse Effects and Toxicity Management
Because Rituximab directly modulates the immune system and induces rapid cell lysis, it carries significant side effects.

* **Infusion Reactions:** 
  * **Symptoms:** Chills, [[fever]], [[urticaria]] (rashes), pruritus, [[Common Respiratory symptoms#Dyspnea|dyspnea]], and [[Postural Hypotension|hypotension]].
  * **Severity:** Correlates with the rate of infusion and tumor burden.
  * **Management:** Slow the infusion rate. Administer premedications including antihistamines (e.g., [[diphenhydramine]]) and [[Topical and Systemic Corticosteroids|corticosteroids]] to dampen the reaction.
* **Tumor Lysis Syndrome (TLS):** Rapid destruction of a large number of cancer cells releases intracellular contents, leading to [[Gout and Hyperuricemia|hyperuricemia]] and potential [[Acute renal failure\|renal failure]].
* **Infectious Complications:**
  * Reactivation of Hepatitis B virus (HBV). All patients must be screened for HBV before initiating therapy.
  * Increased risk of [[Progressive multifocal leukoencephalopathy]] (PML), a rare, often fatal viral infection of the [[central nervous system]] caused by the JC virus.
* **Hematological Toxicity:** Late-onset [[neutropenia]] and profound, prolonged depletion of B-lymphocytes.
* **Dermatological:** Severe mucocutaneous skin reactions.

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
