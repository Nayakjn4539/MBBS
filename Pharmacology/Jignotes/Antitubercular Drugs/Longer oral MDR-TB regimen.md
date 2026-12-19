---
status: pending
tags: []
subject: Pharmacology
topic: Antitubercular Drugs
up: 1044
---

# Longer oral MDR-TB regimen

### Fundamentals of the Longer Oral MDR-TB Regimen

The longer oral regimen for Multidrug-resistant tuberculosis (MDR-TB) and Rifampin-resistant tuberculosis (RR-TB) is designed to provide highly effective, individualized therapy without relying on the older, highly toxic injectable agents (such as [[kanamycin]] or capreomycin). 

*   **Duration:** Typically spans **18 to 20 months**.
*   **Target Population:** Patients with confirmed [[National Tuberculosis Elimination Program\|MDR-TB]] or RR-TB who are not eligible for the shorter regimens (e.g., due to previous exposure to second-line drugs, extensive resistance, or specific contraindications).
*   **Core Principle:** The regimen must contain at least **four to five active drugs** to which the [[Mycobacterium tuberculosis]] isolate is susceptible.

### WHO Groupings of Drugs for MDR-/RR-TB

The [[World Health Organization#World Health Organization|World Health Organization]] (WHO) classifies second-line antitubercular drugs into three major groups (A, B, and C) to guide the rational construction of longer oral regimens. 

| Group Classification | Drugs Included | Selection Rules & Comments |
| :--- | :--- | :--- |
| **Group A** | - [[Levofloxacin]] or [[Moxifloxacin]] (Fluoroquinolones)<br>- Bedaquiline<br>- [[Linezolid]] | **Top priority drugs.** Include all three in the regimen unless contraindicated or absolute resistance is confirmed. |
| **Group B** | - [[Clofazimine]]<br>- [[Cycloserine]] or [[Terizidone]] | **Second priority drugs.** Add both agents to the regimen unless they cannot be used. |
| **Group C** | - [[Ethambutol]]<br>- [[Delamanid]]<br>- [[Pyrazinamide]]<br>- [[Meropenem]] (with Amoxicillin-clavulanate)<br>- [[Amikacin]]<br>- [[Ethionamide]] or [[Prothionamide]]<br>- [[Para-aminosalicylic acid]] (PAS) | **Add-on agents.** Use only to complete the regimen to reach 4-5 active drugs when agents from Groups A and B cannot be used. |

*Note: [[Clarithromycin]] and other macrolides are no longer included among the drugs used to treat MDR and RR-TB.*

> [!warning] Diagram Alert
> Flowchart illustrating the stepwise selection of drugs for the longer oral MDR-TB regimen based on WHO Group A, B, and C hierarchy

### Stepwise Regimen Design

1.  **Step 1 (Select Group A):** Always start by adding a fluoroquinolone (e.g., Levofloxacin), Bedaquiline, and Linezolid. These form the core backbone.
2.  **Step 2 (Select Group B):** Next, add Clofazimine and Cycloserine. For a typical patient, a combination of Lfx + Bdq + Lzd + Cfz + Cs fulfills the minimum requirement of effective drugs.
3.  **Step 3 (Select Group C):** If a drug from Group A or B is heavily contraindicated (e.g., due to severe QT prolongation, severe mitochondrial toxicity, or genotypic resistance), substitute it with a drug from Group C.

> **Mnemonic for the core MDR-TB oral regimen (Groups A & B)**
> **F**ast **B**acteria **L**ose, **C**ells **C**ollapse
> *Group A:* **F**luoroquinolone, **B**edaquiline, **L**inezolid
> *Group B:* **C**lofazimine, **C**ycloserine

### Key Pharmacological Considerations & Toxicities

When administering the longer oral MDR-TB regimen, constant clinical and laboratory monitoring is required due to overlapping adverse effect profiles:

*   **Bedaquiline:** Inhibits mycobacterial [[ATP synthase]]. It has a very long terminal half-life (~5.5 months). **Major toxicity:** QT prolongation. Serial ECG monitoring is mandatory. It is metabolized by CYP3A4, so strong enzyme inducers must be avoided.
*   **Linezolid:** An oxazolidinone that inhibits bacterial protein synthesis. **Major toxicities:** Result from mitochondrial toxicity over prolonged dosing. Monitor for myelosuppression (e.g., [[Drug Induced Thrombocytopenia\|thrombocytopenia]], [[Definition and Classification of Anemia|anemia]]), [[Inherited Peripheral Neuropathy\|peripheral neuropathy]], and optic neuropathy.
*   **[[Fluroquinolones|Fluoroquinolones]] (Levofloxacin/Moxifloxacin):** Inhibit DNA gyrase. **Major toxicities:** QT prolongation, tendonitis, and potential for lowering the seizure threshold. 
*   **Clofazimine:** Penetrates highly into tissues. **Major toxicities:** Gastrointestinal distress (due to crystal deposition in the gut) and reddish-black skin discoloration or [[ichthyosis]], which can be highly stigmatizing for patients. It also contributes to QT prolongation.
*   **Cycloserine:** An analogue of D-alanine that disrupts cell wall synthesis. **Major toxicities:** Neuropsychiatric effects, often referred to colloquially as "psycho-serine". Symptoms range from somnolence to severe psychosis, depression, and [[seizures]]. 
    *   *Clinical Pearl:* Always co-administer [[Vitamin B6|Pyridoxine]] (Vitamin B6) to help prevent or relieve these neurological symptoms.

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
