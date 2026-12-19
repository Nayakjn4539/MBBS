---
status: pending
tags: []
subject: Pharmacology
topic: Macrolide And Others
up: 1001
---

# Dalfopristin

### Quinupristin/Dalfopristin (Synercid)

**Dalfopristin** is a protein synthesis inhibitor antibiotic that is almost exclusively used in a fixed-dose synergistic combination with **[[Quinupristin]]**. It is classified as a reserve antimicrobial agent for treating severe, drug-resistant bacterial infections.

#### Formulation and Administration
*   **Composition:** Formulated as a combination of **Quinupristin** (150 mg) and **Dalfopristin** (350 mg), yielding a total of 500 mg per vial.
*   **Trade Name:** Synercid
*   **Route of Administration:** Administered strictly via **intravenous infusion** (i.v.) over 60 minutes.
*   **Standard Dosage:** 7.5 mg/kg every 8-12 hours.

> [!warning] Diagram Alert
> Flowchart demonstrating the synergistic mechanism of action of Quinupristin and Dalfopristin on the bacterial 50S ribosomal subunit to inhibit protein synthesis

#### Antimicrobial Spectrum and Clinical Uses
Quinupristin/Dalfopristin is a reserve drug primarily utilized for **multidrug-resistant nosocomial infections** caused by **gram-positive bacteria**. 

**Target Organisms:**
*   **Methicillin-resistant Staphylococcus aureus** ([[Staphylococcal infections|MRSA]])
*   **Vancomycin-resistant Staphylococcus aureus** (VRSA)
*   **Streptococcus pneumoniae**
*   **Vancomycin-resistant Enterococci** (VRE) 
    * *Crucial Exception:* It is highly effective against *Enterococcus faecium* but is **NOT active** against *Enterococcus faecalis*.

#### Pharmacokinetics
| Parameter | Description |
| :--- | :--- |
| **Metabolism** | Both components are rapidly metabolized in the **liver**. |
| **Half-life (tÂ½)** | 40-50 minutes. |
| **Excretion** | Primarily eliminated via the **faeces**. |
| **Dose Adjustment** | Dose reduction is strictly required in patients with **[[Chronic Liver Disease\|liver disease]]** / **hepatic insufficiency**. |

#### Adverse Effects
The combination is generally reserved for severe infections due to its side effect profile:
1. **Musculoskeletal Toxicity:** Causes significant **myalgia** (muscle pain) and **arthralgia** (joint pain).
2. **Local Reactions:** **Injection site pain**, inflammation, and phlebitis are common during i.v. administration.

#### Drug Interactions
*   **Enzyme Inhibition:** Quinupristin/Dalfopristin is a potent inhibitor of the hepatic cytochrome enzyme **CYP3A4**.
*   **Clinical Consequence:** It can dangerously elevate the plasma concentrations of other drugs metabolized by this specific enzyme pathway (e.g., statins, certain antiarrhythmics), necessitating careful medication review before initiation.

#### Mnemonic
Remember the key features of the drug using the name **SYNERCID**:
*   **S** - **Staphylococcus** (MRSA / VRSA) and **Streptococcus pneumoniae**
*   **Y** - **Y**ikes! Inhibits **CYP3A4**
*   **N** - **N**ot for *Enterococcus faecalis* (only targets *E. faecium*)
*   **E** - Excreted mainly in **faeces**
*   **R** - **R**eserve drug for severe nosocomial infections
*   **C** - **C**ombination therapy (**Quinupristin** + **Dalfopristin**)
*   **I** - **I**.V. Infusion over 60 mins (Causes **injection site pain**)
*   **D** - **D**ose reduction needed in **liver disease** (and causes joint/muscle pain)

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
