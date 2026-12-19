---
status: pending
tags: []
subject: Pharmacology
topic: Macrolide And Others
up: 1000
---
# Quinupristin

### **Quinupristin / [[Dalfopristin]] (Synercid)**

Quinupristin is an antimicrobial agent that functions as a protein synthesis inhibitor. In clinical practice, it is exclusively used in a synergistic fixed-dose combination with dalfopristin to treat severe and highly resistant bacterial infections. 

> [!warning] Diagram Alert
> Flowchart illustrating the inhibition of bacterial protein synthesis by Quinupristin/Dalfopristin on the 50S ribosomal subunit

#### **Formulation and Dosage**
*   **Composition:** Supplied as a combined vial containing **Quinupristin 150 mg + Dalfopristin 350 mg** (totaling 500 mg per vial).
*   **Dose:** 7.5 mg/kg every 8 to 12 hours.
*   **Route of Administration:** Administered strictly via **intravenous infusion** (i.v.) over 60 minutes.

#### **Therapeutic Spectrum and Indications**
This combination is typically deployed as a **reserve drug** for multidrug-resistant [[nosocomial infections]] (hospital-acquired infections) caused specifically by **Gram-positive bacteria**.

*   **Highly Active Against:**
    *   Methicillin-resistant Staphylococcus aureus (**[[Staphylococcal infections|MRSA]]**).
    *   Vancomycin-resistant Staphylococcus aureus (**VRSA**).
    *   Vancomycin-resistant Enterococci (**VRE**).
    *   *Streptococcus pneumoniae*.
*   **Crucial Exception (Exam High-Yield):**
    *   It is **NOT active** against *Enterococcus faecalis*.

#### **Pharmacokinetics**
| Parameter | Feature |
| :--- | :--- |
| **Metabolism** | Rapidly metabolized in the **liver**. |
| **Half-life (tÂ½)** | Very short, approximately **40-50 minutes** for both components. |
| **Excretion** | Primarily eliminated via **faeces**. |
| **Dose Adjustment** | Required in cases of **[[Chronic Liver Disease\|liver disease]]** / hepatic impairment. |

#### **Adverse Effects**
The medication is generally potent but carries distinct side effects that must be monitored during infusion:
*   **Musculoskeletal:** Muscle pain (myalgia) and joint pain (arthralgia) are common.
*   **Local Reactions:** Severe **injection site pain** and localized reactions.

#### **Drug Interactions**
*   **Enzyme Inhibition:** Quinupristin/Dalfopristin is a potent inhibitor of the **CYP3A4** isoenzyme.
*   **Clinical Consequence:** It can significantly increase the plasma concentrations and toxicity of co-administered drugs that rely on CYP3A4 for their clearance.

---

### **Mnemonic to remember Quinupristin/Dalfopristin features:**
**"SYNERCID"**
*   **S** - **Streptococcus pneumoniae** coverage
*   **Y** - **Yikes**, my muscles/joints ache! (*Myalgia/Arthralgia*)
*   **N** - **Nosocomial** Gram-positive infections (*Reserve drug*)
*   **E** - **Excreted** primarily in faeces
*   **R** - **Resistant bugs** (*MRSA, VRSA, VRE*)
*   **C** - **CYP3A4** inhibitor
*   **I** - **IV infusion** strictly over 60 mins
*   **D** - **Dalfopristin** combo / **Does NOT** kill *Enterococcus faecalis*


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
