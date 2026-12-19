---
status: pending
tags: []
subject: Pharmacology
topic: Macrolide And Others
up: 1014
---

# Regimen for Gonorrhea Treatment

### Current Syndromic Management (First-Line Therapy)

Patients presenting with purulent urethral discharge or cervical discharge syndrome are treated empirically for both gonorrhoea and [[Chlamydia Trachomatis|chlamydia]] due to frequent co-infection. The national syndromic management guidelines recommend a dual-drug regimen.

**Treatment KIT 1 (Urethral/Cervical Discharge)**
| Drug Class | Drug Name | Dosage & Route | Purpose |
| :--- | :--- | :--- | :--- |
| **Macrolide** | **[[Azithromycin]]** | 1 g oral, single dose | Targets co-existing Chlamydia trachomatis |
| **[[Cephalosporin]]** (3rd Gen) | **Cefixime** | 400 mg oral, single dose | Targets [[Neisseria gonorrhoeae]] |

*   **Administration:** Ideally administered under Directly Observed Treatment (DOTS) by healthcare personnel to ensure compliance and therapeutic success.
*   **Follow-up Schedule:** 
    *   Males (Urethral discharge): 3rd and 7th day.
    *   Females (Cervical discharge): 7th and 14th day.
*   **Partner Management:** Contact tracing and treatment of partner(s) are essential. Abstinence or use of condoms is strictly advised for at least one week or until symptoms resolve.

> [!warning] Diagram Alert
> Flowchart demonstrating the syndromic management of urethral and cervical discharge, showing the decision tree for using Kit 1 (Azithromycin + Cefixime) for Gonorrhea and Chlamydia.

### Cephalosporin-Based Therapy

Cephalosporins are currently the most reliable class of antimicrobials against Neisseria gonorrhoeae.
*   **3rd Generation Cephalosporins:** 
    *   **[[Antibacterials that Inhibit Cell Wall Synthesis|Ceftriaxone]]:** The preferred **parenteral Drug of Choice (DOC)** for gonorrhoea.
    *   **Cefixime:** The preferred **oral Drug of Choice (DOC)** for gonorrhoea.
*   **5th Generation Cephalosporins:** 
    *   **Ceftaroline:** Has proven efficacy against gonorrhoea, as well as against [[Staphylococcal infections|MRSA]] and [[Enteric Fever|typhoid]].

### Penicillin-Based Regimens

While historical resistance has limited their empirical use, specific high-dose Penicillin regimens remain highly curative for susceptible strains:
*   **[[Amoxicillin]]-[[Clavulanic acid]] Combination:** A single large dose comprising **Amoxicillin** 3 g + **Clavulanic acid** 0.5 g + **Probenecid** 1 g is curative. This regimen is highly effective even against Penicillinase-producing Neisseria gonorrhoeae (PPNG). 
*   **Probenecid** is added to block the renal tubular secretion of the beta-lactam antibiotic, prolonging its high concentration in the blood.

### Historical & Prophylactic Treatments

*   **[[Fluroquinolones|Fluoroquinolones]]:** Historically, a single oral dose of 250 mg **[[Ciprofloxacin]]** was considered curative. However, because extensive [[Enterococcal infections#Antimicrobial Resistance|antimicrobial resistance]] has emerged globally, **Ciprofloxacin** is no longer recommended as a first-line treatment for gonorrhoea.
*   **Prophylaxis:** For prevention of infection before or immediately following a high-risk sexual contact, **[[Ampicillin]]** or **Ceftriaxone** is utilized. 

> **Mnemonic: "A-C Kit for GC"**
> To remember the syndromic management Kit 1 for **G**ono**C**occus:
> **A** = **Azithromycin** (1 g)
> **C** = **Cefixime** (400 mg)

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
