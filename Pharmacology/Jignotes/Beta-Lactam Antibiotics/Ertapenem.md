---
status: pending
tags: []
subject: Pharmacology
topic: Beta-Lactam Antibiotics
up: 970
---
# Ertapenem

### Overview of Ertapenem

Ertapenem is a parenterally administered, broad-spectrum antibacterial agent belonging to the Carbapenems class, which is a subgroup of the Beta-Lactam Antibiotics. While it shares the core beta-lactam mechanism of action, it possesses unique pharmacokinetic properties and specific clinical indications that distinguish it from other carbapenems like [[Imipenem]] and [[Meropenem]].

> [!warning] Diagram Alert
> Flowchart illustrating the spectrum of activity of Ertapenem, highlighting its coverage of ESBL-producing bacteria and its major clinical indications

---

### Mechanism of Action & Antimicrobial Spectrum

Like all Beta-Lactam Antibiotics, Ertapenem acts by inhibiting bacterial cell wall synthesis. It binds to specific penicillin-binding proteins (PBPs) located inside the bacterial cell wall, inhibiting the cross-linking of peptidoglycan chains, ultimately leading to bacterial cell death.

**Key Antimicrobial Coverage:**
*   Highly effective against Extended-Spectrum Beta-Lactamase (ESBL) producing gram-negative bacteria.
*   Provides robust coverage against various anaerobes. 
*   *Note:* Although it is a broad-spectrum antibiotic, its overall clinical spectrum is considered somewhat more limited in range compared to other Carbapenems.

---

### Pharmacokinetics and Administration

Ertapenem possesses a highly favorable pharmacokinetic profile that heavily dictates its clinical utility, primarily marked by its extended half-life.

| Pharmacokinetic Parameter | Characteristics |
| :--- | :--- |
| **Half-Life (t½)** | Approximately **4 hours** (significantly longer than other carbapenems). |
| **Dosing Frequency** | Allows for a **single daily intravenous infusion**, making it highly convenient for both inpatient and outpatient parenteral therapy. |
| **Route of Elimination** | Excreted primarily unchanged in the urine. |
| **Route of Administration**| Must be administered parenterally (Not orally active). |

**Standard Dosage:**
*   **Dose:** 1.0 g infused intravenously (i.v.) over 60 minutes.
*   **Frequency:** Once daily.
*   **Duration:** Typically 7–14 days depending on the severity and type of infection.
*   **Brand Names:** *ERTACRIT*, *ZIVATOR* (Available as 1.0 g per vial for reconstitution).

---

### Clinical Indications

Because of its specific coverage and once-daily dosing, Ertapenem is frequently utilized for severe community-acquired infections or specific resistant pathogens:

1.  **Skin and skin structure infections**: Especially those caused by resistant organisms.
2.  **Diabetic foot infection**: Specifically indicated for cases *without* osteomyelitis.
3.  **Community-Acquired Pneumonia (CAP)**: Used for severe cases or when resistant pathogens are suspected.
4.  **Complicated Urinary Tract Infections (UTI)**.
5.  **Intraabdominal infections**.
6.  **Pelvic infections** and **gynaecological infections**.
7.  **Surgical Prophylaxis**: Specifically used to prevent infections following colorectal surgery.

---

### Adverse Effects

Ertapenem is generally well-tolerated, but like all antibiotics, it carries a risk of specific adverse drug reactions. 

*   **Neurological Effects:** Headache, confusion. 
    *   *Crucial Distinction:* While carbapenems carry a class risk of lowering the seizure threshold, Ertapenem is **less likely to precipitate [[seizures]]** compared to Imipenem.
*   **Gastrointestinal Effects:** [[Diarrhoea]].
*   **Local Reactions:** [[Thrombophlebitis]] at the site of the injected vein.

---

### 🧠 Mnemonic: ERTA-penem

To easily remember the defining features of Ertapenem, think of **ERTA**:

*   **E** - **Extended-Spectrum Beta-Lactamase (ESBL)** coverage
*   **R** - **Route**: Requires IV infusion; **Renal** excretion
*   **T** - **Time-saving**: Long half-life allows for once-daily dosing
*   **A** - **Abdominal & Appendage infections**: Used for intraabdominal infections and diabetic foot infection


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
