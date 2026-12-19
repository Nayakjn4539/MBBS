---
status: pending
tags: []
subject: Pharmacology
topic: Antiviral Drugs
up: 1085
---

# Idoxuridine

*Note: The detailed pharmacological profile of Idoxuridine provided below includes information that is not from the provided sources, as the provided texts only mention this medication in their index sections. You may want to independently verify this information.*


### Overview
Idoxuridine (5-iodo-2'-deoxyuridine) is a first-generation synthetic pyrimidine analogue and one of the earliest antiviral drugs approved for clinical use. Because it lacks high selectivity for viral enzymes and affects host cells as well, it exhibits significant systemic toxicity. Consequently, its clinical utility is strictly limited to **topical ophthalmic administration** to treat specific localized viral infections.

### Mechanism of Action
> [!warning] Diagram Alert
> Flowchart demonstrating the phosphorylation of idoxuridine by thymidine kinase and its subsequent incorporation into viral DNA, leading to defective DNA strand formation

Idoxuridine exerts its antiviral effects by acting as a structural analogue of thymidine. 
1. **Phosphorylation:** Once it enters the cell, it is phosphorylated by both viral and host cellular thymidine kinase to its monophosphate form. 
2. **Activation:** It undergoes further phosphorylation by cellular enzymes to form idoxuridine triphosphate (the active form).
3. **DNA Interference:** The active triphosphate form competes with thymidine triphosphate for incorporation into the growing viral DNA strand by viral DNA polymerase.
4. **Viral Eradication:** Because the iodine atom alters the electron configuration of the pyrimidine ring, its incorporation leads to aberrant base-pairing. This produces defective, non-functional viral proteins and ultimately halts [[Hepatitis B#Viral Replication|viral replication]]. 

*Because it also utilizes host cellular enzymes for activation and incorporates into host DNA, it is highly toxic to mammalian cells.*

### Clinical Indications
Due to its high toxicity profile, Idoxuridine is **never administered systemically**. 

*   **Primary Use:** Topically applied as an ophthalmic solution or ointment for the treatment of herpes simplex keratitis (an infection of the cornea caused by the [[Herpes Simplex Virus]]).
*   *Current Clinical Status:* It has largely been rendered obsolete and replaced by newer, safer, and more selectively toxic antiviral agents such as [[acyclovir]], trifluridine, and [[Valganciclovir|ganciclovir]]. 

### Adverse Effects
When applied topically to the eye, systemic absorption is minimal, but local adverse effects are common.

*   **Ophthalmic/Local Reactions:**
    *   Irritation, pain, and burning upon instillation.
    *   Photophobia (heightened sensitivity to light).
    *   [[Follicular conjunctivitis]] and eyelid edema.
    *   Corneal clouding, corneal ulceration, or punctate defects in the corneal epithelium.
*   **Systemic Toxicity (if absorbed/administered systemically):**
    *   Severe bone marrow suppression (leukopenia, thrombocytopenia).
    *   Hepatotoxicity.
    *   Teratogenicity and mutagenicity.

### Pharmacological Summary Table

| Feature | Pharmacological Detail |
| :--- | :--- |
| **Drug Class** | Topical Antiviral Agent (Thymidine analogue) |
| **Target Pathogen** | Herpes Simplex Virus (HSV-1 and HSV-2) |
| **Target Enzyme** | Viral DNA polymerase |
| **Route of Administration** | Topical ophthalmic (eye drops/ointment) |
| **Major Limiting Factor** | High host cell toxicity (poor viral selectivity) |

### Memory Aid (Mnemonic)
To remember the key characteristics of Idoxuridine, use the mnemonic **IDOX**:
*   **I** - **I**odinated analogue of thymidine.
*   **D** - **D**NA polymerase inhibitor (causes defective **D**NA).
*   **O** - **O**phthalmic use only (for herpes simplex keratitis).
*   **X** - to**X**ic to host cells (lacks viral selectivity).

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
