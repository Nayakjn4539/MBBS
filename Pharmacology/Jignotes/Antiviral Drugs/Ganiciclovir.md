---
status: pending
tags: []
subject: Pharmacology
topic: Antiviral Drugs
up: 1090
---

# Ganiciclovir

# [[Valganciclovir|Ganciclovir]]

### Overview
Ganciclovir is an acyclic guanosine analogue, structurally related to [[acyclovir]]. It is a highly potent antiviral agent primarily utilized for the management of severe [[cytomegalovirus]] ([[Cytomegalovirus#Cytomegalovirus|Cytomegalovirus]]) infections, particularly in immunocompromised individuals such as [[AIDS]] patients and transplant recipients.

### Mechanism of Action
Ganciclovir requires intracellular activation to exert its antiviral effects. 
1. **Entry and Initial Phosphorylation:** Upon entering the host cell, it is monophosphorylated into ganciclovir monophosphate. This crucial first step is catalyzed by a virus specific thymidine kinase (in CMV, this is a specific viral phosphokinase).
2. **Subsequent Phosphorylation:** Host cellular enzymes further phosphorylate the molecule into the active ganciclovir triphosphate.
3. **Inhibition of Viral Replication:** Ganciclovir triphosphate acts as a false nucleotide. It competitively inhibits viral DNA polymerase and gets incorporated into the growing viral DNA chain, which ultimately leads to the termination of proviral DNA elongation.

> [!warning] Diagram Alert
> flowchart illustrating the intracellular activation of ganciclovir starting from cell entry, monophosphorylation by viral phosphokinase, di- and tri-phosphorylation by host cellular kinases, and final competitive inhibition of viral DNA polymerase

### Antimicrobial Spectrum & Clinical Uses
While it shares activity against other members of the herpesvirus family (such as [[Herpes simplex virus]], [[Varicella-zoster virus]], and [[Epstein-Barr virus]]), its defining feature is its superior potency against cytomegalovirus.

*   **CMV Retinitis:** Used as both prophylaxis and treatment to prevent blindness, especially in AIDS patients. It can be administered via intravenous infusion or directly via intravitreal injection.
*   **CMV Pneumonia and CMV Colitis:** Highly effective via intravenous administration for these invasive tissue infections in immunodeficient patients.
*   **[[HIV  AIDS|HIV]] Co-infections:** In AIDS patients treated for associated CMV/HSV/VZV infections, it has the added benefit of decreasing the HIV viral titre.

### Pharmacokinetics
*   **Absorption:** Ganciclovir has very poor oral bioavailability (<10%), necessitating intravenous infusion for severe systemic infections. 
*   **Distribution:** Distributes widely into tissues, but precursor cells in the bone marrow are highly sensitive to the drug, accounting for its major toxicity.
*   **Half-life:** The plasma half-life is relatively short (2-4 hours). However, the intracellular half-life of ganciclovir triphosphate inside CMV-infected cells is remarkably long (>24 hours).
*   **Elimination:** Primarily excreted unchanged in the urine; thus, dose adjustment is essential in patients with renal impairment.

### Valganciclovir: The Oral Prodrug Alternative
Due to the poor oral absorption of ganciclovir, valganciclovir was developed.
*   It is an ester prodrug of ganciclovir.
*   It possesses significantly enhanced oral bioavailability and has largely replaced oral ganciclovir formulations for systemic therapy and maintenance.

| Feature | Ganciclovir | Valganciclovir |
| :--- | :--- | :--- |
| **Formulation/Route** | Intravenous, Intravitreal, Oral (rarely used due to low absorption) | Oral (Tablet/Solution) |
| **Bioavailability** | < 10% (Oral) | High |
| **Common Dosage** | 5-10 mg/kg/day (IV) | 900 mg/day (Oral) |
| **Primary Role** | Acute induction therapy for severe/sight-threatening CMV infections | Maintenance therapy, prophylaxis, and step-down therapy |

### Adverse Effects & Toxicity
The systemic toxicity of ganciclovir is significantly higher than that of acyclovir.
*   **Bone Marrow Suppression:** This is the primary, dose-limiting toxicity. It causes severe, dose-dependent [[neutropenia]], [[leukopenia]], and [[Definition and Classification of Anemia|anaemia]] because bone marrow precursor cells are highly susceptible to the drug.
*   **Carcinogenicity and Teratogenicity:** The drug is considered carcinogenic and teratogenic. It carries a strict boxed warning against use during pregnancy.
*   **Central Nervous System:** Can cause neuropsychiatric disturbances and fever.
*   **Gastrointestinal:** Nausea and vomiting.
*   **Dermatological:** Skin rash.

### Resistance
Resistance to ganciclovir generally develops over time, especially in immunocompromised hosts undergoing prolonged therapy. Mechanisms include:
1.  **Mutation of viral phosphokinase:** The most common resistance mechanism, resulting in lower intracellular levels of the active ganciclovir triphosphate.
2.  **Mutation of viral DNA polymerase:** A less common mechanism that directly alters the drug's target enzyme. 

### Drug Interactions
*   **[[Mycophenolate Mofetil]] (MMF):** Both ganciclovir and the inactive metabolite of MMF (MPAG) are eliminated via tubular secretion in the kidneys. Co-administration can result in competitive inhibition at the renal tubules, leading to potentially toxic, elevated blood concentrations of both drugs. This is especially dangerous in patients with underlying renal insufficiency.

### Mnemonic
Remember the major features of Ganciclovir with the acronym **GANC**:
*   **G**iant cells targeted (Cytomegalovirus / CMV)
*   **A**nalogue of acyclovir
*   **N**eutropenia (Severe dose-limiting bone marrow depression)
*   **C**arcinogenic and teratogenic (Avoid in pregnancy)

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
