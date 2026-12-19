---
status: pending
tags: []
subject: Pharmacology
topic: Antiviral Drugs
up: 1107
---

# Adefovir Dipivoxil

**Overview**
Adefovir dipivoxil is an orally administered prodrug of adefovir, which is a mono-phosphate analogue of adenosine monophosphate (AMP). It is classified under antiviral drugs and is primarily utilized for the management of hepatic viral infections, specifically [[Hepatitis B|chronic hepatitis B]] (HBV).

---

#### Mechanism of Action
Adefovir dipivoxil exerts its antiviral effects by directly interfering with viral replication:
1. **Activation:** After oral administration, esterases in the intestine and liver cleave the dipivoxil ester to release the active drug during absorption.
2. **Phosphorylation:** Once inside the host cell, it is phosphorylated by cellular kinases into its active form, adefovir diphosphate.
3. **Target Inhibition:** Adefovir diphosphate possesses a high affinity for HBV DNA polymerase (and [[reverse transcriptase]]) compared to host cell [[DNA polymerase]].
4. **Chain Termination:** It competitively inhibits the viral enzyme and gets incorporated into the growing viral DNA strand, which lacks the necessary structural components for further elongation, resulting in definitive chain termination.

> [!warning] Diagram Alert
> Flowchart illustrating the conversion of adefovir dipivoxil to adefovir diphosphate and its subsequent chain termination effect on HBV DNA polymerase

---

#### Pharmacokinetics
*   **Absorption:** Achieves an oral bioavailability of approximately 60% in its active form.
*   **Half-Life:** 
    *   **Plasma Half-Life:** ~7 hours.
    *   **Intracellular Half-Life:** The active diphosphate metabolite has a prolonged intracellular half-life of up to 18 hours, which supports once-daily dosing.
*   **Excretion:** Primarily excreted unchanged by the kidneys. Crucially, dose reduction and adjustment are mandated in patients with renal impairment.

---

#### Therapeutic Uses and Clinical Profile
While it targets both DNA and RNA viruses, its clinical indication is strictly reserved for Hepatitis B virus (HBV).

*   **Indications:**
    *   Used for the treatment of chronic hepatitis B.
    *   Effective in patients presenting with lamivudine-resistant HBV cases.
    *   Employed in patients having concurrent [[HIV  AIDS|HIV infection]].
    *   Requires indefinite treatment duration for patients presenting with cirrhosis.
*   **Clinical Status:** It is *not* considered a first-line drug for HBV. Virologic response is notably slower compared to other agents like [[lamivudine]] and [[tenofovir]], and it is the least active nucleotide analogue against HBV.
*   **Dosage:** Standard adult dose is 10 mg/day. 

---

#### Adverse Effects & Toxicity
At the standard therapeutic dose of 10 mg/day, adefovir dipivoxil is generally well-tolerated.

| System / Category | Adverse Effects |
| :--- | :--- |
| **Renal** | **Nephrotoxicity** (most common major toxicity); impaired [[Renal Function Tests\|renal function]] typically seen at higher doses or in patients with pre-existing renal insufficiency. |
| **Gastrointestinal** | Abdominal pain. |
| **Constitutional/Neurological** | Asthenia (weakness), flu syndrome, headache. |
| **Respiratory** | Sore throat. |
| **Withdrawal Effects** | Abrupt discontinuation of therapy can precipitate severe **hepatitis flares**. |

---

#### Resistance
*   **Viral Resistance:** Resistance to adefovir develops over time, occurring in approximately 30% of patients when used as monotherapy. Due to this high incidence of HBV resistance, it is often relegated to an alternative agent status.

---

#### ðŸ§  Mnemonic for Adefovir Dipivoxil
Remember **ADEFOVIR**:
*   **A**MP analogue (mono-phosphate analogue of adenosine monophosphate)
*   **D**elayed response (slower virologic response than tenofovir)
*   **E**sterases activate it (prodrug cleaved in gut/liver)
*   **F**lares upon withdrawal (severe hepatitis flares)
*   **O**ral bioavailability is ~60%
*   **V**iral DNA polymerase inhibitor
*   **I**mpaired kidneys? Adjust dose! (High risk of Nephrotoxicity)
*   **R**esistance occurs in ~30% on monotherapy

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
